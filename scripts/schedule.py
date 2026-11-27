import argparse
from datetime import date, timedelta

def dates(start, count, per_week=3):
    if count < 1 or not 1 <= per_week <= 7:
        raise ValueError("Provide a positive count and a rate of one to seven per week")
    return [start + timedelta(days=index * 7 // per_week) for index in range(count)]

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Preview local draft dates")
    parser.add_argument("start", type=date.fromisoformat)
    parser.add_argument("count", type=int)
    parser.add_argument("--per-week", type=int, default=3)
    args = parser.parse_args()
    for index, day in enumerate(dates(args.start, args.count, args.per_week), 1):
        print(f"{index:2}  {day.isoformat()}")
    print("Next: approve dates for local drafts")
