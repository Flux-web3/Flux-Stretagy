"""Deterministic reference-contract tests for the two parent setup paths.

These tests encode the written Option A/Option B rules independently of Pine.
They do not import, compile, or execute the production indicator.
"""
from __future__ import annotations

import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class ParentEvidence:
    direction: int  # +1 bullish, -1 bearish
    qualifying_parent_sweep: bool
    first_leg_momentum: bool
    first_leg_bos: bool
    second_leg_momentum: bool
    second_leg_bos: bool
    second_leg_extreme_protected: bool
    first_leg_choch: bool = False
    second_leg_choch: bool = False
    post_confirmation_bos: bool = False
    pullback_bos: bool = False
    option_a_enabled: bool = True
    option_b_enabled: bool = True


@dataclass(frozen=True)
class Qualification:
    path: str
    entry_ob_leg: int


def qualify(evidence: ParentEvidence) -> tuple[Qualification, ...]:
    """Return every qualifying path; entry_ob_leg is 1 or 2."""
    if evidence.direction not in (-1, 1):
        raise ValueError("direction must be +1 (bullish) or -1 (bearish)")
    if not evidence.qualifying_parent_sweep:
        return ()

    results: list[Qualification] = []

    # Option A: first-leg momentum, with matching BOS in either directional leg.
    if (
        evidence.option_a_enabled
        and evidence.first_leg_momentum
        and (evidence.first_leg_bos or evidence.second_leg_bos)
    ):
        results.append(Qualification("A", 1))

    # Option B: no first-leg momentum/BOS; second leg supplies both and its
    # higher-low/lower-high remains protected. Pullback BOS is never counted.
    if (
        evidence.option_b_enabled
        and not evidence.first_leg_momentum
        and not evidence.first_leg_bos
        and evidence.second_leg_momentum
        and evidence.second_leg_bos
        and evidence.second_leg_extreme_protected
    ):
        results.append(Qualification("B", 2))

    return tuple(results)


class ParentSetupPathContractTests(unittest.TestCase):
    def base(self, **overrides: object) -> ParentEvidence:
        values = dict(
            direction=1,
            qualifying_parent_sweep=True,
            first_leg_momentum=True,
            first_leg_bos=False,
            second_leg_momentum=False,
            second_leg_bos=False,
            second_leg_extreme_protected=True,
        )
        values.update(overrides)
        return ParentEvidence(**values)

    def test_option_a_accepts_bos_in_first_leg_without_second_leg_bos(self):
        self.assertEqual(qualify(self.base(first_leg_bos=True)), (Qualification("A", 1),))

    def test_option_a_accepts_bos_in_second_leg_without_first_leg_bos(self):
        self.assertEqual(qualify(self.base(second_leg_bos=True)), (Qualification("A", 1),))

    def test_option_a_does_not_require_second_leg_momentum(self):
        result = qualify(self.base(first_leg_bos=True, second_leg_momentum=False))
        self.assertEqual(result, (Qualification("A", 1),))

    def test_option_a_rejects_when_neither_directional_leg_has_bos(self):
        self.assertEqual(qualify(self.base()), ())

    def test_without_first_leg_momentum_only_option_b_can_qualify(self):
        result = qualify(self.base(first_leg_momentum=False, second_leg_bos=True,
                                   second_leg_momentum=True))
        self.assertEqual(result, (Qualification("B", 2),))

    def test_option_b_requires_no_first_leg_momentum_or_bos(self):
        result = qualify(self.base(first_leg_momentum=False, first_leg_bos=False,
                                   second_leg_momentum=True, second_leg_bos=True))
        self.assertEqual(result, (Qualification("B", 2),))

    def test_option_b_rejects_if_first_leg_has_momentum(self):
        self.assertEqual(
            qualify(self.base(first_leg_momentum=True, first_leg_bos=False,
                              second_leg_momentum=True, second_leg_bos=True)),
            (Qualification("A", 1),),
        )

    def test_option_b_rejects_if_first_leg_has_bos(self):
        self.assertEqual(
            qualify(self.base(first_leg_momentum=False, first_leg_bos=True,
                              second_leg_momentum=True, second_leg_bos=True)),
            (),
        )

    def test_option_b_rejects_if_second_leg_lacks_momentum(self):
        self.assertEqual(
            qualify(self.base(first_leg_momentum=False, second_leg_momentum=False,
                              second_leg_bos=True)),
            (),
        )

    def test_option_b_rejects_if_second_leg_lacks_bos(self):
        self.assertEqual(
            qualify(self.base(first_leg_momentum=False, second_leg_momentum=True,
                              second_leg_bos=False)),
            (),
        )

    def test_option_b_rejects_if_second_leg_extreme_is_not_protected(self):
        self.assertEqual(
            qualify(self.base(first_leg_momentum=False, second_leg_momentum=True,
                              second_leg_bos=True, second_leg_extreme_protected=False)),
            (),
        )

    def test_choch_only_events_never_substitute_for_bos(self):
        self.assertEqual(qualify(self.base(first_leg_choch=True)), ())
        self.assertEqual(qualify(self.base(first_leg_momentum=False,
                                           second_leg_momentum=True,
                                           second_leg_choch=True)), ())

    def test_bos_after_parent_confirmation_is_not_counted(self):
        self.assertEqual(qualify(self.base(post_confirmation_bos=True)), ())

    def test_pullback_only_bos_never_qualifies_either_path(self):
        self.assertEqual(qualify(self.base(pullback_bos=True)), ())
        self.assertEqual(
            qualify(self.base(first_leg_momentum=False, second_leg_momentum=True,
                              second_leg_bos=False, pullback_bos=True)),
            (),
        )

    def test_parent_liquidity_sweep_is_mandatory(self):
        self.assertEqual(qualify(self.base(qualifying_parent_sweep=False,
                                           first_leg_bos=True)), ())

    def test_entry_ob_leg_is_path_specific(self):
        option_a = qualify(self.base(first_leg_bos=True))
        option_b = qualify(self.base(first_leg_momentum=False, second_leg_momentum=True,
                                     second_leg_bos=True))
        self.assertEqual(option_a[0].entry_ob_leg, 1)
        self.assertEqual(option_b[0].entry_ob_leg, 2)

    def test_option_toggles_are_independent(self):
        self.assertEqual(qualify(self.base(first_leg_bos=True, option_a_enabled=False)), ())
        self.assertEqual(
            qualify(self.base(first_leg_momentum=False, second_leg_momentum=True,
                              second_leg_bos=True, option_b_enabled=False)),
            (),
        )

    def test_bullish_and_bearish_paths_are_mirrored(self):
        for direction in (1, -1):
            option_a = qualify(self.base(direction=direction, first_leg_bos=True))
            option_b = qualify(self.base(direction=direction, first_leg_momentum=False,
                                         second_leg_momentum=True, second_leg_bos=True))
            self.assertEqual(option_a, (Qualification("A", 1),))
            self.assertEqual(option_b, (Qualification("B", 2),))

    def test_invalid_direction_is_rejected(self):
        with self.assertRaises(ValueError):
            qualify(self.base(direction=0))


if __name__ == "__main__":
    unittest.main()
