from pathlib import Path
from html import escape
import xml.etree.ElementTree as ET

from generate_cards import (
    rect,
    text,
    card_base,
    save_svg,
    CARD,
    BORDER,
    BLUE,
    CYAN,
    WHITE,
    MUTED
)

# ============================================================
# FRIEBROWNIE // BLUE OCEAN
# Visual Enhancements
# ============================================================

ROOT = Path(__file__).resolve().parent.parent
ICONS = ROOT / "assets" / "icons"

# ------------------------------------------------------------
# SVG TECHNOLOGY ICONS
# ------------------------------------------------------------

def technology_icon(slug, x, y, size=36):

    path = ICONS / f"{slug}.svg"

    if not path.exists():
        return None

    try:
        root = ET.parse(path).getroot()

        paths = []

        for element in root.iter():

            if element.tag.split("}")[-1] == "path":

                data = element.get("d")

                if data:
                    paths.append(
                        f'<path d="{escape(data, quote=True)}" '
                        f'fill="{WHITE}"/>'
                    )

        if not paths:
            return None

        scale = size / 24

        return (
            f'<g transform="translate({x},{y}) '
            f'scale({scale})">'
            + "".join(paths)
            + "</g>"
        )

    except (ET.ParseError, OSError):
        return None


# ------------------------------------------------------------
# CUSTOM ALTERNATIVE ICONS
# ------------------------------------------------------------

def alternative_icon(slug, x, y):

    elements = []

    if slug == "java":

        elements.append(
            f'<g transform="translate({x},{y})">'
            f'<path d="M8 17 H28 V24 Q28 32 18 32 '
            f'Q8 32 8 24 Z" fill="none" '
            f'stroke="{WHITE}" stroke-width="2.5"/>'

            f'<path d="M28 19 Q38 19 34 26 H28" '
            f'fill="none" stroke="{WHITE}" '
            f'stroke-width="2.5"/>'

            f'<path d="M13 13 Q7 7 15 2 '
            f'M21 13 Q15 7 23 2" '
            f'fill="none" stroke="{CYAN}" '
            f'stroke-width="2.5"/>'
            f'</g>'
        )

    elif slug == "vscode":

        elements.append(
            f'<g transform="translate({x},{y})">'
            f'<path d="M3 9 L12 18 L3 27 '
            f'L8 32 L19 24 L31 35 '
            f'L36 31 V5 L31 1 L19 12 L8 4 Z" '
            f'fill="{CYAN}"/>'

            f'<path d="M22 18 L29 11 V25 Z" '
            f'fill="{CARD}"/>'
            f'</g>'
        )

    elif slug == "networking":

        elements.append(
            rect(x + 13, y, 12, 10, WHITE, 2)
        )

        elements.append(
            rect(x + 18, y + 10, 2, 12, CYAN)
        )

        elements.append(
            rect(x + 5, y + 20, 28, 2, CYAN)
        )

        for offset in [0, 14, 28]:

            elements.append(
                rect(
                    x + offset,
                    y + 25,
                    10, 10,
                    WHITE, 2
                )
            )

        for offset in [4, 18, 32]:

            elements.append(
                rect(
                    x + offset,
                    y + 21,
                    2, 5,
                    CYAN
                )
            )

    return "".join(elements)


# ------------------------------------------------------------
# ENHANCED TECH STACK
# ------------------------------------------------------------

def generate_enhanced_tech_stack():

    elements = card_base(
        440,
        "04 // INVENTORY",
        "Tech stack"
    )

    technologies = [
        ("javascript", "JavaScript"),
        ("python", "Python"),
        ("java", "Java"),
        ("cplusplus", "C++"),
        ("html5", "HTML5"),
        ("css", "CSS"),
        ("nodedotjs", "Node.js"),
        ("express", "Express"),
        ("mysql", "MySQL"),
        ("sqlite", "SQLite"),
        ("mariadb", "MariaDB"),
        ("git", "Git"),
        ("github", "GitHub"),
        ("docker", "Docker"),
        ("jest", "Jest"),
        ("vscode", "VS Code"),
        ("jsonwebtokens", "JWT"),
        ("networking", "Networking")
    ]

    for i, (slug, name) in enumerate(technologies):

        column = i % 6
        row = i // 6

        x = 25 + column * 160
        y = 90 + row * 103

        # Tile background
        elements.append(
            rect(x, y, 150, 93, CARD, 8)
        )

        # Decorative pixel
        elements.append(
            rect(
                x + 12,
                y + 12,
                5,
                5,
                CYAN,
                1
            )
        )

        # Technology logo
        icon = technology_icon(
            slug,
            x + 57,
            y + 13
        )

        if icon:

            elements.append(icon)

        else:

            fallback = alternative_icon(
                slug,
                x + 57,
                y + 13
            )

            if fallback:

                elements.append(fallback)

            else:

                elements.append(
                    text(
                        x + 75,
                        y + 43,
                        name[:4].upper(),
                        19,
                        CYAN,
                        "bold",
                        "middle"
                    )
                )

        # Technology name
        elements.append(
            text(
                x + 75,
                y + 74,
                name,
                14,
                WHITE,
                anchor="middle"
            )
        )

    elements.append(
        text(
            25,
            420,
            "// always adding new tools to the inventory.",
            13,
            MUTED
        )
    )

    save_svg(
        "tech-stack.svg",
        1000,
        440,
        elements
    )


# ------------------------------------------------------------
# PIXEL ART PALETTE
# ------------------------------------------------------------

ART_COLORS = {
    "1": "#103B60",
    "2": "#155D91",
    "3": "#00B4FF",
    "4": "#38BDF8",
    "5": "#BAE6FD",
    "6": "#E0F2FE"
}

# ------------------------------------------------------------
# CUSTOM PIXEL ART
# ------------------------------------------------------------

PIXEL_ART = {

    # Gaming controller
    "gaming": [
        "000000000000",
        "001111111100",
        "012222222210",
        "123333333321",
        "123433335321",
        "124443353531",
        "123433335321",
        "123333333321",
        "122211112221",
        "011100001110",
        "000000000000",
        "000000000000"
    ],

    # Headphones
    "music": [
        "000111111000",
        "001233332100",
        "012300003210",
        "123000000321",
        "120000000021",
        "120000000021",
        "123000000321",
        "145000000541",
        "145000000541",
        "145000000541",
        "034000000430",
        "000000000000"
    ],

    # Straw hat
    "anime": [
        "000000000000",
        "000033330000",
        "000344443000",
        "003455554300",
        "003455554300",
        "003222222300",
        "003333333300",
        "034444444430",
        "345555555543",
        "344444444443",
        "033333333330",
        "000000000000"
    ],

    # Encebollado bowl
    "food": [
        "000500500000",
        "005005005000",
        "000500500000",
        "003000030000",
        "034454443430",
        "344545454443",
        "155555555551",
        "123333333321",
        "012333333210",
        "001222222100",
        "000111111000",
        "000000000000"
    ]
}


def pixel_icon(name, x, y, size=5):

    elements = []

    pattern = PIXEL_ART[name]

    for row, line in enumerate(pattern):

        for column, value in enumerate(line):

            if value == "0":
                continue

            elements.append(
                rect(
                    x + column * size,
                    y + row * size,
                    size - 0.6,
                    size - 0.6,
                    ART_COLORS[value],
                    0.5
                )
            )

    return elements


# ------------------------------------------------------------
# ENHANCED PERSONAL INTERESTS
# ------------------------------------------------------------

def generate_enhanced_personal():

    elements = card_base(
        340,
        "11 // SIDE QUESTS",
        "Beyond the code"
    )

    interests = [
        (
            "gaming",
            "GAMING",
            "one more match."
        ),
        (
            "music",
            "MUSIC",
            "always on repeat."
        ),
        (
            "anime",
            "ANIME",
            "exploring the grand line."
        ),
        (
            "food",
            "FOOD",
            "encebollado supremacy."
        )
    ]

    for i, (icon, title, description) in enumerate(interests):

        x = 25 + (i % 2) * 480
        y = 90 + (i // 2) * 105

        # Card
        elements.append(
            rect(x, y, 470, 95, CARD, 8)
        )

        # Icon background
        elements.append(
            rect(
                x + 15,
                y + 14,
                68,
                68,
                "#101E30",
                8
            )
        )

        # Pixel art illustration
        elements.extend(
            pixel_icon(
                icon,
                x + 19,
                y + 18,
                5
            )
        )

        # Interest title
        elements.append(
            text(
                x + 100,
                y + 36,
                title,
                18,
                CYAN,
                "bold"
            )
        )

        # Interest description
        elements.append(
            text(
                x + 100,
                y + 62,
                description,
                14,
                WHITE
            )
        )

    elements.append(
        text(
            25,
            320,
            "// life is more than just writing code.",
            13,
            MUTED
        )
    )

    save_svg(
        "personal.svg",
        1000,
        340,
        elements
    )


# ------------------------------------------------------------
# MAIN EXECUTION
# ------------------------------------------------------------

if __name__ == "__main__":

    print("=" * 50)
    print("FRIEBROWNIE // VISUAL ENHANCEMENTS")
    print("=" * 50)

    generate_enhanced_tech_stack()
    generate_enhanced_personal()

    print("=" * 50)
    print("[OK] Visual enhancements completed.")