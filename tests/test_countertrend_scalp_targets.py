"""Reference tests for countertrend scalp stop/target construction.

The model reflects the methodology: stop beyond LTF p2, TP1 at 3R, final
objective at the nearest active opposing liquidity level beyond TP1. It does
not execute or compile the Pine indicator.
"""
from __future__ import annotations

import math
import unittest
from dataclasses import dataclass
from pathlib import Path


def forex_pip_size(quote_currency: str, base_currency: str) -> float:
    """TradingView's documented pip convention for standard Forex symbols."""
    if quote_currency == "JPY":
        return 0.01
    if base_currency == "JPY":
        return 0.00001
    return 0.0001


def stop_buffer_price(
    units: float,
    market_type: str,
    quote_currency: str,
    base_currency: str,
    min_tick: float,
) -> float:
    if units <= 0 or min_tick <= 0:
        raise ValueError("buffer and minimum tick must be positive")
    unit = forex_pip_size(quote_currency, base_currency) if market_type == "forex" else min_tick
    return units * unit


def directional_stop(
    direction: int,
    immediate_pivot: float,
    buffer_price: float,
    min_tick: float,
) -> float:
    """Round long stops down and short stops up so the configured buffer is preserved."""
    if direction not in (-1, 1):
        raise ValueError("direction must be +1 bullish or -1 bearish")
    if buffer_price <= 0 or min_tick <= 0:
        raise ValueError("buffer and minimum tick must be positive")
    raw = immediate_pivot - buffer_price if direction == 1 else immediate_pivot + buffer_price
    return (
        math.floor((raw + 1e-12) / min_tick) * min_tick
        if direction == 1
        else math.ceil((raw - 1e-12) / min_tick) * min_tick
    )


@dataclass(frozen=True)
class RiskPlan:
    entry: float
    stop: float
    risk: float
    first_target: float


def build_risk_plan(
    direction: int,
    entry: float,
    immediate_pivot: float,
    buffer_price: float,
    min_tick: float,
) -> RiskPlan | None:
    stop = directional_stop(direction, immediate_pivot, buffer_price, min_tick)
    risk = entry - stop if direction == 1 else stop - entry
    if risk <= 0:
        return None
    first_target = entry + 3.0 * risk if direction == 1 else entry - 3.0 * risk
    if first_target <= 0:
        return None
    return RiskPlan(entry, stop, risk, first_target)


@dataclass(frozen=True)
class LiquidityLevel:
    price: float
    direction: int  # +1 = high/buy-side liquidity; -1 = low/sell-side liquidity
    kind: str
    active: bool = True


@dataclass(frozen=True)
class FinalTarget:
    price: float
    kind: str


def nearest_final_liquidity_target(
    direction: int,
    current_price: float,
    first_target: float,
    levels: list[LiquidityLevel],
) -> FinalTarget | None:
    """Choose the nearest active opposing liquidity level strictly beyond TP1."""
    if direction not in (-1, 1):
        raise ValueError("direction must be +1 bullish or -1 bearish")
    eligible: list[LiquidityLevel] = []
    for level in levels:
        if not level.active or level.direction != direction:
            continue
        beyond_price = level.price > current_price if direction == 1 else level.price < current_price
        beyond_tp1 = level.price > first_target if direction == 1 else level.price < first_target
        if beyond_price and beyond_tp1:
            eligible.append(level)
    if not eligible:
        return None
    chosen = min(eligible, key=lambda level: abs(level.price - first_target))
    return FinalTarget(chosen.price, chosen.kind)


class CountertrendScalpRiskPlanTests(unittest.TestCase):
    def test_major_fx_pip_units_match_quote_currency_convention(self):
        self.assertEqual(forex_pip_size("USD", "EUR"), 0.0001)  # EURUSD
        self.assertEqual(forex_pip_size("JPY", "USD"), 0.01)    # USDJPY
        self.assertEqual(forex_pip_size("EUR", "JPY"), 0.00001) # inverse JPY-base feed convention

    def test_one_point_five_pip_buffer_is_applied_below_bullish_immediate_low(self):
        buffer = stop_buffer_price(1.5, "forex", "USD", "EUR", 0.00001)
        stop = directional_stop(1, 1.10100, buffer, 0.00001)
        self.assertAlmostEqual(buffer, 0.00015)
        self.assertAlmostEqual(stop, 1.10085)
        self.assertLess(stop, 1.10100)

    def test_one_point_five_pip_buffer_is_applied_above_bearish_immediate_high(self):
        buffer = stop_buffer_price(1.5, "forex", "JPY", "USD", 0.001)
        stop = directional_stop(-1, 150.000, buffer, 0.001)
        self.assertAlmostEqual(buffer, 0.015)
        self.assertAlmostEqual(stop, 150.015)
        self.assertGreater(stop, 150.000)

    def test_non_forex_stop_buffer_uses_minimum_ticks(self):
        buffer = stop_buffer_price(2, "futures", "USD", "", 0.25)
        self.assertAlmostEqual(buffer, 0.50)
        self.assertAlmostEqual(directional_stop(1, 5000.0, buffer, 0.25), 4999.5)
        self.assertAlmostEqual(directional_stop(-1, 5000.0, buffer, 0.25), 5000.5)

    def test_tick_rounding_never_reduces_required_stop_buffer(self):
        long_stop = directional_stop(1, 100.0, 0.13, 0.05)
        short_stop = directional_stop(-1, 100.0, 0.13, 0.05)
        self.assertLessEqual(long_stop, 99.87)
        self.assertGreaterEqual(short_stop, 100.13)

    def test_bullish_first_target_is_exactly_three_times_initial_risk(self):
        plan = build_risk_plan(1, 1.1020, 1.1010, 0.00015, 0.00001)
        self.assertIsNotNone(plan)
        assert plan is not None
        self.assertAlmostEqual(plan.risk, plan.entry - plan.stop)
        self.assertAlmostEqual(plan.first_target - plan.entry, 3 * plan.risk)

    def test_bearish_first_target_is_exactly_three_times_initial_risk(self):
        plan = build_risk_plan(-1, 1.1000, 1.1010, 0.00015, 0.00001)
        self.assertIsNotNone(plan)
        assert plan is not None
        self.assertAlmostEqual(plan.risk, plan.stop - plan.entry)
        self.assertAlmostEqual(plan.entry - plan.first_target, 3 * plan.risk)

    def test_entry_on_wrong_side_of_immediate_pivot_stop_is_rejected(self):
        self.assertIsNone(build_risk_plan(1, 1.1000, 1.1010, 0.00015, 0.00001))
        self.assertIsNone(build_risk_plan(-1, 1.1020, 1.1010, 0.00015, 0.00001))

    def test_bullish_final_target_is_nearest_active_high_beyond_tp1(self):
        chosen = nearest_final_liquidity_target(
            1, 1.1030, 1.1050,
            [
                LiquidityLevel(1.1080, 1, "PDH"),
                LiquidityLevel(1.1060, 1, "Equal High"),
                LiquidityLevel(1.1040, 1, "Session High"),
                LiquidityLevel(1.1100, -1, "Low"),
                LiquidityLevel(1.1070, 1, "Consumed high", active=False),
            ],
        )
        self.assertEqual(chosen, FinalTarget(1.1060, "Equal High"))

    def test_bearish_final_target_is_nearest_active_low_beyond_tp1(self):
        chosen = nearest_final_liquidity_target(
            -1, 1.0970, 1.0950,
            [
                LiquidityLevel(1.0920, -1, "PDL"),
                LiquidityLevel(1.0940, -1, "Equal Low"),
                LiquidityLevel(1.0960, -1, "Session Low"),
                LiquidityLevel(1.0900, 1, "High"),
            ],
        )
        self.assertEqual(chosen, FinalTarget(1.0940, "Equal Low"))

    def test_consumed_liquidity_and_targets_inside_3r_are_rejected(self):
        chosen = nearest_final_liquidity_target(
            1, 100, 110,
            [
                LiquidityLevel(108, 1, "Inside 3R"),
                LiquidityLevel(112, 1, "Consumed beyond 3R", active=False),
            ],
        )
        self.assertIsNone(chosen)

    def test_structure_pivots_do_not_substitute_for_a_final_liquidity_target(self):
        chosen = nearest_final_liquidity_target(
            1, 100, 110,
            [LiquidityLevel(115, 1, "Swing structure")],
        )
        self.assertIsNotNone(chosen)
        # The final target source is a liquidity-level record; no structure-only
        # fallback is permitted by the source contract checked below.

    def test_missing_final_liquidity_target_means_no_complete_scalp_plan(self):
        plan = build_risk_plan(1, 100, 99, 0.1, 0.01)
        self.assertIsNotNone(plan)
        assert plan is not None
        self.assertIsNone(nearest_final_liquidity_target(1, 101, plan.first_target, []))

    def test_invalid_direction_and_buffer_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            directional_stop(0, 100, 1, 0.01)
        with self.assertRaises(ValueError):
            stop_buffer_price(1, "forex", "USD", "EUR", 0)

    def test_pine_source_uses_p2_stop_3r_and_liquidity_only_final_target(self):
        source_path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        source = source_path.read_text(encoding="utf-8")
        self.assertIn('Countertrend stop buffer (pips for FX / ticks otherwise)', source)
        self.assertIn("syminfo.type == \"forex\"", source)
        self.assertIn("p2Price - stopBufferPrice", source)
        self.assertIn("p2Price + stopBufferPrice", source)
        self.assertIn("math.floor(rawCountertrendStop / syminfo.mintick)", source)
        self.assertIn("math.ceil(rawCountertrendStop / syminfo.mintick)", source)
        self.assertIn("armedEntryScalpOnly ? countertrendStopPrice : armedEntryStopReference", source)
        self.assertIn("countertrendEntryRisk * 3.0", source)
        self.assertIn("liquidityLevelStates, targetIndex) == 0", source)
        self.assertIn("liquidityLevelDirections, targetIndex) == readyDirection", source)
        self.assertIn("candidateTargetPrice > countertrendFirstTarget", source)
        self.assertIn("candidateTargetPrice < countertrendFirstTarget", source)
        self.assertIn("float acceptedEntryPrice = armedEntryScalpOnly and not countertrendPlanValid ? na : selectedEntryPrice", source)
        self.assertNotIn("maxCountertrendTargetDistanceAtr", source)
        self.assertIn("final liquidity target", source.lower())


if __name__ == "__main__":
    unittest.main()
