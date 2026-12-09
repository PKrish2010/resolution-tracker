# Run this any time: python check.py
# It runs your functions and tells you which levels work. You don't need to
# read or change this file. We run our own copy when we look at your code.
import copy
import traceback

import tracker as student
from data import CHECKINS, GOALS, RAW_LOG, TODAY

MORE_CHECKINS = [('2026-12-29', 'walk'),
 ('2026-12-30', 'walk'),
 ('2027-01-01', 'walk'),
 ('2027-01-02', 'walk'),
 ('2027-01-04', 'walk'),
 ('2027-01-05', 'walk'),
 ('2027-01-06', 'walk'),
 ('2026-12-22', 'swim'),
 ('2026-12-24', 'swim'),
 ('2026-12-29', 'swim'),
 ('2027-01-01', 'swim'),
 ('2027-01-06', 'swim')]

# (level, function, arguments, answers we accept)
CASES = [
    (1, "days_done", (CHECKINS, "read"), [9]),
    (1, "days_done", (CHECKINS, "gym"), [10]),
    (1, "days_done", (CHECKINS, "code"), [3]),
    (1, "days_done", (CHECKINS, "nap"), [0]),
    (1, "days_done", (MORE_CHECKINS, "walk"), [7]),
    (2, "daily_streaks", (CHECKINS, "read", "2027-01-21"), [(4, 0)]),
    (2, "daily_streaks", (CHECKINS, "gym", "2027-01-21"), [(3, 3)]),
    (2, "daily_streaks", (CHECKINS, "code", "2027-01-21"), [(3, 0)]),
    (2, "daily_streaks", (CHECKINS, "nap", "2027-01-21"), [(0, 0)]),
    (2, "daily_streaks", (MORE_CHECKINS, "walk", "2027-01-07"), [(3, 3)]),
    (3, "freeze_streaks", (CHECKINS, "read", "2027-01-21"), [(7, 0)]),
    (3, "freeze_streaks", (CHECKINS, "gym", "2027-01-21"), [(3, 3)]),
    (3, "freeze_streaks", (CHECKINS, "code", "2027-01-21"), [(3, 0)]),
    (3, "freeze_streaks", (CHECKINS, "nap", "2027-01-21"), [(0, 0)]),
    (3, "freeze_streaks", (MORE_CHECKINS, "walk", "2027-01-07"), [(7, 7)]),
    (4, "weekly_streaks", (CHECKINS, "gym", 3, "2027-01-21"), [(3, 3)]),
    (4, "weekly_streaks", (CHECKINS, "gym", 2, "2027-01-18"), [(3, 3)]),
    (4, "weekly_streaks", (CHECKINS, "read", 5, "2027-01-21"), [(1, 0)]),
    (4, "weekly_streaks", (MORE_CHECKINS, "swim", 2, "2027-01-07"), [(2, 2)]),
    (4, "weekly_streaks", (CHECKINS, "nap", 1, "2027-01-21"), [(0, 0)]),
    (5, "clean_log", (RAW_LOG, GOALS, TODAY), [([('2027-01-12', 'read'), ('2027-01-13', 'read'), ('2027-01-14', 'read'), ('2027-01-18', 'gym'), ('2027-01-19', 'gym'), ('2027-01-20', 'gym'), ('2027-01-21', 'code'), ('2027-01-21', 'read')], [6, 9, 10, 12, 13, 15])]),
    (5, "report", (RAW_LOG, GOALS, TODAY), [[('read', 4, 3, 1, 'days'), ('gym', 3, 1, 1, 'weeks'), ('code', 1, 1, 1, 'days')]]),
]


def plain(value):
    """Lists and tuples count as the same thing."""
    if isinstance(value, (list, tuple)):
        return [plain(v) for v in value]
    if isinstance(value, dict):
        return {k: plain(v) for k, v in value.items()}
    return value


def run_case(name, args, accepted):
    function = getattr(student, name, None)
    if function is None:
        return f"{name} is missing"
    args = copy.deepcopy(args)
    before = copy.deepcopy(args)
    try:
        got = function(*args)
    except Exception:
        return f"{name} crashed:\n" + traceback.format_exc(limit=-1)
    if args != before:
        return f"{name} changed the data it was given. Make a copy instead."
    if plain(got) not in [plain(a) for a in accepted]:
        return f"{name} gave {got!r}\n      expected {accepted[0]!r}"
    return None


def main():
    reached = 0
    for level in range(1, 6):
        problem = None
        for case_level, name, args, accepted in CASES:
            if case_level == level:
                problem = run_case(name, args, accepted)
                if problem:
                    break
        if problem:
            print(f"Level {level}: not yet")
            print(f"      {problem}")
        else:
            print(f"Level {level}: works")
            if reached == level - 1:
                reached = level
    print()
    print(f"You've finished Level {reached} of 5." if reached else "Start with Level 1.")


if __name__ == "__main__":
    main()
