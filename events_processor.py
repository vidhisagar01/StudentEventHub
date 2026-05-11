"""
events_processor.py
Student Event Hub — Python Events Processor
LJ University · Semester I Practical Exam

Implements the four required functions:
  - load_events(filepath)
  - filter_by_category(events, category)
  - count_seats(events)
  - get_upcoming_events(events)
"""

import csv
import os
from datetime import datetime


# ──────────────────────────────────────────────────────────────
# 1. load_events
# ──────────────────────────────────────────────────────────────
def load_events(filepath):
    """
    Read events from a CSV file.

    Parameters:
        filepath (str): Path to the events CSV file.

    Returns:
        list[dict]: A list of event dictionaries.
                    Returns an empty list and prints a warning
                    if the file does not exist.
    """
    if not os.path.exists(filepath):
        print(f"WARNING: File '{filepath}' not found. No events loaded.")
        return []

    events = []
    try:
        with open(filepath, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                # Convert Seats to integer for numeric operations
                row['Seats'] = int(row['Seats'])
                events.append(dict(row))
    except Exception as e:
        print(f"WARNING: Could not read '{filepath}': {e}")
        return []

    return events


# ──────────────────────────────────────────────────────────────
# 2. filter_by_category
# ──────────────────────────────────────────────────────────────
def filter_by_category(events, category):
    """
    Return events that match the given category (case-insensitive).

    Parameters:
        events   (list[dict]): List of event dicts (from load_events).
        category (str)       : Category string to match, e.g. 'Technical'.

    Returns:
        list[dict]: Filtered list of events in that category.
    """
    return [
        event for event in events
        if event.get('Category', '').lower() == category.lower()
    ]


# ──────────────────────────────────────────────────────────────
# 3. count_seats
# ──────────────────────────────────────────────────────────────
def count_seats(events):
    """
    Return the total number of available seats across all events.

    Parameters:
        events (list[dict]): List of event dicts.

    Returns:
        int: Sum of the Seats column.
    """
    return sum(event.get('Seats', 0) for event in events)


# ──────────────────────────────────────────────────────────────
# 4. get_upcoming_events
# ──────────────────────────────────────────────────────────────
def get_upcoming_events(events):
    """
    Return events sorted by Date (earliest first).

    Parameters:
        events (list[dict]): List of event dicts.

    Returns:
        list[dict]: Events sorted in ascending date order.
    """
    def parse_date(event):
        try:
            return datetime.strptime(event.get('Date', ''), '%Y-%m-%d')
        except ValueError:
            # Put unparseable dates at the end
            return datetime.max

    return sorted(events, key=parse_date)


# ──────────────────────────────────────────────────────────────
# Summary Report (runs when script is executed directly)
# ──────────────────────────────────────────────────────────────
def print_summary(events):
    """Print a formatted summary report to the console."""
    print("=" * 55)
    print("       STUDENT EVENT HUB — EVENTS SUMMARY REPORT")
    print("=" * 55)

    if not events:
        print("No events found.")
        return

    print(f"\nTotal events loaded : {len(events)}")
    print(f"Total seats available: {count_seats(events)}\n")

    print("── Upcoming Events (sorted by date) ──")
    for event in get_upcoming_events(events):
        print(f"  {event['Date']}  {event['Name']:<30}  {event['Venue']}")

    print("\n── Events by Category ──")
    categories = sorted(set(e['Category'] for e in events))
    for cat in categories:
        cat_events = filter_by_category(events, cat)
        seats = count_seats(cat_events)
        print(f"  {cat:<15}  {len(cat_events)} event(s)   {seats} seats")

    print("\n" + "=" * 55)


if __name__ == '__main__':
    FILEPATH = 'events.csv'
    events = load_events(FILEPATH)
    print_summary(events)
