"""Reference tests for the indicator's LTF stop/target plans.

These models independently exercise risk arithmetic and liquidity selection.
They do not compile or execute the Pine indicator.
"""
from __future__ import annotations

import math
import unittest
from dataclasses import dataclass
from pathlib import Path


def price_base_unit(
    market_type: str, quote_currency: str, base_currency: str, min_tick: float
) -> float:
    """Use the conventional FX pip scale based on the quote currency."""
    if market_type != "forex":
        return min_tick
    return 0.01 if quote_currency == "JPY" else 0.0001


def buffered_stop(direction: int, immediate_pivot: float, buffer_price: float, tick: float) -> float:
    if direction not in (-1, 1):
        raise ValueError("direction must be +1 bullish or -1 bearish")
    if buffer_price <= 0 or tick <= 0:
        raise ValueError("buffer and tick must be positive")
    raw = immediate_pivot - buffer_price if direction == 1 else immediate_pivot + buffer_price
    return (
        math.floor((raw + 1e-12) / tick) * tick
        if direction == 1
        else math.ceil((raw - 1e-12) / tick) * tick
    )


def positive_risk(direction: int, entry: float, stop: float) -> float | None:
    if direction not in (-1, 1):
        raise ValueError("direction must be +1 bullish or -1 bearish")
    risk = entry - stop if direction == 1 else stop - entry
    return risk if risk > 0 else None


@dataclass(frozen=True)
class LiquidityLevel:
    price: float
    direction: int  # +1 high/buy-side; -1 low/sell-side
    kind: str
    level_id: int
    active: bool = True


@dataclass(frozen=True)
class TradePlan:
    entry: float
    stop: float
    risk: float
    tp1: float
    final_target: float
    final_target_id: int
    final_target_kind: str
    final_target_r: float


def create_trade_plan(
    direction: int,
    entry: float,
    stop: float,
    current_price: float,
    max_stop_distance: float,
    is_countertrend: bool,
    liquidity: list[LiquidityLevel],
    min_continuation_r: float = 10.0,
    max_continuation_r: float = 20.0,
) -> TradePlan | None:
    if min_continuation_r < 1 or max_continuation_r < min_continuation_r:
        return None
    risk = positive_risk(direction, entry, stop)
    if risk is None or risk > max_stop_distance:
        return None
    tp1 = entry + 3 * risk if direction == 1 else entry - 3 * risk
    eligible: list[tuple[float, LiquidityLevel]] = []
    for level in liquidity:
        if not level.active or level.direction != direction:
            continue
        ahead_of_price = level.price > current_price if direction == 1 else level.price < current_price
        beyond_tp1 = level.price > tp1 if direction == 1 else level.price < tp1
        if not ahead_of_price or not beyond_tp1:
            continue
        reward_r = abs(level.price - entry) / risk
        if is_countertrend or min_continuation_r <= reward_r <= max_continuation_r:
            eligible.append((reward_r, level))
    if not eligible:
        return None
    reward_r, target = min(eligible, key=lambda item: item[0])
    return TradePlan(entry, stop, risk, tp1, target.price, target.level_id, target.kind, reward_r)


class CountertrendScalpRiskPlanTests(unittest.TestCase):
    def test_forex_pip_unit_uses_quote_currency_not_base_currency(self):
        self.assertEqual(price_base_unit("forex", "USD", "EUR", 0.00001), 0.0001)  # EURUSD
        self.assertEqual(price_base_unit("forex", "JPY", "USD", 0.001), 0.01)     # USDJPY
        self.assertEqual(price_base_unit("forex", "USD", "JPY", 0.000001), 0.0001)  # JPYUSD
        self.assertEqual(price_base_unit("forex", "EUR", "JPY", 0.000001), 0.0001)  # JPY/EUR quote convention
        self.assertEqual(price_base_unit("futures", "USD", "", 0.25), 0.25)

    def test_base_currency_does_not_change_non_jpy_quote_pip_size(self):
        base_is_jpy = price_base_unit("forex", "USD", "JPY", 0.000001)
        base_is_not_jpy = price_base_unit("forex", "USD", "EUR", 0.000001)
        self.assertEqual(base_is_jpy, base_is_not_jpy)
        self.assertEqual(base_is_jpy, 0.0001)

    def test_countertrend_long_stop_is_below_immediate_p2_higher_low(self):
        buffer = 1.5 * price_base_unit("forex", "USD", "EUR", 0.00001)
        stop = buffered_stop(1, 1.10100, buffer, 0.00001)
        self.assertAlmostEqual(buffer, 0.00015)
        self.assertAlmostEqual(stop, 1.10085)
        self.assertLess(stop, 1.10100)

    def test_countertrend_short_stop_is_above_immediate_p2_lower_high(self):
        buffer = 1.5 * price_base_unit("forex", "JPY", "USD", 0.001)
        stop = buffered_stop(-1, 150.000, buffer, 0.001)
        self.assertAlmostEqual(buffer, 0.015)
        self.assertAlmostEqual(stop, 150.015)
        self.assertGreater(stop, 150.000)

    def test_stop_rounding_preserves_or_increases_the_configured_buffer(self):
        long_stop = buffered_stop(1, 100.0, 0.13, 0.05)
        short_stop = buffered_stop(-1, 100.0, 0.13, 0.05)
        self.assertLessEqual(long_stop, 99.87)
        self.assertGreaterEqual(short_stop, 100.13)

    def test_major_fx_default_eight_pip_cap_accepts_exactly_eight_pips(self):
        eight_pips = 8 * price_base_unit("forex", "USD", "EUR", 0.00001)
        plan = create_trade_plan(
            1, 1.1010, 1.1002, 1.1010, eight_pips, False,
            [LiquidityLevel(1.1120, 1, "PDH", 1)],
        )
        self.assertIsNotNone(plan)

    def test_major_fx_default_eight_pip_cap_rejects_more_than_eight_pips(self):
        eight_pips = 8 * price_base_unit("forex", "USD", "EUR", 0.00001)
        plan = create_trade_plan(
            1, 1.10101, 1.1002, 1.10101, eight_pips, False,
            [LiquidityLevel(1.1120, 1, "PDH", 1)],
        )
        self.assertIsNone(plan)

    def test_eight_pip_hard_cap_also_applies_to_countertrend_entries(self):
        eight_pips = 8 * price_base_unit("forex", "USD", "EUR", 0.00001)
        plan = create_trade_plan(
            1, 1.10101, 1.1002, 1.10101, eight_pips, True,
            [LiquidityLevel(1.1020, 1, "near CT liquidity", 1)],
        )
        self.assertIsNone(plan)

    def test_maximum_stop_cap_is_configurable(self):
        ten_pips = 10 * price_base_unit("forex", "USD", "EUR", 0.00001)
        plan = create_trade_plan(
            1, 1.1010, 1.1000, 1.1010, ten_pips, False,
            [LiquidityLevel(1.1150, 1, "PDH", 1)],
        )
        self.assertIsNotNone(plan)

    def test_normal_entries_use_the_parent_protected_stop_without_countertrend_buffer(self):
        plan = create_trade_plan(
            1, 100, 99, 101, 8, False,
            [LiquidityLevel(112, 1, "PDH", 9)],
        )
        self.assertIsNotNone(plan)
        assert plan is not None
        self.assertEqual(plan.stop, 99)

    def test_long_and_short_tp1_are_exactly_three_r(self):
        long_plan = create_trade_plan(
            1, 100, 99, 101, 8, False,
            [LiquidityLevel(112, 1, "PDH", 1)],
        )
        short_plan = create_trade_plan(
            -1, 100, 101, 99, 8, False,
            [LiquidityLevel(88, -1, "PDL", 2)],
        )
        self.assertIsNotNone(long_plan)
        self.assertIsNotNone(short_plan)
        assert long_plan and short_plan
        self.assertEqual(long_plan.tp1, 103)
        self.assertEqual(short_plan.tp1, 97)

    def test_continuation_final_target_must_be_between_ten_and_twenty_r(self):
        plan = create_trade_plan(
            1, 100, 99, 101, 8, False,
            [
                LiquidityLevel(109, 1, "9R high", 1),
                LiquidityLevel(112, 1, "12R high", 2),
                LiquidityLevel(119, 1, "19R high", 3),
                LiquidityLevel(121, 1, "21R high", 4),
            ],
        )
        self.assertIsNotNone(plan)
        assert plan is not None
        self.assertEqual(plan.final_target, 112)
        self.assertEqual(plan.final_target_r, 12)

    def test_bearish_continuation_final_target_uses_opposing_low_in_ten_to_twenty_r(self):
        plan = create_trade_plan(
            -1, 100, 101, 99, 8, False,
            [
                LiquidityLevel(91, -1, "9R low", 1),
                LiquidityLevel(88, -1, "12R low", 2),
                LiquidityLevel(81, -1, "19R low", 3),
                LiquidityLevel(79, -1, "21R low", 4),
            ],
        )
        self.assertIsNotNone(plan)
        assert plan is not None
        self.assertEqual(plan.final_target, 88)
        self.assertEqual(plan.final_target_r, 12)

    def test_nearest_target_outside_range_does_not_prevent_a_later_qualifying_target(self):
        plan = create_trade_plan(
            1, 100, 99, 101, 8, False,
            [
                LiquidityLevel(108, 1, "8R", 1),
                LiquidityLevel(115, 1, "15R", 2),
            ],
        )
        self.assertIsNotNone(plan)
        assert plan is not None
        self.assertEqual(plan.final_target_id, 2)

    def test_continuation_is_rejected_when_no_liquidity_exists_in_ten_to_twenty_r_band(self):
        plan = create_trade_plan(
            1, 100, 99, 101, 8, False,
            [
                LiquidityLevel(108, 1, "8R", 1),
                LiquidityLevel(121, 1, "21R", 2),
            ],
        )
        self.assertIsNone(plan)

    def test_countertrend_final_liquidity_target_is_not_restricted_to_ten_to_twenty_r(self):
        plan = create_trade_plan(
            1, 100, 99, 101, 8, True,
            [LiquidityLevel(105, 1, "near liquidity", 1)],
        )
        self.assertIsNotNone(plan)
        assert plan is not None
        self.assertEqual(plan.final_target, 105)
        self.assertEqual(plan.final_target_r, 5)

    def test_inactive_or_wrong_side_liquidity_does_not_qualify(self):
        plan = create_trade_plan(
            1, 100, 99, 101, 8, False,
            [
                LiquidityLevel(115, 1, "taken", 1, active=False),
                LiquidityLevel(115, -1, "wrong side", 2, active=True),
            ],
        )
        self.assertIsNone(plan)

    def test_negative_price_instrument_is_not_rejected_only_for_price_sign(self):
        plan = create_trade_plan(
            1, -99, -100, -98, 2, False,
            [LiquidityLevel(-85, 1, "opposing high liquidity", 7)],
        )
        self.assertIsNotNone(plan)
        assert plan is not None
        self.assertEqual(plan.tp1, -96)
        self.assertEqual(plan.final_target, -85)

    def test_invalid_r_range_fails_closed(self):
        self.assertIsNone(create_trade_plan(
            1, 100, 99, 101, 8, False,
            [LiquidityLevel(112, 1, "PDH", 1)],
            min_continuation_r=20, max_continuation_r=10,
        ))

    def test_invalid_stop_side_or_stop_cap_rejects_plan(self):
        self.assertIsNone(create_trade_plan(
            1, 100, 101, 101, 8, False,
            [LiquidityLevel(115, 1, "PDH", 1)],
        ))
        self.assertIsNone(create_trade_plan(
            -1, 100, 99, 99, 8, False,
            [LiquidityLevel(85, -1, "PDL", 1)],
        ))

    def test_plan_source_contains_shared_risk_cap_targets_and_bounded_level_drawings(self):
        source_path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        source = source_path.read_text(encoding="utf-8")
        self.assertIn('Maximum stop loss (pips FX / ticks otherwise)', source)
        self.assertIn('bool isYenQuote = syminfo.currency == "JPY"', source)
        self.assertNotIn('syminfo.basecurrency == "JPY"', source)
        self.assertIn('isForexSymbol ? (isYenQuote ? 0.01 : 0.0001) : syminfo.mintick', source)
        self.assertIn('input.float(8.0, "Maximum stop loss', source)
        self.assertIn("float maxStopLossPrice", source)
        self.assertIn("initialRisk <= maxStopLossPrice", source)
        self.assertIn("initialRisk * 3.0", source)
        self.assertIn("candidateRewardR >= minContinuationFinalTargetR", source)
        self.assertIn("candidateRewardR <= maxContinuationFinalTargetR", source)
        self.assertIn("scannerState.scalpOnly or (candidateRewardR", source)
        self.assertIn("bool tradePlanValid = stopValid and not na(firstTargetPrice) and not na(finalTargetPrice)", source)
        self.assertIn("f_store_ltf_trade_plan_lines", source)
        self.assertIn("math.max(array.size(entryLines) - (maxPlans), 0)", source)
        self.assertIn("for _velaTrimIndex02 = 0 to _velaTrimCount02 - 1", source)
        self.assertIn("maximum stop-loss cap", source.lower())
        self.assertIn("TP1 3R", source)
        self.assertIn("max_lines_count=300", source)
        self.assertIn("and not na(entryStopReference)", source)
        self.assertNotIn("entryStopReference > 0", source)

    def test_invalid_direction_and_buffer_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            buffered_stop(0, 100, 1, 0.01)
        with self.assertRaises(ValueError):
            buffered_stop(1, 100, 1, 0)


if __name__ == "__main__":
    unittest.main()
