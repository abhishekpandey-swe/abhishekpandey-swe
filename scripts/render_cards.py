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
           f'{rect(0, 0, w, h - 3, background, 14 if name == "activity" else 8)}\n{body}\n</svg>\n')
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

    # Activity card color palette.
    background = "#f3f3f1"
    black = "#111111"
    accent = "#2f55ff"
    muted = "#6e6e73"
    silver = "#c9c9c4"
    divider = "#dcdcd7"

    # Calculate monthly contribution statistics.
    monthly = Counter()

    for row in days:
        monthly[row["date"][:7]] += row["count"]

    largest = max(monthly.values(), default=0)
    peak_month = max(monthly, key=monthly.get, default=None)

    active_days = sum(row["count"] > 0 for row in days)
    busiest_day = max(
        (row["count"] for row in days),
        default=0,
    )

    # SVG animation engine.
    animation = """
    <style>
        @keyframes rise {
            from {
                opacity: 0;
                transform: translateY(16px);
            }
            to {
                opacity: 1;
                transform: none;
            }
        }

        @keyframes fade {
            from { opacity: 0; }
            to { opacity: 1; }
        }

        @keyframes grow {
            from { transform: scaleY(0); }
            to { transform: scaleY(1); }
        }

        @keyframes pop {
            0% {
                opacity: 0;
                transform: scale(.3);
            }
            70% {
                opacity: 1;
                transform: scale(1.15);
            }
            100% {
                opacity: 1;
                transform: none;
            }
        }

        .rise {
            animation: rise .8s
                cubic-bezier(.2,.7,.2,1) both;
        }

        .fade {
            animation: fade .9s ease-out both;
        }

        .grow {
            transform-box: fill-box;
            transform-origin: bottom;
            animation: grow .8s
                cubic-bezier(.2,.7,.2,1) both;
        }

        .pop {
            transform-box: fill-box;
            transform-origin: center;
            animation: pop .4s ease-out both;
        }

        @media (prefers-reduced-motion: reduce) {
            .rise, .fade, .grow, .pop {
                animation: none !important;
                opacity: 1 !important;
                transform: none !important;
            }
        }
    </style>
    """

    body = animation

    # Dashboard heading.
    body += txt(
        40, 58,
        "THE LAST 365 DAYS ON GITHUB",
        12, muted, MONO,
        'class="fade" letter-spacing="1"',
    )

    body += (
        f'<text x="38" y="114" '
        f'font-family="{SERIF}" '
        f'font-size="49" fill="{black}" '
        f'class="rise">'
        f'{total:,} '
        f'<tspan font-style="italic">'
        f'contributions</tspan></text>'
    )

    # Animated monthly contribution bars.
    slot = 570 / max(1, len(monthly))
    bar_width = slot - 10

    for i, (month, count) in enumerate(monthly.items()):
        x = 40 + i * slot
        height = 140 * count / max(1, largest)
        delay = 0.25 + i * 0.07

        if month == peak_month and largest > 0:
            color = accent

        elif month == last.strftime("%Y-%m"):
            color = silver

        else:
            color = black

        month_date = date.fromisoformat(month + "-01")
        month_name = month_date.strftime("%b")

        body += (
            f'<rect class="grow" '
            f'style="animation-delay:{delay:.2f}s" '
            f'x="{x:.2f}" '
            f'y="{292 - height:.2f}" '
            f'width="{bar_width:.2f}" '
            f'height="{height:.2f}" '
            f'rx="4" fill="{color}">'
            f'<title>{month_date:%b %Y}: '
            f'{count:,} contributions</title>'
            f'</rect>'
        )

        body += txt(
            x + bar_width / 2,
            314,
            month_name,
            11, muted, MONO,
            f'class="fade" text-anchor="middle" '
            f'style="animation-delay:{delay:.2f}s"',
        )

        # Highlight the most productive month.
        if month == peak_month and largest > 0:
            body += txt(
                x + bar_width / 2,
                282 - height,
                f"{count:,}",
                11, accent, MONO,
                'class="pop" text-anchor="middle" '
                'style="animation-delay:1.6s"',
            )

    # Right-side contribution metrics.
    metrics = [
        (
            104,
            f"{current} days",
            f"current streak · longest {longest}",
        ),
        (
            196,
            f"{active_days} / {len(days)}",
            "active contribution days",
        ),
        (
            288,
            f"{busiest_day:,}",
            "on the busiest day",
        ),
    ]

    for i, (y, value, description) in enumerate(metrics):
        delay = 0.45 + i * 0.15

        body += (
            f'<g class="rise" '
            f'style="animation-delay:{delay:.2f}s">'
        )

        body += txt(
            650, y,
            value,
            36, black, SERIF,
        )

        body += txt(
            650, y + 24,
            description,
            12, muted, SANS,
        )

        body += "</g>"

    # Subtle horizontal dividers.
    body += rect(650, 148, 190, 1, divider)
    body += rect(650, 240, 190, 1, divider)

    body += txt(
        40, 332,
        "Rolling window · edge months may be partial",
        10, muted, SANS,
    )

    save(
        "activity",
        880,
        352,
        f"{total:,} contributions, "
        f"current streak {current} days, "
        f"longest streak {longest} days",
        body,
        background=background,
    )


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
