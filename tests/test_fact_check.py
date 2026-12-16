"""Attribution and accuracy guards: the fact-check pass, the prompts and Radar de-duplication."""
from datetime import date

from sapsignal import deadlines, qa
from sapsignal.agents import crews
from sapsignal.schemas import (DeadlineProposal, Edition, EditionStory, Evidence, FactIssue, FactReport, Take,
                               TakeSection, VerificationReport)


def _edition() -> Edition:
    take = Take.model_construct(title="What to check after the GitHub incident", dek="d", angle="a", format="landscape_impact",
                sections=[TakeSection.model_construct(heading="Knowns", body=(
                    "SAP says it is investigating. The company also says attackers used employee "
                    "authentication tokens to copy and change SAP source code [C2]."))],
                watch=[], social_post="p", seo_description="s", slug="x")
    story = EditionStory(candidate_id="E1", headline="UKISUG: ECC deadline", section="ecc_exit",
                         summary="Organisations can pay an extra 2% for one-year extended maintenance.",
                         why_it_matters="w", sources=[], rank=1, confidence="high")
    return Edition.model_construct(edition_id="2026-12-06", title="t", description="d", intro="i",
                                   stories=[story], take=take, linkedin=None, warnings=[])


def test_fact_check_fixes_misattribution_and_blocks_what_it_cannot_fix(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "x")
    ed = _edition()
    seen = {}

    def fake(fields, evidence, reference):
        seen["evidence"], seen["reference"] = evidence, reference
        return FactReport(issues=[
            FactIssue(field="take.section1.body", kind="misattribution",
                      quote="The company also says attackers used",
                      fix="Der Spiegel, citing insiders, reports that attackers used", reason="quote is Spiegel"),
            FactIssue(field="story.E1.summary", kind="wrong_number", quote="not in the text",
                      fix="a 2-point premium until the end of 2030", reason="source says 2030"),
        ])

    monkeypatch.setattr(crews, "run_fact_check", fake)
    rep = VerificationReport.model_construct(claims=[], evidence=[
        Evidence(claim_id="C2", url="u", quote="attackers stole tokens", origin="Der Spiegel citing insiders",
                 quote_verified=True)])
    rep.claims = [type("C", (), {"id": "C2"})()]
    ed, notes = qa.fact_check(ed, {"E1": rep})
    assert "Der Spiegel, citing insiders, reports that attackers used" in ed.take.sections[0].body
    assert "The company also says" not in ed.take.sections[0].body
    assert any(n.startswith("FACT CHECK fixed (misattribution)") for n in notes)
    assert 'origin: Der Spiegel citing insiders' in seen["evidence"]
    # a quote the checker got wrong is not silently dropped, and nothing is changed
    assert "one-year" in ed.stories[0].summary


def test_fact_check_blocks_when_it_cannot_run(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "x")

    def boom(*a):
        raise RuntimeError("down")

    monkeypatch.setattr(crews, "run_fact_check", boom)
    _, notes = qa.fact_check(_edition(), {})
    assert notes and notes[0].startswith("BLOCKING: fact check could not run")


def test_unfixable_issue_is_blocking(monkeypatch):
    monkeypatch.setenv("OPENAI_API_KEY", "x")
    ed = _edition()
    ed.stories[0].summary += " Organisations can pay an extra 2% for one-year extended maintenance."
    monkeypatch.setattr(crews, "run_fact_check", lambda *a: FactReport(issues=[FactIssue(
        field="story.E1.summary", kind="wrong_number", quote="an extra 2% for one-year extended maintenance",
        fix="a 2-point premium for extended maintenance until the end of 2030")]))
    _, notes = qa.fact_check(ed, {})
    assert notes[0].startswith("BLOCKING: fact check (wrong_number)")


def test_prompts_carry_attribution_rules():
    rules = crews.ATTRIBUTION
    assert "SAP says" in rules and "insiders" in rules and "one year" in rules
    assert "KNOWN SAP DATES" in crews.reference_facts()


def test_radar_treats_differently_spelt_products_as_one_row():
    existing = [{"item": "Mainstream maintenance ends for ECC 6.0 (EHP 6-8)",
                 "product": "SAP ECC 6.0 / Business Suite 7", "date": "2027-12-31"},
                {"item": "Third-party DB support ends", "product": "SAP Business Suite 7 on third-party databases",
                 "date": "2030-12-31"}]
    assert deadlines.same_row({"product": "SAP ECC 6.0 (EHP 6-8)", "date": "2027-12-31"}, existing[0])
    assert not deadlines.same_row({"product": "SAP BW 7.5", "date": "2027-12-31"}, existing[0])
    assert not deadlines.same_row({"product": "SAP ECC 6.0", "date": "2030-12-31"}, existing[1])
    assert not deadlines.same_row({"product": "SAP Process Orchestration 7.5", "date": "2027-12-31"}, existing[0])

    rep = VerificationReport.model_construct(claims=[], evidence=[Evidence(
        claim_id="C1", url="https://x", quote="mainstream support ends 31 December 2027", quote_verified=True)])
    rows, notes = deadlines.verify(
        [DeadlineProposal(item="End of mainstream maintenance", product="SAP ECC 6.0 (EHP 6-8)",
                          date="2027-12-31", kind="end_of_mainstream_maintenance", claim_id="E1:C1",
                          quote="mainstream support ends 31 December 2027")],
        {"E1": rep}, date(2026, 12, 6), existing)
    assert rows == [] and any("already on the Radar" in n for n in notes)


def test_retired_model_moves_every_later_call_to_the_fallback():
    from sapsignal.agents import llm
    exc = ValueError("Model gpt-6.1-terra not found: Error code: 404 - The model `gpt-6.1-terra` has been "
                     "deprecated")
    assert llm.model_gone(exc) and llm.model_in(exc) == "gpt-6.1-terra"
    assert not llm.model_gone(TimeoutError("read timed out"))
    nxt = llm.mark_gone("gpt-6.1-terra")
    try:
        assert nxt == llm.fallbacks()[0]
        assert llm._resolve_model("briefer") == nxt
    finally:
        llm._GONE.clear()


def test_meta_language_about_inputs_is_blocking():
    bad = "These are unquantified SAP claims: the material supplied does not quantify the savings."
    assert any("own inputs" in w for w in qa.check_text("take", bad))
    assert not qa.check_text("take", "SAP has not published figures for the savings. The sources it cites are "
                                      "its own customers.")


def test_take_has_no_inline_numbers_by_default():
    from sapsignal.publishing import edition
    assert edition._numbered("SAP says X is GA [C1, C4]. It adds Y [C5].", {"C1": 1, "C4": 2, "C5": 3}) == \
        "SAP says X is GA. It adds Y."


def test_posts_end_with_code_chosen_hashtags():
    from sapsignal.publishing import edition
    ed = _edition()
    ed.lead_id = "E1"
    assert edition.hashtags(ed) == "#SAP #EnterpriseArchitecture #S4HANA"
    out = edition._with_tags("Line one #random.\n\nLast line. #SAP #Foo", edition.hashtags(ed))
    assert out.endswith("\n\n#SAP #EnterpriseArchitecture #S4HANA") and "#random" not in out and "#Foo" not in out
