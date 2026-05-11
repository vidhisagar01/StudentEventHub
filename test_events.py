"""
test_events.py
PRE-WRITTEN PYTEST TESTS — DO NOT MODIFY
Student Event Hub · LJ University Semester I Practical Exam

Run with:  pytest test_events.py -v
"""

import os
import csv
import pytest
from events_processor import (
    load_events,
    filter_by_category,
    count_seats,
    get_upcoming_events,
)

# ── Path to the test CSV ───────────────────────────────────────
CSV_PATH = 'events.csv'


# ── Test 1: load_events reads all 10 events ────────────────────
def test_load_events_count():
    """Test 1 — load_events() should return exactly 10 events."""
    events = load_events(CSV_PATH)
    assert len(events) == 10, (
        f"Expected 10 events, got {len(events)}. "
        "Check that events.csv has 10 data rows and load_events reads all of them."
    )


# ── Test 2: filter_by_category returns correct events ─────────
def test_filter_by_category():
    """Test 2 — filter_by_category() should return only Technical events."""
    events = load_events(CSV_PATH)
    technical = filter_by_category(events, 'Technical')
    assert len(technical) == 2, (
        f"Expected 2 Technical events (Tech Fest & Robotics), got {len(technical)}."
    )
    names = [e['Name'] for e in technical]
    assert 'Tech Fest 2025' in names, "'Tech Fest 2025' not found in Technical events."
    assert 'Robotics Challenge' in names, "'Robotics Challenge' not found in Technical events."


# ── Test 3: count_seats returns correct total ─────────────────
def test_count_seats():
    """Test 3 — count_seats() should return the correct total seat count."""
    events = load_events(CSV_PATH)
    total = count_seats(events)
    # Sum of all Seats in events.csv:
    # 120+300+200+40+80+500+60+150+50+350 = 1850
    assert total == 1850, (
        f"Expected total seats = 1850, got {total}. "
        "Check that Seats column is converted to int and all rows are summed."
    )


# ── Test 4: get_upcoming_events sorts by date ─────────────────
def test_get_upcoming_events_sorted():
    """Test 4 — get_upcoming_events() should return events sorted earliest first."""
    events = load_events(CSV_PATH)
    upcoming = get_upcoming_events(events)
    # First event should be Freshers Welcome Party (2025-08-10)
    assert upcoming[0]['Name'] == 'Freshers Welcome Party', (
        f"Expected first event to be 'Freshers Welcome Party' (2025-08-10), "
        f"got '{upcoming[0]['Name']}'. Events must be sorted by Date ascending."
    )
    # Last event should be Career Fair 2025 (2025-10-18)
    assert upcoming[-1]['Name'] == 'Career Fair 2025', (
        f"Expected last event to be 'Career Fair 2025' (2025-10-18), "
        f"got '{upcoming[-1]['Name']}'."
    )


# ── Test 5: missing CSV is handled gracefully ─────────────────
def test_missing_file_graceful():
    """Test 5 — load_events() should return [] and not crash on a missing file."""
    result = load_events('nonexistent_file_xyz.csv')
    assert result == [], (
        f"Expected empty list for missing file, got {result}. "
        "Use os.path.exists() to check before opening."
    )
