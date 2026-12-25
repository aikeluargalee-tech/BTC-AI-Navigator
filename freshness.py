"""Read-time freshness projection for BTC-AI-Navigator metrics.json.

Never mutates or rewrites the saved snapshot. Evaluates section and hub status
against the caller's current clock using UTC and SGT (UTC+08:00) exclusively.
"""
from datetime import datetime, timedelta, timezone
import time


def _iso_utc(ts):
    if ts is None:
        return None
    return datetime.fromtimestamp(float(ts), tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")


def _iso_sgt(ts):
    if ts is None:
        return None
    dt = datetime.fromtimestamp(float(ts), tz=timezone.utc) + timedelta(hours=8)
    return dt.strftime("%Y-%m-%d %H:%M:%S SGT")


def evaluate_freshness(metrics, now_ts=None, future_skew_s=300):
    """Project live read-time freshness across all sections without mutating metrics."""
    now = float(now_ts if now_ts is not None else time.time())
    sections_out = {}
    expired = []
    collection_statuses = []

    for sec in metrics.get("sections") or []:
        sid = sec.get("id") or "unknown"
        stamp = sec.get("stamp")
        max_age_h = sec.get("max_age_h")
        base_status = sec.get("collection_status") or sec.get("status") or "MISSING"
        completeness = sec.get("completeness_status")

        if stamp is None or stamp == 0:
            rt_status = "MISSING"
            age_h = None
            expires_ts = None
        else:
            stamp_f = float(stamp)
            age_h = round((now - stamp_f) / 3600.0, 2)
            expires_ts = (stamp_f + float(max_age_h) * 3600.0) if max_age_h is not None else None
            if stamp_f > now + float(future_skew_s):
                rt_status = "CONFLICT"
            elif expires_ts is not None and now > expires_ts:
                rt_status = "STALE"
            elif max_age_h is None:
                rt_status = base_status
            else:
                rt_status = sec.get("status") or base_status

        collection_statuses.append(rt_status)
        if rt_status in ("STALE", "MISSING", "CONFLICT") or base_status != "OK" or completeness == "INCOMPLETE":
            expired.append(sid)

        sections_out[sid] = {
            "status": rt_status,
            "collection_status": sec.get("collection_status") or base_status,
            "completeness_status": completeness or ("COMPLETE" if rt_status == "OK" else "INCOMPLETE"),
            "age_h": age_h,
            "max_age_h": max_age_h,
            "observed_utc": _iso_utc(stamp) if stamp else None,
            "observed_sgt": _iso_sgt(stamp) if stamp else None,
            "expires_ts": int(expires_ts) if expires_ts is not None else None,
            "expires_utc": _iso_utc(expires_ts),
            "expires_sgt": _iso_sgt(expires_ts),
        }

    built_ts = metrics.get("built_ts")
    if not collection_statuses or all(s == "MISSING" for s in collection_statuses):
        hub_status = "OFFLINE"
    elif expired or (metrics.get("gaps") or []) or metrics.get("hub_status") == "DEGRADED":
        hub_status = "DEGRADED"
    else:
        hub_status = "OK"

    return {
        "hub_status": hub_status,
        "complete": bool(metrics.get("complete") and not expired),
        "expired_sections": expired,
        "checked_ts": int(now),
        "checked_utc": _iso_utc(now),
        "checked_sgt": _iso_sgt(now),
        "built_utc": _iso_utc(built_ts) if built_ts else None,
        "built_sgt": _iso_sgt(built_ts) if built_ts else None,
        "sections": sections_out,
    }
