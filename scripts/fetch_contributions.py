"""Collect the exact daily totals visible on a public GitHub profile."""
import argparse
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
import json
from pathlib import Path
import re
from urllib.parse import urlencode
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
LOGIN = "abhishekpandey-swe"


class Calendar(HTMLParser):
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.labels = {}
        self.label = None

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "td" and "ContributionCalendar-day" in attrs.get("class", "").split():
            self.cells[attrs["id"]] = (attrs["data-date"], int(attrs["data-level"]))
        if tag == "tool-tip" and attrs.get("for", "").startswith("contribution-day-component-"):
            self.label = attrs["for"]
            self.labels[self.label] = ""

    def handle_data(self, data):
        if self.label is not None:
            self.labels[self.label] += data

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.label = None

    def days(self):
        result = {}
        for key, (day, level) in self.cells.items():
            label = self.labels.get(key, "").strip()
            match = re.match(r"(No|[0-9][0-9,]*) contributions? on ", label)
            if not match:
                raise ValueError(f"Missing or unfamiliar contribution label for {day}")
            count = 0 if match[1] == "No" else int(match[1].replace(",", ""))
            if not (0 <= level <= 4 and bool(level) == bool(count)):
                raise ValueError(f"Inconsistent count and level for {day}")
            if day in result:
                raise ValueError(f"Duplicate calendar day {day}")
            result[day] = {"date": day, "count": count, "level": level}
        return result


def snapshot(end, read_calendar):
    start = end - timedelta(days=364)
    found = {}
    for year in range(start.year, end.year + 1):
        first = max(start, date(year, 1, 1))
        last = min(end, date(year, 12, 31))
        calendar = Calendar()
        calendar.feed(read_calendar(first, last))
        rows = calendar.days()
        found.update((day, row) for day, row in rows.items()
                     if first.isoformat() <= day <= last.isoformat())

    expected = [(start + timedelta(days=i)).isoformat() for i in range(365)]
    missing = [day for day in expected if day not in found]
    if missing:
        raise ValueError(f"GitHub calendar incomplete: {len(missing)} missing days, first {missing[0]}")
    return {"login": LOGIN, "source": f"https://github.com/{LOGIN}",
            "start": start.isoformat(), "end": end.isoformat(),
            "days": [found[day] for day in expected]}


def fetch(first, last):
    query = urlencode({"from": first.isoformat(), "to": last.isoformat()})
    request = Request(f"https://github.com/users/{LOGIN}/contributions?{query}",
                      headers={"User-Agent": f"{LOGIN}-profile-calendar", "Accept-Language": "en-US"})
    with urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--end", type=date.fromisoformat,
                        default=datetime.now(timezone.utc).date(),
                        help="Last day to collect (default: today UTC)")
    args = parser.parse_args()
    data = snapshot(args.end, fetch)
    path = ROOT / "data/contributions.json"
    pending = path.with_suffix(".tmp")
    pending.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    pending.replace(path)
    print(f"{len(data['days'])} days collected through {data['end']}")

