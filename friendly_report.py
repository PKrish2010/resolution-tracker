# Bonus: Friendly report
# Prints each resolution's results as a sentence, using report() from tracker.py.
# Run it with: python friendly_report.py

from data import GOALS, RAW_LOG, TODAY
from tracker import report


# Put the number and the word together: "1 day" but "3 days".
def count(number, unit):
    if number == 1:
        unit = unit[:-1]  # drop the "s"
    return f"{number} {unit}"


# Turn one report row into a sentence.
def friendly(row):
    resolution, days, longest, current, unit = row
    if days == 0:
        return f"{resolution}: no check ins yet."

    sentence = f"{resolution}: {count(days, 'days')} done, longest streak {count(longest, unit)}"
    if current > 0:  # only mention the current streak if there is one
        sentence += f", current streak {count(current, unit)}"
    return sentence + "."


if __name__ == "__main__":
    print(f"Your resolutions as of {TODAY}:")
    for row in report(RAW_LOG, GOALS, TODAY):
        print(friendly(row))
