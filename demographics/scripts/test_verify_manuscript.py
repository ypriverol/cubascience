# -*- coding: utf-8 -*-
"""Tests for the checks on the two-page articles."""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import verify_manuscript as vm

TEXT = {k: vm._tex(p) for k, p in vm.ARTICLES.items()}


def test_the_articles_pass():
    for label, text in TEXT.items():
        assert vm.article_errors(label, text) == [], label


def test_a_wrong_summary_is_caught_when_the_body_is_right():
    """138,600 deaths changed to 104,000 in the summary only."""
    for label, text in TEXT.items():
        sep = "{,}" if label.startswith("EN") else "\\,"
        good, bad = f"138{sep}600", f"104{sep}000"
        assert text.count(good) >= 2, label
        errors = vm.article_errors(label, text.replace(good, bad, 1))
        assert len(errors) == 1 and "138600" in errors[0], (label, errors)


def test_swapped_percentages_are_caught():
    for label, text in TEXT.items():
        dot = "." if label.startswith("EN") else ","
        low, high = f"15{dot}6", f"21{dot}2"
        head, rest = text.split("\\section{", 1)
        head = head.replace(low, "@").replace(high, low).replace("@", high)
        assert vm.article_errors(label, head + "\\section{" + rest), label


if __name__ == "__main__":
    for fn in list(globals().values()):
        if callable(fn) and getattr(fn, "__name__", "").startswith("test_"):
            fn()
    print("ok")
