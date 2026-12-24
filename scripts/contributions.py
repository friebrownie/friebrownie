import os
import json
from pathlib import Path

from datetime import date, timedelta, datetime, timezone
from urllib.request import Request, urlopen

from generate_cards import (
    rect,
    text,
    card_base,
    save_svg,
    BORDER,
    BLUE,
    CYAN,
    WHITE,
    MUTED
)

# ============================================================
# FRIEBROWNIE // BLUE OCEAN
# Contribution Calendar Generator
# ============================================================

USERNAME = "friebrownie"

GRAPHQL_URL = "https://api.github.com/graphql"

CONTRIBUTION_COLORS = [
    "#101E30",
    "#103B60",
    "#155D91",
    "#1688BD",
    "#38BDF8"
]


# ------------------------------------------------------------
# GET CONTRIBUTION CALENDAR
# ------------------------------------------------------------

def get_contributions():

    token = os.getenv("GITHUB_TOKEN")

    if not token:
        return None

    today = datetime.now(timezone.utc).date()
    start = today - timedelta(days=364)

    query = """
    query($username: String!, $from: DateTime!, $to: DateTime!) {
        user(login: $username) {
            contributionsCollection(from: $from, to: $to) {
                contributionCalendar {
                    totalContributions
                    weeks {
                        contributionDays {
                            date
                            contributionCount
                        }
                    }
                }
            }
        }
    }
    """

    payload = {
        "query": query,
        "variables": {
            "username": USERNAME,
            "from": f"{start.isoformat()}T00:00:00Z",
            "to": datetime.now(timezone.utc).isoformat()
        }
    }

    request = Request(
        GRAPHQL_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "Friebrownie-Profile"
        },
        method="POST"
    )

    with urlopen(request, timeout=30) as response:

        result = json.loads(
            response.read().decode("utf-8")
        )

    if result.get("errors"):
        raise RuntimeError(
            "GitHub GraphQL returned an error."
        )

    return result["data"]["user"][
        "contributionsCollection"
    ]["contributionCalendar"]


# ------------------------------------------------------------
# CALCULATE CONTRIBUTION STREAKS
# ------------------------------------------------------------

def calculate_streaks(days):

    counts = {
        date.fromisoformat(day["date"]):
            day["contributionCount"]
        for day in days
    }

    longest = 0
    current = 0

    if not counts:
        return 0, 0, 0

    cursor = min(counts)
    end = max(counts)

    running = 0

    while cursor <= end:

        if counts.get(cursor, 0) > 0:

            running += 1
            longest = max(longest, running)

        else:

            running = 0

        cursor += timedelta(days=1)

    today = datetime.now(timezone.utc).date()

    cursor = today

    if counts.get(cursor, 0) == 0:
        cursor -= timedelta(days=1)

    while counts.get(cursor, 0) > 0:

        current += 1
        cursor -= timedelta(days=1)

    active_days = sum(
        count > 0 for count in counts.values()
    )

    return current, longest, active_days


# ------------------------------------------------------------
# GENERATE CONTRIBUTION CARD
# ------------------------------------------------------------

def generate_contributions():

    elements = card_base(
        320,
        "07 // CONTRIBUTION MAP",
        "Contribution activity"
    )

    calendar = get_contributions()

    if calendar is None:

        existing = Path(__file__).resolve().parent.parent / "assets" / "contributions.svg"
        if existing.exists() and existing.stat().st_size and "Awaiting GitHub authentication" not in existing.read_text(encoding="utf-8"):
            print("[INFO] Preserving last contribution snapshot (no token).")
            return

        elements.append(
            text(
                500, 150,
                "Awaiting GitHub authentication.",
                21, WHITE, "bold", "middle"
            )
        )

        elements.append(
            text(
                500, 185,
                "Calendar data will appear after activation.",
                15, MUTED, anchor="middle"
            )
        )

        save_svg(
            "contributions.svg",
            1000,
            320,
            elements
        )

        print("[INFO] Contribution placeholder generated.")

        return

    weeks = calendar["weeks"]

    days = [
        day
        for week in weeks
        for day in week["contributionDays"]
    ]

    total = calendar["totalContributions"]

    current, longest, active = calculate_streaks(days)

    maximum = max(
        (day["contributionCount"] for day in days),
        default=1
    )

    maximum = max(1, maximum)

    # Calendar grid

    last_month = None
    for col, week in enumerate(weeks):

        for day in week["contributionDays"]:

            day_date = date.fromisoformat(day["date"])

            row = (day_date.weekday() + 1) % 7

            count = day["contributionCount"]

            if count == 0:

                level = 0

            else:

                level = min(
                    4,
                    max(1, round(count / maximum * 4))
                )

            elements.append(
                rect(
                    65 + col * 16,
                    110 + row * 16,
                    13,
                    13,
                    CONTRIBUTION_COLORS[level],
                    2
                )
            )

        for day in week["contributionDays"]:
            d = date.fromisoformat(day["date"])
            month = (d.year, d.month)
            if month != last_month:
                elements.append(text(65 + col * 16, 98, d.strftime("%b"), 11, MUTED))
                last_month = month
                break

    # Day labels

    for row, label in [
        (1, "Mon"),
        (3, "Wed"),
        (5, "Fri")
    ]:

        elements.append(
            text(
                20,
                120 + row * 16,
                label,
                11, MUTED
            )
        )

    # Statistics

    metrics = [
        ("Contributions", total),
        ("Current streak", f"{current}d"),
        ("Longest streak", f"{longest}d"),
        ("Active days", active)
    ]

    for i, (label, value) in enumerate(metrics):

        x = 140 + i * 240

        elements.append(
            text(
                x, 258,
                str(value),
                25, CYAN,
                "bold", "middle"
            )
        )

        elements.append(
            text(
                x, 280,
                label,
                13, MUTED,
                anchor="middle"
            )
        )

    elements.append(
        text(
            25, 305,
            "// contribution activity over the last 365 days.",
            12, MUTED
        )
    )

    save_svg(
        "contributions.svg",
        1000,
        320,
        elements
    )


# ------------------------------------------------------------
# MAIN EXECUTION
# ------------------------------------------------------------

if __name__ == "__main__":

    generate_contributions()