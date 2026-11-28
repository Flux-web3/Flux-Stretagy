"""Reference tests for LTF FVG parent-leg association and projected-zone identity.

These tests model the association contract documented in ADR-031 and compare
its eligibility/identity rules independently of Pine. They do not execute or
compile the Pine indicator. Run with:
    python -m unittest discover -s tests -v
"""
from __future__ import annotations

import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Candidate:
    direction: int
    start_time: int
    confirmed_time: int
    midpoint: float = 100.0
    mitigated_before_parent_confirmation: bool = False


@dataclass(frozen=True)
class Parent:
    direction: int
    setup_id: int
    path: str  # "A" or "B"
    first_leg: tuple[int, int]
    second_leg: tuple[int, int]


@dataclass(frozen=True)
class Projected:
    zone_id: int
    slot: int
    source_confirmed_time: int
    parent_setup_id: int


def selected_leg(parent: Parent) -> tuple[int, int]:
    if parent.path == "A":
        return parent.first_leg
    if parent.path == "B":
        return parent.second_leg
    raise ValueError(f"unsupported parent path: {parent.path!r}")


def eligible(candidate: Candidate, parent: Parent) -> bool:
    leg_start, leg_end = selected_leg(parent)
    return (
        candidate.direction == parent.direction
        and candidate.start_time >= leg_start
        and candidate.confirmed_time <= leg_end
        and candidate.start_time <= candidate.confirmed_time
        and not candidate.mitigated_before_parent_confirmation
    )


class ProjectionLedger:
    """Small reference model of active identity, shared IDs and oldest eviction."""

    def __init__(self, maximum: int):
        if maximum < 1:
            raise ValueError("maximum must be positive")
        self.maximum = maximum
        self.next_id = 1
        self.active: list[Projected] = []

    def associate(self, candidate: Candidate, parent: Parent, slot: int) -> Projected | None:
        if not eligible(candidate, parent):
            return None
        duplicate = any(
            item.slot == slot
            and item.source_confirmed_time == candidate.confirmed_time
            and item.parent_setup_id == parent.setup_id
            for item in self.active
        )
        if duplicate:
            return None
        record = Projected(
            zone_id=self.next_id,
            slot=slot,
            source_confirmed_time=candidate.confirmed_time,
            parent_setup_id=parent.setup_id,
        )
        self.next_id += 1
        self.active.append(record)
        while len(self.active) > self.maximum:
            self.active.pop(0)
        return record


class ParentLegAssociationTests(unittest.TestCase):
    def setUp(self):
        self.bull_a = Parent(1, 101, "A", (100, 200), (220, 300))
        self.bull_b = Parent(1, 102, "B", (100, 200), (220, 300))
        self.bear_a = Parent(-1, 201, "A", (100, 200), (220, 300))

    def test_option_a_uses_first_leg_not_second_leg(self):
        self.assertTrue(eligible(Candidate(1, 110, 150), self.bull_a))
        self.assertFalse(eligible(Candidate(1, 230, 260), self.bull_a))

    def test_option_b_uses_second_leg_not_first_leg(self):
        self.assertTrue(eligible(Candidate(1, 230, 260), self.bull_b))
        self.assertFalse(eligible(Candidate(1, 110, 150), self.bull_b))

    def test_full_interval_containment_is_required(self):
        self.assertFalse(eligible(Candidate(1, 90, 150), self.bull_a))
        self.assertFalse(eligible(Candidate(1, 150, 210), self.bull_a))
        self.assertFalse(eligible(Candidate(1, 90, 210), self.bull_a))

    def test_exact_leg_boundaries_are_inclusive(self):
        self.assertTrue(eligible(Candidate(1, 100, 200), self.bull_a))
        self.assertTrue(eligible(Candidate(1, 220, 300), self.bull_b))

    def test_parent_and_candidate_directions_must_match(self):
        self.assertFalse(eligible(Candidate(-1, 110, 150), self.bull_a))
        self.assertFalse(eligible(Candidate(1, 110, 150), self.bear_a))
        self.assertTrue(eligible(Candidate(-1, 110, 150), self.bear_a))

    def test_pre_parent_confirmation_midpoint_mitigation_excludes_candidate(self):
        self.assertFalse(
            eligible(Candidate(1, 110, 150, mitigated_before_parent_confirmation=True),
                     self.bull_a)
        )
        self.assertTrue(eligible(Candidate(1, 110, 150), self.bull_a))

    def test_invalid_or_reversed_source_interval_is_rejected(self):
        self.assertFalse(eligible(Candidate(1, 150, 149), self.bull_a))

    def test_same_source_candidate_can_link_to_distinct_parent_setups(self):
        ledger = ProjectionLedger(maximum=10)
        candidate = Candidate(1, 110, 150)
        first = ledger.associate(candidate, self.bull_a, slot=1)
        second_parent = Parent(1, 103, "A", (100, 200), (220, 300))
        second = ledger.associate(candidate, second_parent, slot=1)
        self.assertEqual((first.parent_setup_id, second.parent_setup_id), (101, 103))
        self.assertNotEqual(first.zone_id, second.zone_id)

    def test_same_time_and_parent_in_different_slots_are_distinct(self):
        ledger = ProjectionLedger(maximum=10)
        candidate = Candidate(1, 110, 150)
        slot_one = ledger.associate(candidate, self.bull_a, slot=1)
        slot_two = ledger.associate(candidate, self.bull_a, slot=2)
        self.assertNotEqual(slot_one.zone_id, slot_two.zone_id)
        self.assertEqual([item.slot for item in ledger.active], [1, 2])

    def test_duplicate_active_slot_source_parent_association_is_rejected(self):
        ledger = ProjectionLedger(maximum=10)
        candidate = Candidate(1, 110, 150)
        first = ledger.associate(candidate, self.bull_a, slot=1)
        duplicate = ledger.associate(candidate, self.bull_a, slot=1)
        self.assertIsNotNone(first)
        self.assertIsNone(duplicate)
        self.assertEqual(len(ledger.active), 1)

    def test_ids_are_shared_monotonic_across_slots_and_parent_directions(self):
        ledger = ProjectionLedger(maximum=10)
        one = ledger.associate(Candidate(1, 110, 150), self.bull_a, slot=1)
        two = ledger.associate(Candidate(1, 110, 150), self.bull_a, slot=2)
        three = ledger.associate(Candidate(-1, 110, 150), self.bear_a, slot=3)
        self.assertEqual([one.zone_id, two.zone_id, three.zone_id], [1, 2, 3])

    def test_oldest_eviction_preserves_active_order_and_cap(self):
        ledger = ProjectionLedger(maximum=2)
        one = ledger.associate(Candidate(1, 110, 150), self.bull_a, slot=1)
        two = ledger.associate(Candidate(1, 110, 150), self.bull_a, slot=2)
        three = ledger.associate(Candidate(1, 110, 150), self.bull_a, slot=3)
        self.assertEqual([item.zone_id for item in ledger.active], [2, 3])
        self.assertEqual(len(ledger.active), 2)
        self.assertEqual((one.zone_id, two.zone_id, three.zone_id), (1, 2, 3))


if __name__ == "__main__":
    unittest.main()
