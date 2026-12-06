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
           f'{rect(0, 0, w, h - 3, background, 14 if name in ("activity", "heatmap") else 8)}\n{body}\n</svg>\n')
    (ROOT / "cards" / f"{name}.svg").write_text(svg, encoding="utf-8")





def hero():
    """Render the premium dark animated hero banner."""

    background = "#ffffff"
    foreground = "#181720"
    accent = "#3155fc"

    # Preserve the original high-resolution ASCII portrait.
    portrait = (
        (ROOT / "assets/portrait.txt")
        .read_text(encoding="utf-8")
        .splitlines()
    )

    animation = """
    <style>
        @keyframes rise {
            from {
                opacity: 0;
                transform: translateY(22px);
            }
            to {
                opacity: 1;
                transform: none;
            }
        }

        @keyframes roll {
            from {
                opacity: 0;
                transform: translateY(90px);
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
            from { transform: scaleX(0); }
            to { transform: scaleX(1); }
        }

        @keyframes sheen {
            0% {
                transform: translateX(-250px)
                    skewX(-18deg);
            }
            25%, 100% {
                transform: translateX(1050px)
                    skewX(-18deg);
            }
        }

        .rise {
            animation: rise .8s
                cubic-bezier(.2,.7,.2,1) both;
        }

        .roll {
            animation: roll 1s
                cubic-bezier(.15,.8,.2,1) both;
        }

        .fade {
            animation: fade .9s ease both;
        }

        .grow {
            transform-box: fill-box;
            transform-origin: left;
            animation: grow 1s ease both;
        }

        .sheen {
            animation: sheen 7s
                ease-in-out 2s infinite both;
        }

        @media (prefers-reduced-motion: reduce) {
            .rise, .roll, .fade, .grow {
                animation: none !important;
                opacity: 1 !important;
                transform: none !important;
            }

            .sheen {
                display: none;
            }
        }
    </style>
    """

    definitions = f"""
    <defs>
        <clipPath id="hero-card">
            <rect width="880"
                  height="377"
                  rx="14"/>
        </clipPath>

        <clipPath id="first-name">
            <rect x="27" y="66"
                  width="430" height="94"/>
        </clipPath>

        <clipPath id="last-name">
            <rect x="27" y="159"
                  width="430" height="91"/>
        </clipPath>

        <clipPath id="portrait-area">
            <rect x="458" y="28"
                  width="390" height="316"
                  rx="8"/>
        </clipPath>

        <linearGradient id="hero-shine"
                x1="0%" x2="100%">
    <stop offset="0"
          stop-color="#b8c5e8"
          stop-opacity="0"/>

    <stop offset=".5"
          stop-color="#b8c5e8"
          stop-opacity=".12"/>

    <stop offset="1"
          stop-color="#b8c5e8"
          stop-opacity="0"/>
</linearGradient>

        <radialGradient id="portrait-halo">
            <stop offset="0"
                  stop-color="{accent}"
                  stop-opacity=".10"/>

            <stop offset="1"
                  stop-color="{accent}"
                  stop-opacity="0"/>
        </radialGradient>
    </defs>
    """

    # Preserve the original ASCII dimensions and typography.
    artwork = lines(
        465,
        37,
        portrait,
        3.2,
        size=3.5,
        color=foreground,
        font=MONO,
        extra='xml:space="preserve" font-weight="bold"',
    )

    body = animation + definitions

    # Rounded dark banner.
    body += '<g clip-path="url(#hero-card)">'
    body += rect(0, 0, 880, 377, background, 14)


    # Animated academic designation.
    body += txt(
        36,
        57,
        "COMPUTER SCIENCE UNDERGRADUATE / 2027",
        12,
        accent,
        MONO,
        'class="rise" letter-spacing="1.4"',
    )

    # Rolling entrance for the first name.
    body += '<g clip-path="url(#first-name)">'

    body += txt(
        34,
        143,
        "Abhishek",
        85,
        foreground,
        SERIF,
        'class="roll" style="animation-delay:.2s"',
    )

    body += "</g>"

    # Delayed rolling entrance for the surname.
    body += '<g clip-path="url(#last-name)">'

    body += txt(
        36,
        232,
        "Pandey",
        94,
        accent,
        SERIF,
        'class="roll" font-style="italic" '
        'style="animation-delay:.4s"',
    )

    body += "</g>"

    # Animated blue signature underline.
    body += (
        f'<rect class="grow" '
        f'style="animation-delay:.7s" '
        f'x="39" y="249" '
        f'width="45" height="3" '
        f'rx="1.5" fill="{accent}"/>'
    )

    # Sequential professional introduction.
    body += txt(
        39,
        280,
        "I’m building backend systems and",
        19,
        foreground,
        SANS,
        'class="rise" style="animation-delay:.8s"',
    )

    body += txt(
        39,
        304,
        "exploring how they behave at scale.",
        19,
        foreground,
        SANS,
        'class="rise" style="animation-delay:.95s"',
    )

    # Animated portfolio address.
    body += (
        '<g class="rise" '
        'style="animation-delay:1.15s">'
    )

    body += label(
        39,
        343,
        "PORTFOLIO-ABHISHEKSWE.VERCEL.APP",
        accent,
    )

    body += txt(
        355,
        343,
        "↗",
        15,
        accent,
        SANS,
    )

    body += "</g>"

    # Smooth appearance of the real ASCII portrait.
    body += '<g clip-path="url(#portrait-area)">'

    body += (
        '<g class="fade" '
        'style="animation-delay:.55s">'
        + artwork
        + "</g>"
    )

    body += "</g>"

    # Repeating diagonal glass-like shining effect.
    body += (
        '<rect class="sheen" '
        'x="0" y="-60" '
        'width="130" height="490" '
        'fill="url(#hero-shine)"/>'
    )

    body += "</g>"

    # Export the animated, self-contained SVG.
    save(
        "hero",
        880,
        380,
        "Abhishek Pandey, computer science undergraduate, "
        "class of 2027. ASCII portrait.",
        body,
        background="none",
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
   
   
    # ==========================================
    # SIGNATURE FUSION — CONTRIBUTION HEATMAP
    # ==========================================

    background = "#ffffff"
    foreground = "#181720"
    muted = "#59555e"
    accent = "#3155fc"
    divider = "#e2e2e2"

    colors = [
        "#eeeeec",
        "#c8c8c8",
        "#858585",
        "#181720",
        "#3155fc",
    ]

    animation = """
    <style>

        /* =================================
           ENTRANCE ANIMATIONS
           ================================= */

        @keyframes cellin {
            0% {
                opacity: 0;
                transform: scale(.2);
            }

            70% {
                opacity: 1;
                transform: scale(1.13);
            }

            100% {
                opacity: 1;
                transform: scale(1);
            }
        }

        @keyframes rise {
            from {
                opacity: 0;
                transform: translateY(12px);
            }

            to {
                opacity: 1;
                transform: translateY(0);
            }
        }


        /* =================================
           QUANTUM WAVE
           ================================= */

        @keyframes quantum-wave {
            0%, 14%, 100% {
                transform: scale(1);
                fill-opacity: 1;
            }

            6% {
                transform: scale(1.22);
                fill-opacity: .65;
            }
        }


        /* =================================
           NEURAL PULSE
           ================================= */

        @keyframes neural-pulse {
            0%, 100% {
                opacity: 0;
                transform: scale(.85);
            }

            8% {
                opacity: .85;
                transform: scale(1.05);
            }

            17% {
                opacity: 0;
                transform: scale(1.2);
            }
        }


        /* =================================
           SILVER SWEEP
           ================================= */

        @keyframes silver-sweep {
            0% {
                transform:
                    translateX(-240px)
                    skewX(-18deg);
            }

            12.5%, 100% {
                transform:
                    translateX(1100px)
                    skewX(-18deg);
            }
        }


        /* =================================
           STATUS INDICATOR
           ================================= */

        @keyframes heartbeat {
            0%, 100% {
                opacity: 1;
            }

            50% {
                opacity: .35;
            }
        }

        @keyframes status-ring {
            0% {
                opacity: .65;
                transform: scale(1);
            }

            65%, 100% {
                opacity: 0;
                transform: scale(2.6);
            }
        }


        /* =================================
           ANIMATION CLASSES
           ================================= */

        .cell-entry {
            transform-box: fill-box;
            transform-origin: center;

            animation:
                cellin .48s
                cubic-bezier(.2,.8,.2,1)
                both;
        }

        .quantum {
            transform-box: fill-box;
            transform-origin: center;

            animation:
                quantum-wave 12s
                ease-in-out infinite;
        }

        .neural {
            opacity: 0;

            transform-box: fill-box;
            transform-origin: center;

            animation:
                neural-pulse 12s
                ease-in-out infinite;
        }

        .rise {
            animation:
                rise .8s
                cubic-bezier(.2,.7,.2,1)
                both;
        }

        .silver {
            animation:
                silver-sweep 12s
                ease-in-out 8s
                infinite both;
        }

        .live {
            animation:
                heartbeat 2s
                ease-in-out infinite;
        }

        .live-ring {
            transform-box: fill-box;
            transform-origin: center;

            animation:
                status-ring 2s
                ease-out infinite;
        }


        /* =================================
           ACCESSIBILITY
           ================================= */

        @media (prefers-reduced-motion: reduce) {

            .cell-entry,
            .quantum,
            .rise,
            .live {
                animation: none !important;
                opacity: 1 !important;
                transform: none !important;
                fill-opacity: 1 !important;
            }

            .neural,
            .silver,
            .live-ring {
                display: none !important;
            }
        }

    </style>
    """

    definitions = """
    <defs>

        <clipPath id="heatmap-grid">
            <rect
                x="53"
                y="100"
                width="793"
                height="113"
                rx="5"
            />
        </clipPath>

        <linearGradient
            id="heatmap-silver"
            x1="0%"
            y1="0%"
            x2="100%"
            y2="0%">

            <stop
                offset="0%"
                stop-color="#b8c5e8"
                stop-opacity="0"
            />

            <stop
                offset="50%"
                stop-color="#b8c5e8"
                stop-opacity=".22"
            />

            <stop
                offset="100%"
                stop-color="#b8c5e8"
                stop-opacity="0"
            />

        </linearGradient>

    </defs>
    """

    # Align calendar to Sunday.
    offset = (first.weekday() + 1) % 7

    grid = []
    month_labels = []

    last_month = None
    last_label_column = -3

    # ==========================================
    # GENERATE CONTRIBUTION CELLS
    # ==========================================

    for index, row in enumerate(days, offset):

        column, weekday = divmod(index, 7)

        day = date.fromisoformat(row["date"])

        level = row["level"]

        x = 57 + column * 14.8
        y = 105 + weekday * 15

        entrance_delay = (
            .35
            + column * .024
            + weekday * .027
        )

        wave_delay = (
            2.5
            + column * .035
            + weekday * .015
        )

        # --------------------------------------
        # Animated month labels
        # --------------------------------------

        month_key = (day.year, day.month)

        if month_key != last_month:

            if column - last_label_column >= 3:

                month_labels.append(
                    txt(
                        x,
                        93,
                        day.strftime("%b"),
                        11,
                        muted,
                        MONO,
                        f'class="rise" '
                        f'style="animation-delay:'
                        f'{column * .012:.3f}s"',
                    )
                )

                last_label_column = column

            last_month = month_key

        # --------------------------------------
        # Elastic cell entrance
        # --------------------------------------

        grid.append(
            f'<g class="cell-entry" '
            f'style="animation-delay:'
            f'{entrance_delay:.3f}s">'
        )

        # --------------------------------------
        # Quantum wave animation
        # --------------------------------------

        grid.append(
            f'<rect class="quantum" '
            f'style="animation-delay:'
            f'{wave_delay:.3f}s" '
            f'x="{x:.2f}" '
            f'y="{y:.2f}" '
            f'width="11.5" '
            f'height="11.5" '
            f'rx="2.3" '
            f'fill="{colors[level]}">'
            f'<title>'
            f'{day:%d %b %Y}: '
            f'{row["count"]} contributions'
            f'</title>'
            f'</rect>'
        )

        # --------------------------------------
        # Neural pulses on selected active days
        # --------------------------------------

        if level >= 3 and index % 3 == 0:

            pulse_delay = (
                5.5
                + (index % 9) * .075
            )

            grid.append(
                f'<rect class="neural" '
                f'style="animation-delay:'
                f'{pulse_delay:.3f}s" '
                f'x="{x - .6:.2f}" '
                f'y="{y - .6:.2f}" '
                f'width="12.7" '
                f'height="12.7" '
                f'rx="2.8" '
                f'fill="none" '
                f'stroke="{accent}" '
                f'stroke-width="1.2" '
                f'pointer-events="none"/>'
            )

        grid.append("</g>")

    # ==========================================
    # BUILD HEATMAP BODY
    # ==========================================

    heatmap_body = animation + definitions

    # Editorial headline.
    heatmap_body += txt(
        35,
        56,
        "Every day, in blue.",
        37,
        accent,
        SERIF,
        'class="rise" font-style="italic"',
    )

    # Expanding ring around black status dot.
    heatmap_body += (
        '<circle class="live-ring" '
        'cx="626" cy="44" r="4" '
        'fill="none" '
        'stroke="#111111" '
        'stroke-width=".8"/>'
    )

    # Black pulsing status indicator.
    heatmap_body += (
        '<circle class="live" '
        'cx="626" cy="44" r="3.5" '
        'fill="#111111"/>'
    )

    heatmap_body += txt(
        640,
        48,
        "GITHUB CONTRIBUTIONS",
        11,
        muted,
        MONO,
        'class="rise" letter-spacing="1"',
    )

    # Weekday labels.
    for weekday, y in [
        ("M", 130),
        ("W", 160),
        ("F", 190),
    ]:

        heatmap_body += txt(
            35,
            y,
            weekday,
            11,
            muted,
            MONO,
            'class="rise"',
        )

    # Month labels and animated cells.
    heatmap_body += "".join(month_labels)
    heatmap_body += "".join(grid)

    # ==========================================
    # PERIODIC SILVER SWEEP
    # ==========================================

    heatmap_body += (
        '<g clip-path="url(#heatmap-grid)">'
        '<rect class="silver" '
        'x="0" y="85" '
        'width="120" height="145" '
        'fill="url(#heatmap-silver)" '
        'pointer-events="none"/>'
        '</g>'
    )

    # ==========================================
    # FOOTER AND CONTRIBUTION LEGEND
    # ==========================================

    heatmap_body += rect(
        35,
        219,
        810,
        1,
        divider,
    )

    heatmap_body += (
        '<g class="rise" '
        'style="animation-delay:1s">'
    )

    heatmap_body += txt(
        35,
        242,
        f"{first:%d %b %Y} – {last:%d %b %Y}"
        f" · {len(days)} days",
        11,
        muted,
        MONO,
    )

    heatmap_body += txt(
        690,
        242,
        "Less",
        11,
        muted,
        SANS,
    )

    for index, color in enumerate(colors):

        heatmap_body += rect(
            722 + index * 16,
            231,
            12,
            12,
            color,
            2,
        )

    heatmap_body += txt(
        808,
        242,
        "More",
        11,
        muted,
        SANS,
    )

    heatmap_body += "</g>"

    # ==========================================
    # EXPORT SELF-CONTAINED SVG
    # ==========================================

    save(
        "heatmap",
        880,
        265,
        f"GitHub contribution heatmap "
        f"for {first} through {last}",
        heatmap_body,
        background=background,
    )

   
   
    # ==========================================
    # ANALYTICS FUSION V3 — ACTIVITY DASHBOARD
    # ==========================================

    total, current, longest = stats(days)

    platinum = "#f3f3f1"
    ink = "#111111"
    accent = "#2f55ff"
    muted = "#6e6e73"
    silver = "#c9c9c4"
    divider = "#dcdcd7"

    # Calculate statistics from contribution data.
    monthly = Counter()

    for row in days:
        monthly[row["date"][:7]] += row["count"]

    largest = max(monthly.values(), default=0)
    peak_month = max(monthly, key=monthly.get, default=None)

    active_days = sum(
        row["count"] > 0 for row in days
    )

    busiest_day = max(
        (row["count"] for row in days),
        default=0,
    )

    animation = """
    <style>

        /* =================================
           PRECISION ROLLING COUNTER
           ================================= */

        @keyframes odometer {
            from {
                transform: translateY(0);
            }

            to {
                transform: translateY(-360px);
            }
        }


        /* =================================
           CINEMATIC TEXT REVEAL
           ================================= */

        @keyframes rise {
            from {
                opacity: 0;
                transform: translateY(16px);
            }

            to {
                opacity: 1;
                transform: translateY(0);
            }
        }

        @keyframes fade {
            from { opacity: 0; }
            to { opacity: 1; }
        }


        /* =================================
           LIQUID BAR GROWTH
           ================================= */

        @keyframes liquid {
            0% {
                transform: scaleY(0);
            }

            60% {
                transform: scaleY(1.06);
            }

            80% {
                transform: scaleY(.98);
            }

            100% {
                transform: scaleY(1);
            }
        }


        /* =================================
           ENERGY FLOW
           ================================= */

        @keyframes energy-flow {
            0% {
                opacity: 0;
                transform: translateY(0);
            }

            5% {
                opacity: .85;
            }

            20% {
                opacity: .7;
                transform: translateY(-175px);
            }

            24%, 100% {
                opacity: 0;
                transform: translateY(-175px);
            }
        }


        /* =================================
           PEAK RESONANCE
           ================================= */

        @keyframes peak-resonance {
            0% {
                opacity: 0;
                transform: scale(1);
            }

            6% {
                opacity: .55;
            }

            25%, 100% {
                opacity: 0;
                transform: scale(1.12);
            }
        }

        @keyframes peak-value {
            0%, 100%, 26% {
                transform: scale(1);
            }

            12% {
                transform: scale(1.12);
            }
        }


        /* =================================
           DIVIDER EXPANSION
           ================================= */

        @keyframes expand-line {
            from {
                transform: scaleX(0);
            }

            to {
                transform: scaleX(1);
            }
        }


        /* =================================
           SILVER SWEEP
           ================================= */

        @keyframes silver-sweep {
            0% {
                transform:
                    translateX(-250px)
                    skewX(-16deg);
            }

            20%, 100% {
                transform:
                    translateX(1100px)
                    skewX(-16deg);
            }
        }


        /* =================================
           ANIMATION CLASSES
           ================================= */

        .roller {
            animation:
                odometer 1.4s
                cubic-bezier(.12,.75,.12,1)
                both;
        }

        .rise {
            animation:
                rise .85s
                cubic-bezier(.2,.7,.2,1)
                both;
        }

        .fade {
            animation:
                fade .8s ease both;
        }

        .bar {
            transform-box: fill-box;
            transform-origin: center bottom;

            animation:
                liquid 1.05s
                cubic-bezier(.2,.7,.2,1)
                both;
        }

        .energy {
            opacity: 0;

            animation:
                energy-flow 12s
                ease-in-out infinite;
        }

        .peak-ring {
            opacity: 0;

            transform-box: fill-box;
            transform-origin: center;

            animation:
                peak-resonance 12s
                ease-out 5.5s infinite;
        }

        .peak-value {
            transform-box: fill-box;
            transform-origin: center;

            animation:
                peak-value 12s
                ease-in-out 5.5s infinite;
        }

        .line {
            transform-box: fill-box;
            transform-origin: left center;

            animation:
                expand-line .9s
                ease both;
        }

        .sheen {
            animation:
                silver-sweep 12s
                ease-in-out 8s
                infinite both;
        }


        /* =================================
           ACCESSIBILITY
           ================================= */

        @media (prefers-reduced-motion: reduce) {

            .rise,
            .fade,
            .bar,
            .line,
            .peak-value {
                animation: none !important;
                opacity: 1 !important;
                transform: none !important;
            }

            .roller {
                animation: none !important;
                transform: translateY(-360px)
                    !important;
            }

            .energy,
            .peak-ring,
            .sheen {
                display: none !important;
            }
        }

    </style>
    """

    # ==========================================
    # DYNAMIC COUNTER GEOMETRY
    # ==========================================

    total_text = f"{total:,}"

    # Adapt digit size to larger contribution totals.
    digit_size = min(
        49,
        245 / max(len(total_text), 1),
    )

    digit_width = digit_size * .62

    counter_width = (
        len(total_text) * digit_width
    )

    counter_x = 38

    title_x = (
        counter_x + counter_width + 15
    )

    title_size = min(
        49,
        49 * max(1, 610 - title_x) / 290,
    )

    # ==========================================
    # SVG DEFINITIONS
    # ==========================================

    definitions = f"""
    <defs>

        <clipPath id="activity-card">
            <rect
                width="880"
                height="349"
                rx="14"
            />
        </clipPath>

        <clipPath id="counter-window">
            <rect
                x="{counter_x - 3}"
                y="69"
                width="{counter_width + 6}"
                height="53"
            />
        </clipPath>

        <linearGradient
            id="bar-energy"
            x1="0%"
            y1="100%"
            x2="0%"
            y2="0%">

            <stop
                offset="0%"
                stop-color="#6380ff"
                stop-opacity="0"
            />

            <stop
                offset="60%"
                stop-color="#6380ff"
                stop-opacity=".85"
            />

            <stop
                offset="100%"
                stop-color="#ffffff"
                stop-opacity=".7"
            />

        </linearGradient>

        <linearGradient
            id="activity-sheen"
            x1="0%"
            y1="0%"
            x2="100%"
            y2="0%">

            <stop
                offset="0%"
                stop-color="#b8c5e8"
                stop-opacity="0"
            />

            <stop
                offset="50%"
                stop-color="#b8c5e8"
                stop-opacity=".22"
            />

            <stop
                offset="100%"
                stop-color="#b8c5e8"
                stop-opacity="0"
            />

        </linearGradient>

    </defs>
    """

    # ==========================================
    # GENERATE MONTHLY CONTRIBUTION BARS
    # ==========================================

    bars = []
    energy_effects = []
    peak_effects = []
    bar_clips = []

    chart_x = 40
    chart_width = 570
    baseline = 292
    chart_height = 140

    slot = chart_width / max(len(monthly), 1)

    bar_width = max(
        5,
        slot - 10,
    )

    month_items = list(monthly.items())

    for index, (month, count) in enumerate(month_items):

        x = chart_x + index * slot

        height = (
            chart_height * count / max(largest, 1)
        )

        y = baseline - height

        is_peak = (
            month == peak_month and count > 0
        )

        is_latest = (
            index == len(month_items) - 1
        )

        color = (
            accent if is_peak
            else silver if is_latest
            else ink
        )

        delay = .35 + index * .075

        # Clip energy movement to each bar.
        bar_clips.append(
            f'<clipPath id="activity-bar-{index}">'
            f'<rect x="{x:.2f}" '
            f'y="{y:.2f}" '
            f'width="{bar_width:.2f}" '
            f'height="{height:.2f}" rx="4"/>'
            f'</clipPath>'
        )

        # Animated monthly bar.
        bars.append(
            f'<rect class="bar" '
            f'x="{x:.2f}" '
            f'y="{y:.2f}" '
            f'width="{bar_width:.2f}" '
            f'height="{height:.2f}" '
            f'rx="4" fill="{color}" '
            f'style="animation-delay:{delay:.3f}s">'
            f'<title>{month}: '
            f'{count} contributions</title>'
            f'</rect>'
        )

        month_name = date.fromisoformat(
            month + "-01"
        ).strftime("%b")

        # Animated month labels.
        bars.append(
            txt(
                x + bar_width / 2,
                314,
                month_name,
                11,
                muted,
                MONO,
                'text-anchor="middle" '
                'class="rise" '
                f'style="animation-delay:'
                f'{delay + .15:.3f}s"',
            )
        )

        # Blue energy only on meaningful bars.
        if count > 0 and height >= 24:

            energy_delay = (
                3.2 + index * .15
            )

            energy_effects.append(
                f'<g clip-path="url('
                f'#activity-bar-{index})">'
                f'<rect class="energy" '
                f'x="{x:.2f}" '
                f'y="{baseline}" '
                f'width="{bar_width:.2f}" '
                f'height="30" '
                f'fill="url(#bar-energy)" '
                f'style="animation-delay:'
                f'{energy_delay:.3f}s" '
                f'pointer-events="none"/>'
                f'</g>'
            )

        # Peak month highlight.
        if is_peak:

            peak_effects.append(
                f'<rect class="peak-ring" '
                f'x="{x - 2:.2f}" '
                f'y="{y - 2:.2f}" '
                f'width="{bar_width + 4:.2f}" '
                f'height="{height + 4:.2f}" '
                f'rx="6" fill="none" '
                f'stroke="{accent}" '
                f'stroke-width="1.3" '
                f'pointer-events="none"/>'
            )

            peak_effects.append(
                '<g class="rise" '
                'style="animation-delay:1.6s">'
                + txt(
                    x + bar_width / 2,
                    y - 10,
                    f"{count:,}",
                    11,
                    accent,
                    MONO,
                    'text-anchor="middle" '
                    'class="peak-value"',
                )
                + "</g>"
            )

    definitions += (
        "<defs>"
        + "".join(bar_clips)
        + "</defs>"
    )

    # ==========================================
    # BUILD DASHBOARD
    # ==========================================

    body = animation + definitions

    body += '<g clip-path="url(#activity-card)">'

    # Platinum background.
    body += rect(
        0, 0, 880, 349,
        platinum,
        14,
    )

    # Dashboard heading.
    body += txt(
        40,
        58,
        f"THE LAST {len(days)} DAYS ON GITHUB",
        12,
        muted,
        MONO,
        'class="rise" letter-spacing="1"',
    )

    # ==========================================
    # PRECISION ROLLING COUNTER
    # ==========================================

    body += (
        '<g clip-path="url(#counter-window)">'
    )

    for index, character in enumerate(total_text):

        x = (
            counter_x + index * digit_width
        )

        # Keep thousands separators static.
        if not character.isdigit():

            body += txt(
                x,
                114,
                character,
                digit_size,
                ink,
                SERIF,
                'class="fade" '
                'style="animation-delay:.6s"',
            )

            continue

        digit = int(character)

        # Five intermediate digits followed
        # by the actual contribution digit.
        sequence = [
            0,
            (digit + 2) % 10,
            (digit + 4) % 10,
            (digit + 6) % 10,
            (digit + 8) % 10,
            digit,
        ]

        duration = (
            1.4 + min(index, 5) * .18
        )

        delay = index * .07

        # Fixed parent clipping, animated inner digits.
        body += (
            f'<g transform="translate({x:.2f},0)">'
            f'<g class="roller" '
            f'style="animation-duration:'
            f'{duration:.3f}s;'
            f'animation-delay:{delay:.3f}s">'
        )

        for position, number in enumerate(sequence):

            body += txt(
                0,
                114 + position * 72,
                number,
                digit_size,
                ink,
                SERIF,
            )

        body += "</g></g>"

    body += "</g>"

    # Contributions title.
    body += txt(
        title_x,
        114,
        "contributions",
        title_size,
        ink,
        SERIF,
        'font-style="italic" '
        'class="rise" '
        'style="animation-delay:.3s"',
    )

    # ==========================================
    # MONTHLY CONTRIBUTION CHART
    # ==========================================

    body += "".join(bars)

    body += "".join(energy_effects)

    body += "".join(peak_effects)

    # ==========================================
    # RIGHT-SIDE STATISTICS
    # ==========================================

    metrics = [
        (
            f"{current} days",
            f"current streak · longest {longest}",
            104,
        ),
        (
            f"{active_days} / {len(days)}",
            "active contribution days",
            196,
        ),
        (
            f"{busiest_day:,}",
            "on the busiest day",
            288,
        ),
    ]

    for index, (value, description, y) in enumerate(metrics):

        delay = .55 + index * .22

        body += (
            '<g class="rise" '
            f'style="animation-delay:{delay:.3f}s">'
        )

        body += txt(
            650,
            y,
            value,
            36,
            ink,
            SERIF,
        )

        body += txt(
            650,
            y + 24,
            description,
            12,
            muted,
            SANS,
        )

        body += "</g>"

    # Animated horizontal dividers.
    for index, y in enumerate([148, 240]):

        delay = .8 + index * .3

        body += (
            f'<rect class="line" '
            f'x="650" y="{y}" '
            f'width="190" height="1" '
            f'fill="{divider}" '
            f'style="animation-delay:{delay:.3f}s"/>'
        )

    # Footer.
    body += txt(
        40,
        332,
        "Rolling window · edge months may be partial",
        10,
        muted,
        SANS,
        'class="fade" '
        'style="animation-delay:1.3s"',
    )

    # ==========================================
    # PERIODIC SILVER SWEEP
    # ==========================================

    body += (
        '<rect class="sheen" '
        'x="0" y="-40" '
        'width="110" height="440" '
        'fill="url(#activity-sheen)" '
        'pointer-events="none"/>'
    )

    body += "</g>"

    # ==========================================
    # EXPORT SELF-CONTAINED SVG
    # ==========================================

    save(
        "activity",
        880,
        352,
        f"{total:,} contributions, "
        f"current streak {current} days, "
        f"longest streak {longest} days",
        body,
        background="none",
    )




def pillars():
    """Render animated engineering pillar SVG cards."""

    animation = """
    <style>
        @keyframes tilein {
            0% {
                opacity: 0;
                transform: translateY(90px)
                    scale(.6) rotate(-9deg);
            }
            55% {
                opacity: 1;
                transform: translateY(-10px)
                    scale(1.05) rotate(2deg);
            }
            75% {
                transform: translateY(3px)
                    scale(.98) rotate(-.8deg);
            }
            90% {
                transform: translateY(-1px)
                    scale(1.01) rotate(.2deg);
            }
            100% {
                opacity: 1;
                transform: none;
            }
        }

        @keyframes slidein {
            from {
                opacity: 0;
                transform: translateX(-26px);
            }
            to {
                opacity: 1;
                transform: none;
            }
        }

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

        @keyframes roll {
            from {
                opacity: 0;
                transform: translateY(60px);
            }
            to {
                opacity: 1;
                transform: none;
            }
        }

        @keyframes arrowin {
            0% {
                opacity: 0;
                transform: translateX(-30px);
            }
            60% {
                opacity: 1;
                transform: translateX(6px);
            }
            100% {
                opacity: 1;
                transform: none;
            }
        }

        @keyframes nudge {
            0%, 100% {
                transform: none;
            }
            50% {
                transform: translateX(4px);
            }
        }

        @keyframes sheen {
            0% {
                transform: translateX(-260px)
                    skewX(-20deg);
            }
            22%, 100% {
                transform: translateX(420px)
                    skewX(-20deg);
            }
        }

        @keyframes ring {
            from {
                opacity: .7;
                transform: scale(.2);
            }
            to {
                opacity: 0;
                transform: scale(2.4);
            }
        }

        .tile {
            transform-box: fill-box;
            transform-origin: 50% 60%;
            animation: tilein 1.1s
                cubic-bezier(.2,.8,.2,1) both;
        }

        .slide {
            transform-box: fill-box;
            animation: slidein .6s
                cubic-bezier(.2,.7,.2,1) both;
        }

        .rise {
            transform-box: fill-box;
            animation: rise .8s
                cubic-bezier(.2,.7,.2,1) both;
        }

        .roll {
            transform-box: fill-box;
            animation: roll .8s
                cubic-bezier(.15,.8,.2,1) both;
        }

        .arrow-in {
            transform-box: fill-box;
            animation: arrowin .7s
                cubic-bezier(.2,.7,.2,1) both;
        }

        .arrow {
            animation: nudge 1.8s
                ease-in-out infinite;
        }

        .shine {
            animation: sheen 5s
                ease-in-out infinite;
        }

        .ring {
            opacity: 0;
            transform-box: fill-box;
            transform-origin: center;
            animation: ring 1s ease-out both;
        }

        @media (prefers-reduced-motion: reduce) {
            .tile, .slide, .rise, .roll,
            .arrow-in, .arrow {
                animation: none !important;
                opacity: 1 !important;
                transform: none !important;
            }

            .shine, .ring {
                display: none;
            }
        }
    </style>
    """

    entries = [
        (
            "Build",
            "#2f55ff",
            "#ffffff",
            "Backend.",
            [
                "Python, APIs and databases.",
                "Design for reliability.",
            ],
        ),
        (
            "Solve",
            "#ef3b2d",
            "#ffffff",
            "Algorithms.",
            [
                "Data structures and problem",
                "solving on LeetCode.",
            ],
        ),
        (
            "Learn",
            "#ffc81a",
            "#111111",
            "Systems.",
            [
                "Distributed systems and",
                "machine learning.",
            ],
        ),
    ]

    for index, entry in enumerate(entries):

        name, theme, foreground, heading, copy = entry

        # Stagger every card by 250 milliseconds.
        delay = 3.10 + index * 0.25

        body = animation

        # Rounded clipping and the diagonal shine gradient.
        body += """
        <defs>
            <clipPath id="card">
                <rect x="4" y="0"
                      width="284" height="210" rx="14"/>
            </clipPath>

            <clipPath id="heading-slot">
                <rect x="4" y="62"
                      width="284" height="62"/>
            </clipPath>

            <linearGradient id="sheen"
                            x1="0" x2="1">
                <stop offset="0"
                      stop-color="#ffffff"
                      stop-opacity="0"/>

                <stop offset=".5"
                      stop-color="#ffffff"
                      stop-opacity=".35"/>

                <stop offset="1"
                      stop-color="#ffffff"
                      stop-opacity="0"/>
            </linearGradient>
        </defs>
        """

        # Animated card entrance.
        body += (
            f'<g class="tile" '
            f'style="animation-delay:{delay:.2f}s">'
        )

        body += '<g clip-path="url(#card)">'

        body += rect(4, 0, 284, 210, theme)

        # Expanding circular ripple.
        body += (
            f'<circle class="ring" '
            f'style="animation-delay:{delay + .50:.2f}s" '
            f'cx="248" cy="170" r="60" '
            f'fill="none" stroke="{foreground}" '
            f'stroke-opacity=".5" stroke-width="2"/>'
        )

        # Repeating diagonal shining effect.
        body += (
            f'<rect class="shine" '
            f'style="animation-delay:{delay + 1.40:.2f}s" '
            f'x="0" y="-20" width="90" height="250" '
            f'fill="url(#sheen)" '
            f'transform="translate(-260 0)"/>'
        )

        body += "</g>"

        # Sliding section label.
        body += txt(
            26, 38,
            name.upper(),
            12,
            foreground,
            MONO,
            f'class="slide" letter-spacing="1.2" '
            f'style="animation-delay:{delay + .35:.2f}s"',
        )

        # Animated decorative arrow.
        body += (
            f'<g class="arrow-in" '
            f'style="animation-delay:{delay + .50:.2f}s">'
        )

        body += txt(
            252, 38,
            "→",
            14,
            foreground,
            MONO,
            f'class="arrow" '
            f'style="animation-delay:{delay + 1.30:.2f}s"',
        )

        body += "</g>"

        # Rolling headline entrance.
        body += '<g clip-path="url(#heading-slot)">'

        body += txt(
            24, 112,
            heading,
            37,
            foreground,
            SERIF,
            f'class="roll" font-style="italic" '
            f'style="animation-delay:{delay + .45:.2f}s"',
        )

        body += "</g>"

        # Staggered description text.
        for line_index, content in enumerate(copy):

            text_delay = (
                delay + .75 + line_index * .10
            )

            body += txt(
                26,
                150 + line_index * 20,
                content,
                14,
                foreground,
                SANS,
                f'class="rise" '
                f'style="animation-delay:{text_delay:.2f}s"',
            )

        body += "</g>"

        # Transparent canvas permits the entire card
        # to animate, including its background.
        save(
            name.lower(),
            292,
            222,
            f"{name}. {heading} {' '.join(copy)}",
            body,
            background="none",
        )




def projects():
    """Render dark editorial project cards with coordinated animations."""

    background = "#16181d"
    foreground = "#f4f4f5"
    muted = "#a1a1aa"

    animation = """
    <style>
        @keyframes enter {
            0% {
                opacity: 0;
                transform: translateY(60px)
                    scale(.85) rotate(-5deg);
            }
            65% {
                opacity: 1;
                transform: translateY(-5px)
                    scale(1.02);
            }
            100% {
                opacity: 1;
                transform: none;
            }
        }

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

        @keyframes slide {
            from {
                opacity: 0;
                transform: translateX(-20px);
            }
            to {
                opacity: 1;
                transform: none;
            }
        }

        @keyframes roll {
            from {
                opacity: 0;
                transform: translateY(50px);
            }
            to {
                opacity: 1;
                transform: none;
            }
        }

        @keyframes grow {
            from { transform: scaleX(0); }
            to { transform: scaleX(1); }
        }

        @keyframes sheen {
            0% {
                transform: translateX(-200px)
                    skewX(-20deg);
            }
            25%, 100% {
                transform: translateX(450px)
                    skewX(-20deg);
            }
        }

        @keyframes pulse {
            0%, 100% { opacity: 1; }
            50% { opacity: .35; }
        }

        .tile {
            transform-box: fill-box;
            transform-origin: center;
            animation: enter 1.05s
                cubic-bezier(.2,.8,.2,1) both;
        }

        .rise {
            animation: rise .8s ease both;
        }

        .slide {
            animation: slide .6s ease both;
        }

        .roll {
            animation: roll .8s
                cubic-bezier(.15,.8,.2,1) both;
        }

        .grow {
            transform-box: fill-box;
            transform-origin: left;
            animation: grow .8s ease both;
        }

        .shine {
            animation: sheen 5s
                ease-in-out infinite both;
        }

        .pulse {
            animation: pulse 2s
                ease-in-out infinite;
        }

        @media (prefers-reduced-motion: reduce) {
            .tile, .rise, .slide,
            .roll, .grow, .pulse {
                animation: none !important;
                opacity: 1 !important;
                transform: none !important;
            }

            .shine {
                display: none;
            }
        }
    </style>
    """

    entries = [
        (
            "#2f55ff",
            [
                "API Reliability &",
                "Observability Platform",
            ],
            [
                "Track API health, latency and errors.",
                "Correlate metrics and logs to",
                "investigate failures.",
            ],
            [
                "FastAPI · PostgreSQL · Redis",
                "Prometheus · Grafana · Docker",
            ],
        ),
        (
            "#ef3b2d",
            [
                "Event-Driven Data",
                "Intelligence Platform",
            ],
            [
                "Ingest and process Kafka events.",
                "Build real-time aggregates and",
                "make them available through an API.",
            ],
            [
                "Python · Kafka · FastAPI",
                "PostgreSQL · SQL · Docker",
            ],
        ),
        (
            "#ffc81a",
            [
                "Distributed Job Execution",
                "& Workflow Engine",
            ],
            [
                "Schedule background jobs across",
                "workers with retries and failure",
                "recovery.",
            ],
            [
                "Python · Celery · Redis",
                "FastAPI · PostgreSQL · Docker",
            ],
        ),
    ]

    # Preserve the existing projects section heading.
    save(
        "projects-heading",
        880,
        80,
        "What I’m coding",
        txt(
            35, 56,
            "What I’m coding",
            37,
            font=SERIF,
            extra='font-style="italic"',
        ),
    )

    for index, entry in enumerate(entries, 1):

        accent, title, description, stack = entry

        # Coordinate the animations from left to right.
        delay = (index - 1) * .25

        body = animation

        # Rounded clipping and soft shine gradient.
        body += """
        <defs>
            <clipPath id="card">
                <rect x="2" y="2"
                      width="288" height="292"
                      rx="14"/>
            </clipPath>

            <clipPath id="title-slot">
                <rect x="16" y="67"
                      width="260" height="76"/>
            </clipPath>

            <linearGradient id="sheen"
                            x1="0%" x2="100%">
                <stop offset="0"
                      stop-color="#ffffff"
                      stop-opacity="0"/>

                <stop offset=".5"
                      stop-color="#ffffff"
                      stop-opacity=".65"/>

                <stop offset="1"
                      stop-color="#ffffff"
                      stop-opacity="0"/>
            </linearGradient>
        </defs>
        """

        # Elastic card entrance.
        body += (
            f'<g class="tile" '
            f'style="animation-delay:{delay:.2f}s">'
        )

        body += '<g clip-path="url(#card)">'

        # Dark charcoal background.
        body += rect(
            2, 2, 288, 292,
            background, 14,
        )

        # Animated colored accent line.
        body += (
            f'<rect class="grow" '
            f'style="animation-delay:{delay + .25:.2f}s" '
            f'x="20" y="21" '
            f'width="252" height="4" '
            f'rx="2" fill="{accent}"/>'
        )

        # Pulsing project status indicator.
        body += (
            f'<circle class="pulse" '
            f'cx="24" cy="49" r="3" '
            f'fill="{accent}"/>'
        )

        # Sliding project label.
        body += txt(
            35, 53,
            f"PROJECT {index:02d} / PLANNED",
            10,
            muted,
            MONO,
            f'class="slide" letter-spacing="1" '
            f'style="animation-delay:{delay + .35:.2f}s"',
        )

        # Rolling project title.
        body += '<g clip-path="url(#title-slot)">'

        for line_index, content in enumerate(title):

            title_delay = (
                delay + .45 + line_index * .10
            )

            italic = (
                'font-style="italic"'
                if line_index == 1
                else ""
            )

            body += txt(
                20,
                91 + line_index * 29,
                content,
                22,
                foreground,
                SERIF,
                f'class="roll" {italic} '
                f'style="animation-delay:{title_delay:.2f}s"',
            )

        body += "</g>"

        # Progressive description reveal.
        for line_index, content in enumerate(description):

            text_delay = (
                delay + .70 + line_index * .08
            )

            body += txt(
                20,
                164 + line_index * 19,
                content,
                13.5,
                foreground,
                SANS,
                f'class="rise" '
                f'style="animation-delay:{text_delay:.2f}s"',
            )

        # Animated separator line.
        body += (
            f'<rect class="grow" '
            f'style="animation-delay:{delay + 1:.2f}s" '
            f'x="20" y="223" '
            f'width="252" height="1" '
            f'fill="{muted}" opacity=".35"/>'
        )

        # Staggered technology stack appearance.
        for line_index, content in enumerate(stack):

            stack_delay = (
                delay + 1 + line_index * .10
            )

            body += txt(
                20,
                249 + line_index * 20,
                content,
                11.5,
                muted,
                MONO,
                f'class="rise" '
                f'style="animation-delay:{stack_delay:.2f}s"',
            )

        # Repeating diagonal glass-like shine.
        body += (
            f'<rect class="shine" '
            f'style="animation-delay:{delay + 1.40:.2f}s" '
            f'x="0" y="-30" '
            f'width="85" height="360" '
            f'fill="url(#sheen)" '
            f'transform="translate(-200 0)" '
            f'opacity=".28"/>'
        )

        body += "</g>"
        body += "</g>"

        # Export a self-contained animated SVG.
        save(
            f"project-{index:02d}",
            292,
            300,
            f"{' '.join(title)}. Planned. "
            f"{' '.join(description)}",
            body,
            background="none",
        )



if __name__ == "__main__":
    (ROOT / "cards").mkdir(exist_ok=True)
    hero()
    activity()
    pillars()
    projects()
