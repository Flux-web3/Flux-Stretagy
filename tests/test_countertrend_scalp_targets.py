"""Reference tests for countertrend scalp target selection.

The reference model enforces a nearby, still-untouched opposing target ahead of
current price. It does not execute or compile the Pine indicator.
"""
from __future__ import annotations

import unittest
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Target:
    price: float
    direction: int  # +1 high / buy-side; -1 low / sell-side
    source: str
    active: bool = True


@dataclass(frozen=True)
class ScalpTarget:
    price: float
    source: str
    distance: float


def nearest_scalp_target(
    direction: int,
    entry_price: float,
    live_price: float,
    ltf_atr: float,
    max_distance_atr: float,
    candidates: list[Target],
) -> ScalpTarget | None:
    """Choose nearest active opposing target ahead of price and inside ATR cap."""
    if direction not in (-1, 1):
        raise ValueError("direction must be +1 bullish or -1 bearish")
    if ltf_atr <= 0 or max_distance_atr <= 0:
        raise ValueError("ATR and maximum distance must be positive")

    maximum_distance = ltf_atr * max_distance_atr
    eligible: list[ScalpTarget] = []
    for candidate in candidates:
        if not candidate.active or candidate.direction != direction:
            continue
        beyond_entry = (
            candidate.price > entry_price
            if direction == 1 else candidate.price < entry_price
        )
        beyond_live = (
            candidate.price > live_price
            if direction == 1 else candidate.price < live_price
        )
        distance = abs(candidate.price - entry_price)
        if beyond_entry and beyond_live and distance <= maximum_distance:
            eligible.append(ScalpTarget(candidate.price, candidate.source, distance))

    return min(eligible, key=lambda item: item.distance) if eligible else None


class CountertrendScalpTargetTests(unittest.TestCase):
    def test_bullish_scalp_uses_nearest_active_opposing_high(self):
        chosen = nearest_scalp_target(
            1, 100, 103, 5, 2,
            [
                Target(115, 1, "liquidity"),
                Target(110, 1, "swing structure"),
                Target(95, -1, "liquidity"),
            ],
        )
        self.assertEqual(chosen, ScalpTarget(110, "swing structure", 10))

    def test_bearish_scalp_uses_nearest_active_opposing_low(self):
        chosen = nearest_scalp_target(
            -1, 100, 97, 5, 2,
            [
                Target(85, -1, "liquidity"),
                Target(90, -1, "internal structure"),
                Target(105, 1, "liquidity"),
            ],
        )
        self.assertEqual(chosen, ScalpTarget(90, "internal structure", 10))

    def test_consumed_or_broken_targets_are_not_eligible(self):
        chosen = nearest_scalp_target(
            1, 100, 102, 5, 2,
            [Target(105, 1, "liquidity", active=False),
             Target(110, 1, "swing structure", active=True)],
        )
        self.assertEqual(chosen, ScalpTarget(110, "swing structure", 10))

    def test_target_at_or_behind_live_price_is_not_eligible(self):
        chosen = nearest_scalp_target(
            1, 100, 110, 10, 2,
            [Target(105, 1, "liquidity"), Target(110, 1, "swing structure")],
        )
        self.assertIsNone(chosen)

    def test_target_beyond_configured_atr_distance_is_not_eligible(self):
        chosen = nearest_scalp_target(
            -1, 100, 98, 2, 2,
            [Target(95, -1, "liquidity")],  # 5 points < 4-point cap is false.
        )
        self.assertIsNone(chosen)

    def test_nearest_candidate_wins_even_when_structure_is_considered_after_liquidity(self):
        chosen = nearest_scalp_target(
            1, 100, 101, 5, 2,
            [Target(112, 1, "liquidity"),
             Target(106, 1, "internal structure"),
             Target(108, 1, "swing structure")],
        )
        self.assertEqual(chosen, ScalpTarget(106, "internal structure", 6))

    def test_no_target_means_no_scalp_entry(self):
        self.assertIsNone(nearest_scalp_target(
            1, 100, 102, 2, 2,
            [Target(99, 1, "liquidity"), Target(106, -1, "liquidity")],
        ))

    def test_invalid_direction_or_atr_inputs_are_rejected(self):
        with self.assertRaises(ValueError):
            nearest_scalp_target(0, 100, 101, 2, 2, [])
        with self.assertRaises(ValueError):
            nearest_scalp_target(1, 100, 101, 0, 2, [])

    def test_pine_source_requires_a_target_before_accepting_scalp_entry(self):
        source_path = Path(__file__).resolve().parents[1] / "pine" / "liquidity_structure_engine.pine"
        source = source_path.read_text(encoding="utf-8")
        self.assertIn('Maximum countertrend scalp target distance (LTF ATR)', source)
        self.assertIn("candidateTarget > intrabarClose", source)
        self.assertIn("candidateTarget < intrabarClose", source)
        self.assertIn("liquidityLevelStates, targetIndex) == 0", source)
        self.assertIn("swingStructureUntouched", source)
        self.assertIn("internalStructureUntouched", source)
        self.assertIn("float acceptedEntryPrice = armedEntryScalpOnly and na(scalpTargetPrice) ? na : selectedEntryPrice", source)
        self.assertIn("no scalp entry", source.lower())


if __name__ == "__main__":
    unittest.main()
