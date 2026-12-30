# -*- coding: utf-8 -*-
"""Tests for the image on the humanitarian crisis."""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))

import charts_crisis as cc
from constants import DATA, get_claims


def test_every_indicator_names_its_source():
    d = pd.read_csv(DATA / "crisis" / "crisis_indicators.csv")
    assert d.indicator.is_unique
    assert d.source.str.strip().ne("").all() and d.url.str.startswith("https://").all()


def test_changes_shown_in_the_image():
    v = cc.numbers()
    assert v["loss"] == [16, 21]
    assert (v["doctors"][0], v["surgery"][0], v["gdp"]) == (-33, -42, -15)
    assert v["deaths"] == [139_000, 104_000, 172_000]


def test_infant_mortality_agrees_with_births_and_deaths():
    vs = get_claims()["vital_series"]
    births = dict(zip(vs["years"], vs["births"]))
    p = pd.read_csv(DATA / "proxies" / "official_annual_series.csv")
    dead = p[p.series == "infant_deaths"].set_index("year").value
    _, first, last = cc.numbers()["infant"]
    assert abs(1000 * dead[2019] / births[2019] - first) < 0.05
    assert abs(1000 * dead[2025] / births[2025] - last) < 0.05


def test_both_languages_show_the_same_numbers():
    def digits(items):
        return [re.sub(r"[^\d]", "", big) for big, _ in items]
    en, es = cc.cards(False), cc.cards(True)
    assert [digits(c) for c in en] == [digits(c) for c in es]
    assert [len(c) for c in en] == [5, 5]
