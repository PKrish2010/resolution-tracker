# New Year's Resolution Tracker
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from datetime import date, timedelta

from data import CHECKINS, GOALS, RAW_LOG, TODAY


# -------- Level 1 --------
# How many different days have a check in for this resolution.
def days_done(checkins, resolution):
    days = set()

    for day,name in checkins:
        if name == resolution:
            days.add(day)
    return len(days)


# -------- Level 2 --------
# (longest, current) streak of days in a row. A missed day breaks it.
def get_days(checkins, resolution):
    days = set()
    for day, name in checkins:
        if name == resolution:
            days.add(date.fromisoformat(day))
    return days

def daily_streaks(checkins, resolution, today):
    days = get_days(checkins, resolution)
    if not days:
        return (0, 0)

    today = date.fromisoformat(today)
    longest = 0
    streak = 0
    day = min(days)  # start at the first check in
    while day <= today:
        if day in days:
            streak += 1
            longest = max(longest, streak)
        elif day != today:  # today isn't over, so it can't break the streak
            streak = 0
        day += timedelta(days=1)
    return (longest, streak)


# -------- Level 3 --------
# Same as Level 2, with one freeze per calendar month.
def freeze_streaks(checkins, resolution, today):
    days = get_days(checkins, resolution)
    if not days:
        return (0, 0)

    today = date.fromisoformat(today)
    longest = 0
    streak = 0
    frozen_months = set()  # months that already used their freeze
    day = min(days)
    while day <= today:
        month = (day.year, day.month)
        if day in days:
            streak += 1
            longest = max(longest, streak)
        elif day != today:
            if month in frozen_months:
                streak = 0  # freeze already used, so the streak breaks
            else:
                frozen_months.add(month)  # use the freeze, keep the streak
        day += timedelta(days=1)
    return (longest, streak)


# -------- Level 4 --------
# (longest, current) streak of weeks in a row that met the goal.
def weekly_streaks(checkins, resolution, per_week, today):
    days = get_days(checkins, resolution)
    if not days:
        return (0, 0)

    # weekday() is 0 on Monday, so this steps back to that week's Monday.
    first = min(days)
    today = date.fromisoformat(today)
    monday = first - timedelta(days=first.weekday())
    this_monday = today - timedelta(days=today.weekday())

    longest = 0
    streak = 0
    while monday <= this_monday:
        # Count the days with a check in, Monday to Sunday.
        count = 0
        for i in range(7):
            if monday + timedelta(days=i) in days:
                count += 1

        if count >= per_week:
            streak += 1
            longest = max(longest, streak)
        elif monday != this_monday:  # this week isn't over yet
            streak = 0
        monday += timedelta(days=7)
    return (longest, streak)


# -------- Level 5 --------
# Turn the messy log into check ins. Returns (checkins, bad_lines).
def clean_log(lines, goals, today):
    return None


# One row per resolution: (resolution, days, longest, current, unit).
def report(lines, goals, today):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(days_done(CHECKINS, "read"))
