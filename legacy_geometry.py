"""Public, adapted extraction from TradeSquire's historical trade_engine.py.

Only generic geometry and target evaluation are retained. No discovery/scoring,
broker orders, data providers, LLM calls or production settings are included.
All prices are hypothetical inputs; a reference price is not an execution fill.
"""
from math import isfinite


def _safe_float(value):
    """Adapted from the legacy conversion helper; reject non-finite values."""
    if isinstance(value, bool):
        return None
    try:
        number = float(value)
    except (TypeError, ValueError, OverflowError):
        return None
    return number if isfinite(number) else None


def _directional_distance(side, from_px, to_px):
    """Adapted from the historical directional-distance helper."""
    start, end = _safe_float(from_px), _safe_float(to_px)
    if side not in ("bullish", "bearish") or start is None or end is None:
        return None
    distance = end - start if side == "bullish" else start - end
    return distance if distance > 0 and isfinite(distance) else None


def compute_rr(side, entry, sl, tp):
    """Adapted legacy R:R calculator: both stop and target must be directional."""
    risk = _directional_distance(side, sl, entry)
    reward = _directional_distance(side, entry, tp)
    if risk is None or reward is None:
        return None
    ratio = reward / risk
    return round(ratio, 2) if isfinite(ratio) else None


def entry_reference(side, zone, quote):
    """Adapted legacy zone-edge reference; neither assumes nor predicts a fill."""
    if side not in ("bullish", "bearish"):
        return None, "invalid_side"
    if not isinstance(zone, (list, tuple)) or len(zone) != 2:
        return None, "invalid_zone"
    lo, hi = map(_safe_float, zone)
    if lo is None or hi is None or lo >= hi:
        return None, "invalid_zone"
    price = _safe_float(quote)
    if price is None:
        return None, "missing_quote"
    if lo <= price <= hi:
        return price, "quote_inside_zone"
    if side == "bullish" and price > hi:
        return hi, "approaching_zone_reference"
    if side == "bearish" and price < lo:
        return lo, "approaching_zone_reference"
    return None, "quote_beyond_zone"


def _directional_levels(side, entry, levels):
    """Normalise pre-supplied levels; retain stable nearest-first order."""
    if not isinstance(levels, (list, tuple)):
        raise ValueError("levels must be a list or tuple")
    by_price = {}
    for level in levels:
        if not isinstance(level, dict):
            continue
        price = _safe_float(level.get("price"))
        distance = _directional_distance(side, entry, price)
        label = level.get("label")
        if distance is None or not isinstance(label, str) or not label.strip():
            continue
        by_price.setdefault(price, {"price": price, "label": label.strip()})
    return sorted(by_price.values(), key=lambda x: abs(x["price"] - float(entry)))


def first_path_obstacle(side, entry, obstacles):
    """Adapted from the legacy nearest directional obstacle function."""
    levels = _directional_levels(side, entry, obstacles)
    return levels[0] if levels else None


def pick_spaced_targets(targets, side, entry, stop, spacing_r):
    """Adapted from the legacy spaced-target helper.

    Target spacing is an explicit demonstration parameter supplied by caller;
    no private threshold or fallback-generated price is preserved.
    """
    risk = _directional_distance(side, stop, entry)
    spacing = _safe_float(spacing_r)
    if risk is None or spacing is None or spacing < 0:
        return []
    ladder = _directional_levels(side, entry, targets)
    if not ladder:
        return []
    first = ladder[0]
    chosen = [first]
    minimum = risk * spacing
    for target in ladder[1:]:
        distance = _directional_distance(side, first["price"], target["price"])
        if distance is not None and distance >= minimum:
            chosen.append(target)
            break
    return chosen


def evaluate_setup(*, side, zone, quote, stop, targets, obstacles, spacing_r):
    """Evaluate geometry only; never generate a buy/sell decision or place orders."""
    entry, state = entry_reference(side, zone, quote)
    report = {"status": "invalid_geometry", "side": side,
              "reference_state": state, "entry_reference": entry,
              "stop_reference": _safe_float(stop), "targets": [],
              "nearest_obstacle": None, "obstacle_before_first_target": None,
              "reason": state}
    if entry is None:
        return report
    stop_px = _safe_float(stop)
    if stop_px is None or _directional_distance(side, stop_px, entry) is None:
        report["reason"] = "stop_not_on_invalidation_side"
        return report
    # A zone-based invalidation must also remain beyond the entire zone.
    lo, hi = map(_safe_float, zone)
    if (side == "bullish" and stop_px >= lo) or (side == "bearish" and stop_px <= hi):
        report["reason"] = "stop_inside_or_at_zone"
        return report
    spacing = _safe_float(spacing_r)
    if spacing is None or spacing < 0:
        report["reason"] = "invalid_spacing"
        return report
    chosen = pick_spaced_targets(targets, side, entry, stop_px, spacing)
    chosen = [{**level, "reward_to_risk": compute_rr(side, entry, stop_px, level["price"])}
              for level in chosen]
    chosen = [level for level in chosen if level["reward_to_risk"] is not None]
    obstacle = first_path_obstacle(side, entry, obstacles)
    report["nearest_obstacle"] = obstacle
    report["targets"] = chosen
    if not chosen:
        report["status"] = "no_directional_target"
        report["reason"] = "no_valid_supplied_target"
        return report
    if obstacle is not None:
        report["obstacle_before_first_target"] = (
            _directional_distance(side, obstacle["price"], chosen[0]["price"]) is not None
        )
    report["status"] = "geometry_valid"
    report["reason"] = "hypothetical_geometry_only"
    return report
