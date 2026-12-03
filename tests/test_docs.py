"""Every relative link in the Markdown files points to a file that exists."""

import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)#\s]+)(?:#[^)]*)?\)")
FILES = sorted(p for p in ROOT.rglob("*.md") if ".pytest_cache" not in p.parts)


@pytest.mark.parametrize("md", FILES, ids=[str(p.relative_to(ROOT)) for p in FILES])
def test_relative_links_resolve(md):
    broken = [t for t in LINK.findall(md.read_text(encoding="utf-8"))
              if not t.startswith(("http://", "https://", "mailto:")) and not (md.parent / t).exists()]
    assert broken == []
