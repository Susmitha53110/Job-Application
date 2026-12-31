from agent import paths
from agent.log_writer import load_applied_urls, load_review_rejected_urls, url_already_applied

ASHBY = "https://jobs.ashbyhq.com/Ashby/80c79e3b-8ace-4ef5-aefb-a1fcd74dd670"
OTHER = "https://jobs.ashbyhq.com/other/11111111-2222-3333-4444-555555555555"


def _index(tmp_path, monkeypatch, *rows):
    path = tmp_path / "APPLIED_INDEX.md"
    path.write_text("# Applied / seen index\n\n" + "\n".join(rows) + "\n", encoding="utf-8")
    monkeypatch.setattr(paths, "APPLIED_INDEX", path)


def test_honest_fit_rejection_blocks_both_index_formats(tmp_path, monkeypatch):
    for status in ("skipped | honest fit below 8.5", "skipped: honest fit below 8.5"):
        _index(tmp_path, monkeypatch, f"2026-12-27 | Ashby | Data Engineer | {ASHBY} | {status}")
        rejected = load_review_rejected_urls()
        assert url_already_applied(ASHBY + "/application", rejected)
        assert not url_already_applied(OTHER, rejected)
        assert load_applied_urls() == set()


def test_other_statuses_do_not_count_as_review_rejection(tmp_path, monkeypatch):
    _index(
        tmp_path,
        monkeypatch,
        f"2026-12-27 | Ashby | Data Engineer | {ASHBY} | dry-run",
        f"2026-12-27 | Ashby | Data Engineer | {ASHBY} | needs-me",
        f"2026-12-27 | Other | Data Engineer | {OTHER} | skipped",
    )
    assert load_review_rejected_urls() == set()
