from generate_cards import (
    rect,
    text,
    save_svg,
    card_base,
    CARD,
    BORDER,
    BLUE,
    CYAN,
    OCEAN,
    WHITE,
    MUTED,
    PIXEL_COLORS
)

from github_api import get_profile_data

# ============================================================
# FRIEBROWNIE // BLUE OCEAN
# Dynamic Profile Cards
# ============================================================


# ------------------------------------------------------------
# RECENT PUBLIC PUSH ACTIVITY
# ------------------------------------------------------------

def generate_recent_commits(activity):

    activity = sorted(
        activity,
        key=lambda item: item["date"],
        reverse=True
    )[:6]

    height = max(170, 115 + len(activity) * 65)

    elements = card_base(
        height,
        "03 // ACTIVITY LOG",
        "Recent pushes"
    )

    elements.append(
        text(
            975, 55,
            "$ git log",
            14, MUTED,
            anchor="end"
        )
    )

    if not activity:

        elements.append(
            text(
                45, 125,
                "No recent public push activity.",
                16, MUTED
            )
        )

    for i, item in enumerate(activity):

        y = 105 + i * 65

        if i < len(activity) - 1:

            elements.append(
                rect(44, y + 15, 2, 65, OCEAN)
            )

        elements.append(
            rect(38, y + 7, 14, 14, BLUE, 2)
        )

        elements.append(
            rect(42, y + 11, 6, 6, CARD, 1)
        )

        repository = item["repository"].split("/")[-1]

        # Display friendly names instead of personal surnames.
        aliases = {
            "dbp-si-2026-encarnacion-alvarado":
                "platform-development",

            "dbp-si-2026-practica-clase14":
                "product-crud",

            "proyecto-cine-retro-main-corregido":
                "cine-retro",

            "Simulacion_Numeros_Pseudoaleatorios":
                "random-number-simulation"
        }

        repository = aliases.get(repository, repository)

        elements.append(
            text(
                75, y + 18,
                item["sha"] or "-------",
                15, CYAN, "bold"
            )
        )

        elements.append(
            text(
                175, y + 18,
                repository[:48],
                15, WHITE, "bold"
            )
        )

        elements.append(
            text(
                975, y + 18,
                item["date"][:10],
                13, MUTED,
                anchor="end"
            )
        )

        elements.append(
            text(
                175, y + 40,
                f"branch: {item['branch'][:35]}",
                13, MUTED
            )
        )

    save_svg(
        "recent-commits.svg",
        1000,
        height,
        elements
    )


# ------------------------------------------------------------
# GITHUB STATISTICS
# ------------------------------------------------------------

def generate_stats(stats):

    elements = card_base(
        340,
        "05 // PLAYER STATS",
        "GitHub stats"
    )

    metrics = [
        ("Repos", stats["repositories"]),
        ("Stars", stats["stars"]),
        ("PRs", stats["pull_requests"]),
        ("Issues", stats["issues"]),
        ("Forks", stats["forks"]),
        ("Followers", stats["followers"])
    ]

    max_value = max(
        1,
        max(value for _, value in metrics)
    )

    for i, (label, value) in enumerate(metrics):

        x = 25 + i * 160

        elements.append(
            rect(x, 90, 150, 210, CARD, 8)
        )

        elements.append(
            text(
                x + 75, 120,
                str(value),
                24, WHITE,
                "bold", "middle"
            )
        )

        active_blocks = round(
            value / max_value * 10
        )

        if value > 0:
            active_blocks = max(1, active_blocks)

        for row in range(10):

            for col in range(5):

                active = row < active_blocks

                color = (
                    PIXEL_COLORS[min(row, 9)]
                    if active
                    else BORDER
                )

                elements.append(
                    rect(
                        x + 45 + col * 12,
                        252 - row * 12,
                        10,
                        10,
                        color,
                        1
                    )
                )

        elements.append(
            text(
                x + 75, 285,
                label,
                13, MUTED,
                anchor="middle"
            )
        )

    elements.append(
        text(
            25, 323,
            "// public data retrieved from GitHub API.",
            13, MUTED
        )
    )

    save_svg(
        "stats.svg",
        1000,
        340,
        elements
    )


# ------------------------------------------------------------
# PROGRAMMING LANGUAGES
# ------------------------------------------------------------

def generate_languages(languages):

    elements = card_base(
        340,
        "06 // LANGUAGE DISTRIBUTION",
        "Most used languages"
    )

    if not languages:

        elements.append(
            text(
                45, 125,
                "No language data available.",
                16, MUTED
            )
        )

        save_svg(
            "languages.svg",
            1000,
            340,
            elements
        )

        return

    selected = languages[:5]

    if len(languages) > 5:

        selected.append({
            "name": "Other",
            "percentage": sum(
                item["percentage"]
                for item in languages[5:]
            )
        })

    colors = [
        "#00B4FF",
        "#38BDF8",
        "#2563EB",
        "#155D91",
        "#7DD3FC",
        "#BAE6FD"
    ]

    total = sum(
        item["percentage"] for item in selected
    )

    blocks = []

    cumulative = 0

    for i, language in enumerate(selected):

        cumulative += language["percentage"]

        target = round(cumulative / total * 100)

        blocks.extend(
            [colors[i]] * max(0, target - len(blocks))
        )

    while len(blocks) < 100:
        blocks.append(BORDER)

    # Pixel matrix: 100 blocks.
    for i, color in enumerate(blocks[:100]):

        row = i // 10
        col = i % 10

        elements.append(
            rect(
                50 + col * 22,
                90 + row * 22,
                19,
                19,
                color,
                2
            )
        )

    # Language legend.
    for i, language in enumerate(selected):

        y = 125 + i * 31

        elements.append(
            rect(
                325, y - 12,
                13, 13,
                colors[i],
                2
            )
        )

        elements.append(
            text(
                355, y,
                language["name"],
                17, WHITE
            )
        )

        elements.append(
            text(
                950, y,
                f'{language["percentage"]:.1f}%',
                16, CYAN,
                "bold", "end"
            )
        )

    elements.append(
        text(
            325, 315,
            "// distribution by source code bytes.",
            13, MUTED
        )
    )

    save_svg(
        "languages.svg",
        1000,
        340,
        elements
    )


# ------------------------------------------------------------
# FEATURED PROJECTS
# ------------------------------------------------------------

def generate_projects():

    projects = [
        {
            "name": "Cine Teatro Retro",
            "category": "WEB SECURITY",
            "description": [
                "Web application with security",
                "improvements based on OWASP."
            ],
            "stack": "JavaScript / OWASP"
        },
        {
            "name": "Random Number Simulation",
            "category": "ALGORITHMS",
            "description": [
                "Pseudorandom number generation",
                "and CSV data export."
            ],
            "stack": "Java / C++ / Python"
        },
        {
            "name": "Product CRUD",
            "category": "BACKEND",
            "description": [
                "REST API, automated testing",
                "and containerized deployment."
            ],
            "stack": "Node.js / Docker / Jest"
        },
        {
            "name": "Platform Development",
            "category": "DEVELOPMENT",
            "description": [
                "Academic development projects",
                "and collaborative programming."
            ],
            "stack": "JavaScript / Git"
        },
        {
            "name": "Eternal Lilies",
            "category": "PERSONAL",
            "description": [
                "A little creative web project",
                "made with love."
            ],
            "stack": "HTML / CSS"
        },
        {
            "name": "Blue Ocean",
            "category": "PROFILE",
            "description": [
                "Custom pixel-art GitHub profile",
                "with dynamic SVG cards."
            ],
            "stack": "Python / SVG"
        }
    ]

    elements = card_base(
        565,
        "08 // PROJECT ARCHIVE",
        "Featured projects"
    )

    for i, project in enumerate(projects):

        x = 25 + (i % 2) * 480
        y = 90 + (i // 2) * 150

        elements.append(
            rect(
                x, y,
                470, 140,
                CARD, 8
            )
        )

        elements.append(
            rect(
                x + 15, y + 17,
                8, 8,
                BLUE, 2
            )
        )

        elements.append(
            text(
                x + 35, y + 26,
                project["name"],
                18, WHITE, "bold"
            )
        )

        elements.append(
            text(
                x + 20, y + 48,
                project["category"],
                11, CYAN, "bold"
            )
        )

        for j, line in enumerate(
            project["description"]
        ):

            elements.append(
                text(
                    x + 20,
                    y + 73 + j * 19,
                    line,
                    14, MUTED
                )
            )

        elements.append(
            rect(
                x + 20, y + 105,
                430, 1, BORDER
            )
        )

        elements.append(
            text(
                x + 20, y + 125,
                project["stack"],
                12, CYAN
            )
        )

    save_svg(
        "projects.svg",
        1000,
        565,
        elements
    )


# ------------------------------------------------------------
# GENERATE ALL DYNAMIC CARDS
# ------------------------------------------------------------

def generate_dynamic_cards():

    print("[INFO] Connecting to GitHub API...")

    data = get_profile_data()

    generate_recent_commits(data["activity"])
    generate_stats(data["stats"])
    generate_languages(data["languages"])
    generate_projects()

    print("[OK] Dynamic cards generated successfully.")


if __name__ == "__main__":

    generate_dynamic_cards()