from pathlib import Path
from html import escape
from PIL import Image, ImageOps

# ============================================================
# FRIEBROWNIE // BLUE OCEAN
# GitHub Profile Card Generator
# ============================================================

ROOT = Path(__file__).resolve().parent.parent
ASSETS = ROOT / "assets"

ASSETS.mkdir(parents=True, exist_ok=True)

# ------------------------------------------------------------
# COLOR PALETTE
# ------------------------------------------------------------

BACKGROUND = "#080F1C"
CARD = "#0D1625"
BORDER = "#1E3048"

BLUE = "#00B4FF"
CYAN = "#38BDF8"
OCEAN = "#2563EB"

WHITE = "#E2E8F0"
MUTED = "#94A3B8"

PIXEL_COLORS = [
    "#081321",
    "#0C2038",
    "#103B60",
    "#155D91",
    "#1688BD",
    "#00B4FF",
    "#38BDF8",
    "#7DD3FC",
    "#BAE6FD",
    "#E0F2FE"
]

# ------------------------------------------------------------
# PIXEL FONT — 5 x 7
# ------------------------------------------------------------

FONT = {
    "F": [
        "11111",
        "10000",
        "10000",
        "11110",
        "10000",
        "10000",
        "10000"
    ],
    "R": [
        "11110",
        "10001",
        "10001",
        "11110",
        "10100",
        "10010",
        "10001"
    ],
    "I": [
        "11111",
        "00100",
        "00100",
        "00100",
        "00100",
        "00100",
        "11111"
    ],
    "E": [
        "11111",
        "10000",
        "10000",
        "11110",
        "10000",
        "10000",
        "11111"
    ],
    "B": [
        "11110",
        "10001",
        "10001",
        "11110",
        "10001",
        "10001",
        "11110"
    ],
    "O": [
        "01110",
        "10001",
        "10001",
        "10001",
        "10001",
        "10001",
        "01110"
    ],
    "W": [
        "10001",
        "10001",
        "10001",
        "10101",
        "10101",
        "10101",
        "01010"
    ],
    "N": [
        "10001",
        "11001",
        "11001",
        "10101",
        "10011",
        "10011",
        "10001"
    ]
}

# ------------------------------------------------------------
# SVG UTILITIES
# ------------------------------------------------------------

def rect(x, y, w, h, color, radius=0, opacity=1):
    return (
        f'<rect x="{x}" y="{y}" '
        f'width="{w}" height="{h}" '
        f'rx="{radius}" fill="{color}" '
        f'opacity="{opacity}"/>'
    )


def text(x, y, content, size=14, color=WHITE,
         weight="normal", anchor="start"):

    return (
        f'<text x="{x}" y="{y}" '
        f'font-family="monospace" '
        f'font-size="{size}" fill="{color}" '
        f'font-weight="{weight}" '
        f'text-anchor="{anchor}">'
        f'{escape(str(content))}</text>'
    )


def save_svg(filename, width, height, elements):

    svg = (
        '<svg xmlns="http://www.w3.org/2000/svg" '
        f'width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">'
        + "\n".join(elements)
        + "</svg>"
    )

    path = ASSETS / filename
    path.write_text(svg, encoding="utf-8")

    print(f"[OK] Generated: {filename}")


# ------------------------------------------------------------
# PIXEL TEXT GENERATOR
# ------------------------------------------------------------

def pixel_text(content, x, y, size=8, gap=2):

    elements = []
    cursor = x

    for character in content.upper():

        pattern = FONT.get(character)

        if not pattern:
            cursor += 6 * (size + gap)
            continue

        for row, line in enumerate(pattern):
            for col, value in enumerate(line):

                if value == "1":

                    color = (
                        CYAN if row < 2
                        else BLUE if row < 5
                        else OCEAN
                    )

                    elements.append(
                        rect(
                            cursor + col * (size + gap),
                            y + row * (size + gap),
                            size,
                            size,
                            color,
                            1
                        )
                    )

        cursor += 6 * (size + gap)

    return elements


# ------------------------------------------------------------
# PIXEL ART AVATAR
# ------------------------------------------------------------

def pixel_avatar(x, y, dimension=160, resolution=40):

    elements = []
    avatar_path = ASSETS / "avatar.png"

    if not avatar_path.exists():
        return elements

    with Image.open(avatar_path) as source:

        image = ImageOps.fit(
            source.convert("RGB"),
            (resolution, resolution),
            method=Image.Resampling.LANCZOS
        )

        image = ImageOps.autocontrast(
            ImageOps.grayscale(image)
        )

    cell = dimension / resolution

    for row in range(resolution):
        for col in range(resolution):

            brightness = image.getpixel((col, row))

            index = int(
                brightness / 255 * (len(PIXEL_COLORS) - 1)
            )

            elements.append(
                rect(
                    round(x + col * cell, 2),
                    round(y + row * cell, 2),
                    round(cell - 0.5, 2),
                    round(cell - 0.5, 2),
                    PIXEL_COLORS[index],
                    0.3
                )
            )

    return elements


# ------------------------------------------------------------
# MAIN PROFILE HEADER
# ------------------------------------------------------------

def generate_header():

    width = 1000
    height = 300

    elements = []

    # Main background
    elements.append(
        rect(0, 0, width, height, BACKGROUND, 16)
    )

    elements.append(
        '<rect x="1" y="1" width="998" height="298" '
        'rx="16" fill="none" stroke="#1E3048" '
        'stroke-width="2"/>'
    )

    # Top information
    elements.append(
        text(25, 30, "01 // BLUE OCEAN", 13, BLUE, "bold")
    )

    elements.append(
        text(975, 30, "SYSTEM ONLINE", 12, CYAN,
             anchor="end")
    )

    # Decorative divider
    elements.append(
        rect(25, 45, 950, 1, BORDER)
    )

    # Avatar container
    elements.append(
        rect(22, 64, 176, 176, BORDER, 8)
    )

    elements.append(
        rect(26, 68, 168, 168, CARD, 5)
    )

    elements.extend(
        pixel_avatar(30, 72, 160, 40)
    )

    # Username
    elements.append(
        text(222, 78, ">_ @friebrownie", 15, CYAN)
    )

    # Main pixel title
    elements.extend(
        pixel_text(
            "FRIEBROWNIE",
            x=222,
            y=96,
            size=9,
            gap=2
        )
    )

    # Description
    elements.append(
        text(
            222, 190,
            "just a guy exploring tech & the grand line.",
            16, WHITE
        )
    )

    elements.append(
        text(
            222, 219,
            "Ecuador / developer in progress / Liberato",
            13, MUTED
        )
    )

    # Footer divider
    elements.append(
        rect(25, 250, 950, 1, BORDER)
    )

    # Personal slogan
    elements.append(
        text(
            25, 278,
            "code. game. eat encebollado. repeat.",
            13, CYAN
        )
    )

    # Decorative status pixels
    for i, color in enumerate(PIXEL_COLORS):

        elements.append(
            rect(
                843 + i * 13,
                267,
                9,
                9,
                color,
                1
            )
        )

    save_svg(
        "header.svg",
        width,
        height,
        elements
    )

# ------------------------------------------------------------
# REUSABLE CARD TEMPLATE
# ------------------------------------------------------------

def card_base(height, section, title):

    elements = [
        rect(0, 0, 1000, height, BACKGROUND, 16),

        f'<rect x="1" y="1" width="998" '
        f'height="{height - 2}" rx="16" '
        f'fill="none" stroke="{BORDER}" '
        f'stroke-width="2"/>',

        text(25, 27, section, 12, BLUE, "bold"),
        text(25, 55, title, 23, WHITE, "bold"),

        rect(25, 72, 950, 1, BORDER)
    ]

    for i, color in enumerate(PIXEL_COLORS):

        elements.append(
            rect(
                843 + i * 13,
                24,
                9,
                9,
                color,
                1
            )
        )

    return elements


# ------------------------------------------------------------
# ABOUT ME
# ------------------------------------------------------------

def generate_about():

    elements = card_base(
        300,
        "02 // USER PROFILE",
        "About me"
    )

    elements.append(
        rect(25, 88, 950, 187, CARD, 9)
    )

    elements.append(
        text(45, 115, "$ whoami", 16, CYAN, "bold")
    )

    lines = [
        ("alias", "Liberato"),
        ("username", "@friebrownie"),
        ("origin", "Ecuador"),
        ("class", "Information Systems Engineering Student"),
        ("interests", "Software, databases & cybersecurity"),
        ("status", "Still learning, still building.")
    ]

    for i, (label, value) in enumerate(lines):

        y = 142 + i * 23

        elements.append(
            text(45, y, label, 15, MUTED)
        )

        elements.append(
            text(180, y, ":", 15, BLUE)
        )

        elements.append(
            text(200, y, value, 15, WHITE)
        )

    save_svg("about.svg", 1000, 300, elements)


# ------------------------------------------------------------
# TECHNOLOGY STACK
# ------------------------------------------------------------

def generate_tech_stack():

    elements = card_base(
        430,
        "04 // INVENTORY",
        "Tech stack"
    )

    technologies = [
        ("JS", "JavaScript"),
        ("PY", "Python"),
        ("JV", "Java"),
        ("C++", "C++"),
        ("HTML", "HTML5"),
        ("CSS", "CSS3"),
        ("NODE", "Node.js"),
        ("EXP", "Express"),
        ("SQL", "MySQL"),
        ("LITE", "SQLite"),
        ("MDB", "MariaDB"),
        ("GIT", "Git"),
        ("GH", "GitHub"),
        ("DKR", "Docker"),
        ("JEST", "Jest"),
        ("VSC", "VS Code"),
        ("JWT", "JWT"),
        ("NET", "Networking")
    ]

    columns = 6
    tile_width = 150
    tile_height = 86
    gap = 10

    for i, (symbol, name) in enumerate(technologies):

        col = i % columns
        row = i // columns

        x = 25 + col * (tile_width + gap)
        y = 90 + row * (tile_height + gap)

        elements.append(
            rect(
                x, y,
                tile_width,
                tile_height,
                CARD,
                8
            )
        )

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

        elements.append(
            text(
                x + tile_width / 2,
                y + 40,
                symbol,
                23,
                CYAN,
                "bold",
                "middle"
            )
        )

        elements.append(
            text(
                x + tile_width / 2,
                y + 65,
                name,
                13,
                WHITE,
                anchor="middle"
            )
        )

    elements.append(
        text(
            25, 405,
            "// always adding new tools to the inventory.",
            13, MUTED
        )
    )

    save_svg("tech-stack.svg", 1000, 430, elements)


# ------------------------------------------------------------
# PERSONAL INTERESTS
# ------------------------------------------------------------

def generate_personal():

    elements = card_base(
        300,
        "09 // SIDE QUESTS",
        "Beyond the code"
    )

    interests = [
        ("01", "GAMING", "one more match."),
        ("02", "MUSIC", "always on repeat."),
        ("03", "ANIME", "exploring the grand line."),
        ("04", "FOOD", "encebollado supremacy.")
    ]

    for i, (number, title, description) in enumerate(interests):

        x = 25 + (i % 2) * 480
        y = 90 + (i // 2) * 90

        elements.append(
            rect(x, y, 470, 80, CARD, 8)
        )

        elements.append(
            text(x + 18, y + 27, number, 15, BLUE, "bold")
        )

        elements.append(
            text(x + 65, y + 29, title, 18, CYAN, "bold")
        )

        elements.append(
            text(x + 65, y + 55, description, 14, MUTED)
        )

    elements.append(
        text(
            25, 280,
            "// life is more than just writing code.",
            13, MUTED
        )
    )

    save_svg("personal.svg", 1000, 300, elements)


# ------------------------------------------------------------
# FOOTER
# ------------------------------------------------------------

def generate_footer():

    elements = [
        rect(0, 0, 1000, 135, BACKGROUND, 16),

        '<rect x="1" y="1" width="998" height="133" '
        'rx="16" fill="none" stroke="#1E3048" '
        'stroke-width="2"/>',

        text(
            500, 29,
            "// END OF TRANSMISSION",
            12, BLUE, "bold", "middle"
        ),

        text(
            500, 66,
            "keep learning. keep building. keep sailing.",
            22, WHITE, "bold", "middle"
        ),

        text(
            500, 95,
            "made with code, music & encebollado.",
            14, MUTED, anchor="middle"
        )
    ]

    for i, color in enumerate(PIXEL_COLORS):

        elements.append(
            rect(
                438 + i * 13,
                113,
                9,
                9,
                color,
                1
            )
        )

    save_svg("footer.svg", 1000, 135, elements)
# ------------------------------------------------------------
# MAIN EXECUTION
# ------------------------------------------------------------

if __name__ == "__main__":

    print("=" * 50)
    print("FRIEBROWNIE // BLUE OCEAN")
    print("Profile Card Generator")
    print("=" * 50)

    generate_header()
    generate_about()
    generate_tech_stack()
    generate_personal()
    generate_footer()

    print("=" * 50)
    print("Generation completed successfully.")