"""Versioned rules, constants, expiry policy, and formatting helpers for SMI v1.0.

Pure Python 3 stdlib. Zero external dependencies, zero wall-clock reads, zero network calls.
All formatted display timestamps use explicit UTC and MYT (UTC+8) labels.
"""
from __future__ import annotations

import math
from datetime import datetime, timedelta, timezone
from typing import Any

SMI_SCHEMA_VERSION = "1.0"
SMI_RULE_VERSION = "1.0.0"
SMI_PROMPT_VERSION = "1.0"
VALIDATION_MODE = "observation_validation"

# Three display states agreed with ChatGPT review:
#   <= 15m (900s)       -> FRESH
#   15m < age <= 2.0h   -> STRUCTURE ONLY
#   > 2.0h (7200s)      -> STALE
FRESH_MAX_AGE_S = 900
STRUCTURE_MAX_AGE_S = 7200

# Individual fast-warning expiry windows (1 extra completed bar interval + 1x buffer)
FAST_BAR_EXPIRY_S: dict[str, int] = {
    "1m": 120,
    "3m": 360,
    "5m": 600,
    "15m": 1800,
}

# Candidate 2-candle confirmation heuristic (explicitly unvalidated until forward journal proves edge)
DEFAULT_MAX_OPPOSING_DELTA_RATIO = 0.25
CONFIRMATION_HEURISTIC_TAG = "unvalidated_heuristic"

# Conservative publication availability buffer for forward outcome evaluation
ESTIMATED_PUB_BUFFER_S = 300
BENCHMARK_BASIS = "conservative_next_1h_open_5m_buffer"
OUTCOME_HORIZONS: tuple[tuple[str, int], ...] = (
    ("1h", 1),
    ("4h", 4),
    ("24h", 24),
    ("7d", 168),
    ("28d", 672),
)

# OKX open-interest-history bar steps for bar-open vs bar-close alignment normalization
OI_SOURCE_STEP_S: dict[str, int] = {
    "okx:open-interest-history(5m)": 300,
    "okx:open-interest-history(1H)": 3600,
    "okx:open-interest-history(4H)": 14400,
}

# Required CCAM safety timeframes and EAC horizon
REQUIRED_CCAM_TIMEFRAMES: tuple[str, ...] = ("1h", "4h", "1d")
EAC_REQUIRED_MINUTES = 60


def finite_float(val: Any) -> float | None:
    """Return float if val is a finite numeric value (excluding bool), else None."""
    if val is None or isinstance(val, bool):
        return None
    try:
        fv = float(val)
    except (TypeError, ValueError, OverflowError):
        return None
    return fv if math.isfinite(fv) else None


def finite_int(val: Any) -> int | None:
    """Return int if val is an exact integer numeric value (excluding bool), else None."""
    if val is None or isinstance(val, bool):
        return None
    if isinstance(val, int):
        return val
    fv = finite_float(val)
    if fv is None:
        return None
    return int(round(fv))


def fmt_utc(ts: float | int | None) -> str | None:
    fv = finite_float(ts)
    if fv is None:
        return None
    return datetime.fromtimestamp(fv, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def fmt_myt(ts: float | int | None) -> str | None:
    fv = finite_float(ts)
    if fv is None:
        return None
    dt = datetime.fromtimestamp(fv, tz=timezone.utc) + timedelta(hours=8)
    return dt.strftime("%Y-%m-%d %H:%M:%S MYT")


def fmt_dual(ts: float | int | None) -> str | None:
    u = fmt_utc(ts)
    m = fmt_myt(ts)
    if u is None or m is None:
        return None
    return f"{u} / {m} (UTC+8)"


def month_key_utc(ts: float | int) -> str:
    return datetime.fromtimestamp(float(ts), tz=timezone.utc).strftime("%Y-%m")


def display_state_for_age(age_s: float | None) -> str:
    """Return agreed 3-tier display state: FRESH, STRUCTURE ONLY, or STALE."""
    if age_s is None or not math.isfinite(age_s) or age_s < -300:
        return "STALE"
    if age_s <= FRESH_MAX_AGE_S:
        return "FRESH"
    if age_s <= STRUCTURE_MAX_AGE_S:
        return "STRUCTURE ONLY"
    return "STALE"
