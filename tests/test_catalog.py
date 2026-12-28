from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("catalog", ROOT / "scripts" / "catalog.py")
assert spec and spec.loader
catalog = importlib.util.module_from_spec(spec)
sys.modules["catalog"] = catalog
spec.loader.exec_module(catalog)

GROUPS = [{"id": "g", "title_en": "Group", "title_vi": "Nhóm"}]


def test_catalog_file_is_valid() -> None:
    groups, entries = catalog.load_catalog(ROOT / "catalog.json")
    assert groups and entries
    assert all(e.repo.split("/")[0] in {"hitechcloudvn", "thanhan92f1"} for e in entries)


def test_readmes_are_in_sync() -> None:
    assert catalog.sync(check=True) == 0


def test_render_contains_rows_and_counts() -> None:
    entries = [
        catalog.Entry("hitechcloudvn/a", "g", "A en", "A vi"),
        catalog.Entry("thanhan92f1/b", "g", "B en", "B vi"),
    ]
    en = catalog.render("en", GROUPS, entries)
    vi = catalog.render("vi", GROUPS, entries)
    assert "| [hitechcloudvn/a](https://github.com/hitechcloudvn/a) | A en |" in en
    assert "B vi" in vi and "B en" not in vi
    assert "2 repositories: 1 in hitechcloudvn, 1 personal (0 being published)." in en
    assert en.startswith(catalog.BEGIN) and en.endswith(catalog.END)


def test_splice_replaces_only_block() -> None:
    text = f"head\n{catalog.BEGIN}\nold\n{catalog.END}\ntail\n"
    assert catalog.splice(text, "NEW") == "head\nNEW\ntail\n"


@pytest.mark.parametrize(
    "entry",
    [
        catalog.Entry("someone/x", "g", "e", "v"),
        catalog.Entry("hitechcloudvn/x", "missing", "e", "v"),
        catalog.Entry("hitechcloudvn/x", "g", " ", "v"),
    ],
)
def test_validate_rejects_bad_entries(entry: object) -> None:
    with pytest.raises(ValueError):
        catalog.validate(GROUPS, [entry])  # type: ignore[list-item]


def test_validate_rejects_duplicates() -> None:
    e = catalog.Entry("hitechcloudvn/x", "g", "e", "v")
    with pytest.raises(ValueError):
        catalog.validate(GROUPS, [e, e])


def test_pending_entry_has_no_link_or_badge() -> None:
    entries = [catalog.Entry("hitechcloudvn/p", "g", "P en", "P vi", pending=True)]
    en = catalog.render("en", GROUPS, entries)
    assert "| `hitechcloudvn/p` | P en | being published |" in en
    assert "badge.svg" not in en
