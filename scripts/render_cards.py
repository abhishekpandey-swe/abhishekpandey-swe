"""Render the GitHub README's self-contained editorial SVG cards."""
from collections import Counter
from datetime import date
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
IVORY, INK, MUTED = "#ffffff", "#181720", "#59555e"
BLUE, RED, AMBER = "#3155fc", "#c63428", "#ffc81a"
SANS, SERIF, MONO = "Arial,sans-serif", "Georgia,serif", "Consolas,monospace"


def txt(x, y, content, size=16, color=INK, font=SANS, extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-family="{font}" {extra}>{escape(str(content))}</text>')


def label(x, y, content, color=MUTED):
    return txt(x, y, content, 12, color, MONO, 'letter-spacing="1.4"')


def rect(x, y, w, h, color, radius=0):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>'


def lines(x, y, contents, step, **style):
    return "".join(txt(x, y + i * step, content, **style) for i, content in enumerate(contents))


def save(name, w, h, title, body, background=IVORY):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
           f'viewBox="0 0 {w} {h}" role="img" aria-labelledby="title">\n'
           f'<title id="title">{escape(title)}</title>\n'
           f'{rect(0, 0, w, h - 3, background, 8)}\n{body}\n</svg>\n')
    (ROOT / "cards" / f"{name}.svg").write_text(svg, encoding="utf-8")




def hero():
    """Render the editorial hero card with a high-resolution ASCII portrait."""

    portrait = (
        (ROOT / "assets/portrait.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    )

    italic = 'font-style="italic"'

    artwork = lines(
        465,
        37,
        portrait,
        3.2,
        size=3.5,
        color=INK,
        font=MONO,
        extra='xml:space="preserve" font-weight="bold"',
    )

    body = (
        rect(450, 24, 394, 322, IVORY, 5)

        + artwork


        + label(
            36, 57,
            "COMPUTER SCIENCE UNDERGRADUATE / 2027",
            BLUE,
        )

        + txt(
            34, 143,
            "Abhishek",
            85,
            font=SERIF,
        )

        + txt(
            36, 232,
            "Pandey",
            94,
            BLUE,
            SERIF,
            italic,
        )

        + lines(
            39, 274,
            [
                "I’m building backend systems and",
                "exploring how they behave at scale.",
            ],
            24,
            size=19,
        )

        + label(
            39, 343,
            "PORTFOLIO-ABHISHEKSWE.VERCEL.APP",
            BLUE,
        )
    )

    save(
        "hero",
        880,
        380,
        "Abhishek Pandey, computer science undergraduate, "
        "class of 2027. ASCII portrait.",
        body,
    )


def stats(days):
    run = longest = 0
    for row in days:
        run = run + 1 if row["count"] else 0
        longest = max(longest, run)
    current = 0
    # A streak through yesterday is still current while today is in progress.
    active = days if days[-1]["count"] else days[:-1]
    for row in reversed(active):
        if not row["count"]:
            break
        current += 1
    return sum(row["count"] for row in days), current, longest


def activity():
    snapshot = json.loads((ROOT / "data/contributions.json").read_text(encoding="utf-8"))
    days = snapshot["days"]
    first, last = date.fromisoformat(snapshot["start"]), date.fromisoformat(snapshot["end"])
    colors = ["#e8e3d9", "#c8d3ff", "#94a8ff", "#6280ff", BLUE]
    offset = (first.weekday() + 1) % 7
    grid = []
    last_month = None
    last_label_column = -3
    for index, row in enumerate(days, offset):
        column, weekday = divmod(index, 7)
        day = date.fromisoformat(row["date"])
        x = 57 + column * 14.8
        if day.month != last_month:
            if column - last_label_column >= 3:
                grid.append(txt(x, 105, day.strftime("%b"), 11, MUTED, MONO))
                last_label_column = column
            last_month = day.month
        grid.append(rect(round(x, 2), 115 + weekday * 13, 11, 10, colors[row["level"]], 2))

    body = (
        txt(35, 56, "Every day, in blue.", 37, BLUE, SERIF, 'font-style="italic"')
        + label(642, 49, "GITHUB CONTRIBUTIONS")
        + txt(35, 137, "M", 11, MUTED, MONO)
        + txt(35, 164, "W", 11, MUTED, MONO)
        + txt(35, 190, "F", 11, MUTED, MONO)
        + "".join(grid)
        + txt(35, 234, f"{first:%d %b %Y} – {last:%d %b %Y} · public profile calendar", 13, MUTED)
        + txt(694, 234, "Less", 12, MUTED)
        + "".join(rect(725 + i * 15, 224, 11, 10, color, 2) for i, color in enumerate(colors))
        + txt(803, 234, "More", 12, MUTED)
    )
    save("heatmap", 880, 255, f"GitHub contribution heatmap for {first} through {last}", body)

    total, current, longest = stats(days)
    monthly = Counter()
    for row in days:
        monthly[row["date"][:7]] += row["count"]
    body = label(35, 36, "GITHUB ACTIVITY / ROLLING 365 DAYS", BLUE)
    body += txt(35, 80, "A year of code.", 40, font=SERIF)
    for x, value, name in [(35, f"{total:,}", "Contributions"),
                           (337, f"{current} days", "Current streak"),
                           (610, f"{longest} days", "Longest streak")]:
        body += txt(x, 139, value, 36, BLUE, SERIF) + txt(x, 162, name, 14, MUTED)
    body += rect(35, 284, 810, 1, "#d8d2c5")
    slot = 810 / len(monthly)
    largest = max(1, *monthly.values())
    for i, (month, count) in enumerate(monthly.items()):
        x = round(35 + i * slot, 2)
        height = max(1, round(82 * count / largest))
        body += rect(x + 7, 283 - height, 32, height, BLUE, 2)
        body += txt(x + 23, 276 - height, f"{count:,}", 11, MUTED, MONO, 'text-anchor="middle"')
        body += txt(x + 23, 302, date.fromisoformat(month + "-01").strftime("%b"), 11, MUTED, MONO,
                    'text-anchor="middle"')
    body += txt(35, 328, "Monthly contributions · edge months may be partial", 13, MUTED)
    save("activity", 880, 349, f"{total:,} contributions, current streak {current} days, longest streak {longest} days", body)


def pillars():
    for name, theme, foreground, heading, copy in [
        ("Build", BLUE, "#ffffff", "Backend.", ["Python, APIs and databases.", "Design for reliability."]),
        ("Solve", RED, "#ffffff", "Algorithms.", ["Data structures and problem", "solving on LeetCode."]),
        ("Learn", AMBER, INK, "Systems.", ["Distributed systems and", "machine learning."]),
    ]:
        body = (label(23, 37, name.upper(), foreground)
                + txt(22, 101, heading, 37, foreground, SERIF, 'font-style="italic"')
                + lines(24, 139, copy, 22, size=17, color=foreground))
        save(name.lower(), 292, 188, f"{name}. {heading} {' '.join(copy)}", body, theme)


def projects():
    entries = [
        (BLUE, ["API Reliability &", "Observability Platform"],
         ["Track API health, latency and errors.", "Correlate metrics and logs to", "investigate failures."],
         ["FastAPI · PostgreSQL · Redis", "Prometheus · Grafana · Docker"]),
        (RED, ["Event-Driven Data", "Intelligence Platform"],
         ["Ingest and process Kafka events.", "Build real-time aggregates and", "make them available through an API."],
         ["Python · Kafka · FastAPI", "PostgreSQL · SQL · Docker"]),
        (AMBER, ["Distributed Job Execution", "& Workflow Engine"],
         ["Schedule background jobs across", "workers with retries and failure", "recovery."],
         ["Python · Celery · Redis", "FastAPI · PostgreSQL · Docker"]),
    ]
    save("projects-heading", 880, 80, "What I’m coding",
         txt(35, 56, "What I’m coding", 37, font=SERIF, extra='font-style="italic"'))
    for i, (accent, title, body, stack) in enumerate(entries, 1):
        content = (rect(20, 19, 252, 4, accent, 2)
                   + label(20, 51, f"PROJECT {i:02d} / PLANNED")
                   + lines(20, 88, title, 28, size=22, font=SERIF)
                   + lines(20, 151, body, 20, size=15)
                   + rect(20, 207, 252, 1, "#d8d2c5")
                   + lines(20, 232, stack, 18, size=12, color=MUTED, font=MONO))
        save(f"project-{i:02d}", 292, 271, f"{' '.join(title)}. Planned. {' '.join(body)}", content)


if __name__ == "__main__":
    (ROOT / "cards").mkdir(exist_ok=True)
    hero()
    activity()
    pillars()
    projects()
