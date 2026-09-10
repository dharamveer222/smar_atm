"""
Generate a professional 17-slide PowerPoint presentation for the Smart ATM Banking System.
Features an attractive gradient theme with glassmorphism-style cards and UI screenshots.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn
import os

# ── Configuration ─────────────────────────────────────────────────
SLIDE_WIDTH = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)

# Premium Color Palette
BG_DARK = RGBColor(0x05, 0x07, 0x14)           # Ultra-deep navy
BG_CARD = RGBColor(0x0D, 0x12, 0x25)           # Card dark
BG_CARD_LIGHT = RGBColor(0x13, 0x1A, 0x30)     # Card lighter
BLUE_PRIMARY = RGBColor(0x38, 0x7A, 0xFF)      # Electric blue
BLUE_GLOW = RGBColor(0x60, 0x9C, 0xFF)         # Blue glow
CYAN = RGBColor(0x00, 0xD4, 0xFF)              # Neon cyan
GREEN = RGBColor(0x00, 0xE6, 0x96)             # Emerald green
PURPLE = RGBColor(0xA7, 0x78, 0xFF)            # Soft purple
PINK = RGBColor(0xFF, 0x61, 0x9D)              # Hot pink
ORANGE = RGBColor(0xFF, 0x8C, 0x42)            # Warm orange
RED = RGBColor(0xFF, 0x4D, 0x6A)               # Soft red
GOLD = RGBColor(0xFF, 0xD7, 0x00)              # Gold
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
OFF_WHITE = RGBColor(0xE2, 0xE8, 0xF0)         # Slightly muted white
LIGHT_GRAY = RGBColor(0x94, 0xA3, 0xB8)        # Slate gray
MED_GRAY = RGBColor(0x64, 0x74, 0x8B)          # Medium slate
DIM_GRAY = RGBColor(0x47, 0x55, 0x69)          # Dim slate

TOTAL_SLIDES = 16

# Image directory
IMG_DIR = r"C:\Users\DELL\.gemini\antigravity\brain\bb3dd66b-8d5b-4a19-b4b5-8e32b4209b23"


def find_image(prefix):
    """Find image file by prefix."""
    if not os.path.isdir(IMG_DIR):
        return None
    for f in os.listdir(IMG_DIR):
        if f.startswith(prefix) and (f.endswith('.png') or f.endswith('.jpg')):
            return os.path.join(IMG_DIR, f)
    return None


# ── Helper functions ──────────────────────────────────────────────

def set_bg(slide):
    """Set ultra-dark background."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = BG_DARK


def add_shape(slide, left, top, w, h, color=BG_CARD, border_color=None):
    """Add rounded rectangle shape."""
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    if border_color:
        shape.line.color.rgb = border_color
        shape.line.width = Pt(1)
    else:
        shape.line.fill.background()
    return shape


def add_rect(slide, left, top, w, h, color=BLUE_PRIMARY):
    """Add a rectangle (accent bar or divider)."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, w, h)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_circle(slide, left, top, size, color=BLUE_PRIMARY):
    """Add a circle shape."""
    shape = slide.shapes.add_shape(MSO_SHAPE.OVAL, left, top, size, size)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def text_box(slide, left, top, w, h, text, size=18, color=WHITE,
             bold=False, align=PP_ALIGN.LEFT, font='Calibri'):
    """Add a text box."""
    tb = slide.shapes.add_textbox(left, top, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font
    p.alignment = align
    return tb


def multi_text(slide, left, top, w, h, lines, size=14, color=LIGHT_GRAY,
               spacing=6, font='Calibri', bullet="▸"):
    """Add multi-line bulleted text."""
    tb = slide.shapes.add_textbox(left, top, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = f"{bullet}  {line}" if bullet else line
        p.font.size = Pt(size)
        p.font.color.rgb = color
        p.font.name = font
        p.space_after = Pt(spacing)
        p.space_before = Pt(2)
    return tb


def slide_number(slide, num):
    """Add slide number."""
    text_box(slide, Inches(11.8), Inches(7.05), Inches(1.2), Inches(0.35),
             f"{num} / {TOTAL_SLIDES}", size=9, color=DIM_GRAY,
             align=PP_ALIGN.RIGHT)


def section_title(slide, title, subtitle=None):
    """Add section header with gradient accent."""
    # Accent bar
    add_rect(slide, Inches(0.8), Inches(0.55), Inches(0.12), Inches(0.55), CYAN)
    # Title
    text_box(slide, Inches(1.15), Inches(0.45), Inches(10), Inches(0.7),
             title, size=34, color=WHITE, bold=True)
    if subtitle:
        text_box(slide, Inches(1.15), Inches(1.15), Inches(10), Inches(0.35),
                 subtitle, size=15, color=LIGHT_GRAY)
    # Top line
    add_rect(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.04), BLUE_PRIMARY)


def ui_slide(slide, title, subtitle, img_prefix, features, slide_num):
    """Standard UI screenshot slide layout."""
    set_bg(slide)
    section_title(slide, title, subtitle)

    img = find_image(img_prefix)
    if img:
        # Image container
        add_shape(slide, Inches(0.6), Inches(1.7), Inches(7.3), Inches(5.3),
                  BG_CARD, BLUE_PRIMARY)
        slide.shapes.add_picture(img, Inches(0.75), Inches(1.85), Inches(7.0), Inches(5.0))

    # Feature list
    add_shape(slide, Inches(8.2), Inches(1.7), Inches(4.6), Inches(5.3),
              BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))
    text_box(slide, Inches(8.5), Inches(1.9), Inches(4.0), Inches(0.4),
             "Key Features", size=18, color=CYAN, bold=True)
    add_rect(slide, Inches(8.5), Inches(2.35), Inches(2.0), Inches(0.03), CYAN)
    multi_text(slide, Inches(8.5), Inches(2.55), Inches(4.0), Inches(4.0),
               features, size=13, color=OFF_WHITE, spacing=7)

    slide_number(slide, slide_num)


# ── Slide Builders ────────────────────────────────────────────────

def slide_01_title(prs, slide_num):
    """Slide 1: Title / Front Page"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)

    # Decorative elements
    add_rect(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), BLUE_PRIMARY)
    add_circle(slide, Inches(-1.5), Inches(-1.5), Inches(5), RGBColor(0x0A, 0x15, 0x30))
    add_circle(slide, Inches(10), Inches(5), Inches(4.5), RGBColor(0x08, 0x12, 0x28))
    add_shape(slide, Inches(2), Inches(1.8), Inches(9.3), Inches(5.0),
              RGBColor(0x0A, 0x10, 0x20), border_color=RGBColor(0x1E, 0x29, 0x3B))

    # Badge
    add_shape(slide, Inches(5.2), Inches(2.1), Inches(2.9), Inches(0.45),
              BLUE_PRIMARY)
    text_box(slide, Inches(5.2), Inches(2.14), Inches(2.9), Inches(0.4),
             "SMART ATM BANKING", size=12, color=WHITE,
             bold=True, align=PP_ALIGN.CENTER)

    # Main title
    text_box(slide, Inches(2.2), Inches(2.9), Inches(8.9), Inches(1.2),
             "Smart ATM", size=62, color=WHITE,
             bold=True, align=PP_ALIGN.CENTER)
    text_box(slide, Inches(2.2), Inches(4.0), Inches(8.9), Inches(0.9),
             "Banking System", size=46, color=CYAN,
             bold=True, align=PP_ALIGN.CENTER)

    # Subtitle
    text_box(slide, Inches(3.0), Inches(5.0), Inches(7.3), Inches(0.45),
             "A Secure, Fast & Modern Web-Based ATM Banking Simulation",
             size=16, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

    # Divider
    add_rect(slide, Inches(5.8), Inches(5.65), Inches(1.7), Inches(0.03), CYAN)

    # Tech stack
    text_box(slide, Inches(3.0), Inches(5.85), Inches(7.3), Inches(0.35),
             "Python Flask  ·  MySQL  ·  HTML/CSS/JS  ·  Glassmorphism UI",
             size=12, color=MED_GRAY, align=PP_ALIGN.CENTER)

    # Date
    text_box(slide, Inches(3.0), Inches(6.25), Inches(7.3), Inches(0.3),
             "Project Presentation  •  April 2026",
             size=12, color=DIM_GRAY, align=PP_ALIGN.CENTER)

    # Bottom bar
    add_rect(slide, Inches(0), Inches(7.44), SLIDE_WIDTH, Inches(0.06), BLUE_PRIMARY)
    slide_number(slide, slide_num)



def slide_03_introduction(prs, slide_num):
    """Slide 3: Introduction & Overview"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    section_title(slide, "Introduction & Overview",
                  "Understanding the Smart ATM Banking System")

    # Left card
    add_shape(slide, Inches(0.6), Inches(1.7), Inches(6.0), Inches(5.3),
              BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))

    text_box(slide, Inches(0.9), Inches(1.9), Inches(5.4), Inches(0.4),
             "What is Smart ATM?", size=22, color=CYAN, bold=True)
    add_rect(slide, Inches(0.9), Inches(2.35), Inches(1.5), Inches(0.03), CYAN)

    text_box(slide, Inches(0.9), Inches(2.55), Inches(5.4), Inches(1.4),
             "Smart ATM Banking System is a full-featured web-based ATM simulation "
             "that replicates real-world banking operations in a secure, modern, "
             "and user-friendly digital environment. Built with Python Flask and MySQL, "
             "it offers a complete banking experience.",
             size=14, color=LIGHT_GRAY)

    text_box(slide, Inches(0.9), Inches(4.0), Inches(5.4), Inches(0.35),
             "Key Highlights", size=18, color=GREEN, bold=True)
    add_rect(slide, Inches(0.9), Inches(4.4), Inches(1.2), Inches(0.03), GREEN)

    highlights = [
        "Web-based ATM banking simulation",
        "Glassmorphism UI with dark theme design",
        "103 pre-seeded demo user accounts",
        "Real-time balance updates & transaction logging",
        "Multi-service banking operations",
        "Secure PIN-based authentication system",
    ]
    multi_text(slide, Inches(0.9), Inches(4.55), Inches(5.4), Inches(2.2),
               highlights, size=13, color=OFF_WHITE)

    # Right - screenshot
    add_shape(slide, Inches(7.0), Inches(1.7), Inches(5.7), Inches(5.3),
              BG_CARD, border_color=BLUE_PRIMARY)
    img = find_image("login_screen")
    if img:
        slide.shapes.add_picture(img, Inches(7.2), Inches(1.9), Inches(5.3), Inches(4.9))

    slide_number(slide, slide_num)


def slide_04_problem(prs, slide_num):
    """Slide 4: Problem Statement"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    section_title(slide, "Problem Statement",
                  "Challenges in Traditional ATM Systems")

    problems = [
        ("Limited Accessibility",
         "Traditional ATMs require physical presence and are limited by location and operating hours.",
         RED, "🚫"),
        ("Security Concerns",
         "Card skimming, shoulder surfing, and outdated security protocols pose serious threats.",
         ORANGE, "⚠️"),
        ("Poor User Experience",
         "Legacy ATM interfaces are outdated, unintuitive, and lack modern design principles.",
         PURPLE, "😞"),
        ("No Digital Integration",
         "Traditional ATMs don't integrate with web services, mobile platforms, or modern APIs.",
         CYAN, "🔗"),
    ]

    for i, (title, desc, color, icon) in enumerate(problems):
        col = i % 2
        row = i // 2
        x = Inches(0.6 + col * 6.3)
        y = Inches(1.7 + row * 2.7)
        add_shape(slide, x, y, Inches(5.9), Inches(2.4),
                  BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))
        # Accent bar left
        add_rect(slide, x + Inches(0.12), y + Inches(0.3), Inches(0.08), Inches(0.5), color)
        # Icon
        text_box(slide, x + Inches(0.4), y + Inches(0.2), Inches(0.5), Inches(0.5),
                 icon, size=24)
        text_box(slide, x + Inches(0.9), y + Inches(0.25), Inches(4.8), Inches(0.4),
                 title, size=20, color=color, bold=True)
        text_box(slide, x + Inches(0.4), y + Inches(0.9), Inches(5.2), Inches(1.2),
                 desc, size=14, color=LIGHT_GRAY)

    slide_number(slide, slide_num)


def slide_05_objectives(prs, slide_num):
    """Slide 5: Project Objectives"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    section_title(slide, "Project Objectives", "Goals & Target Outcomes")

    objectives = [
        ("🎯", "Simulate Real ATM", "Create a realistic ATM that mirrors actual banking "
         "operations including withdrawals, transfers, and payments.", BLUE_PRIMARY),
        ("🔒", "Ensure Security", "Implement robust security with PIN hashing, "
         "session management, and account lockout.", CYAN),
        ("🎨", "Modern UI/UX", "Deliver a premium glassmorphism UI with dark theme, "
         "smooth animations, and responsive design.", GREEN),
        ("⚡", "High Performance", "Build a fast, lightweight system using Python Flask "
         "and MySQL for efficient transactions.", PURPLE),
        ("📊", "Transaction Mgmt", "Log all financial activities with detailed history, "
         "mini-statements, and real-time tracking.", ORANGE),
        ("🔧", "Easy Deployment", "Design for simple setup using XAMPP + Python, "
         "with quick deployment on any machine.", PINK),
    ]

    for i, (icon, title, desc, color) in enumerate(objectives):
        col = i % 3
        row = i // 3
        x = Inches(0.6 + col * 4.1)
        y = Inches(1.7 + row * 2.8)
        add_shape(slide, x, y, Inches(3.8), Inches(2.5),
                  BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))
        # Icon circle bg
        add_circle(slide, x + Inches(0.2), y + Inches(0.2), Inches(0.55),
                   RGBColor(0x15, 0x1E, 0x35))
        text_box(slide, x + Inches(0.2), y + Inches(0.22), Inches(0.55), Inches(0.5),
                 icon, size=22, align=PP_ALIGN.CENTER)
        text_box(slide, x + Inches(0.85), y + Inches(0.25), Inches(2.7), Inches(0.35),
                 title, size=16, color=color, bold=True)
        text_box(slide, x + Inches(0.2), y + Inches(0.9), Inches(3.4), Inches(1.4),
                 desc, size=12, color=LIGHT_GRAY)

    slide_number(slide, slide_num)


def slide_06_tech_stack(prs, slide_num):
    """Slide 6: Technology Stack"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    section_title(slide, "Technology Stack", "Tools & Technologies Used")

    categories = [
        ("Backend", [
            ("Python 3.x", "Core programming language"),
            ("Flask", "Lightweight micro web framework"),
            ("Werkzeug", "Security & password hashing"),
        ], BLUE_PRIMARY),
        ("Database", [
            ("MySQL", "Relational database management"),
            ("XAMPP", "Local development server"),
            ("mysql-connector", "Python-MySQL bridge"),
        ], CYAN),
        ("Frontend", [
            ("HTML5", "Semantic page structure"),
            ("CSS3", "Glassmorphism styling & animations"),
            ("JavaScript", "Client-side interactivity"),
            ("Jinja2", "Server-side templating engine"),
        ], GREEN),
        ("Security", [
            ("Scrypt Hashing", "PIN protection"),
            ("Session Mgmt", "Flask server-side sessions"),
            ("Parameterized SQL", "Injection prevention"),
        ], RED),
    ]

    x_positions = [Inches(0.6), Inches(3.4), Inches(6.2), Inches(9.6)]

    for idx, (cat_name, items, color) in enumerate(categories):
        x = x_positions[idx]
        card_h = Inches(0.6 + len(items) * 0.55)
        add_shape(slide, x, Inches(1.7), Inches(2.55), Inches(5.3),
                  BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))
        # Category header
        add_rect(slide, x, Inches(1.7), Inches(2.55), Inches(0.5), color)
        text_box(slide, x + Inches(0.1), Inches(1.73), Inches(2.35), Inches(0.45),
                 cat_name, size=15, color=WHITE, bold=True, align=PP_ALIGN.CENTER)

        for j, (tech, desc) in enumerate(items):
            ty = Inches(2.4 + j * 0.75)
            add_rect(slide, x + Inches(0.15), ty, Inches(0.06), Inches(0.45), color)
            text_box(slide, x + Inches(0.35), ty, Inches(2.0), Inches(0.3),
                     tech, size=12, color=WHITE, bold=True)
            text_box(slide, x + Inches(0.35), ty + Inches(0.28), Inches(2.0), Inches(0.25),
                     desc, size=10, color=MED_GRAY)

    slide_number(slide, slide_num)


def slide_07_architecture(prs, slide_num):
    """Slide 7: System Architecture"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    section_title(slide, "System Architecture",
                  "Three-Tier Web Application Architecture")

    # Architecture diagram
    img = find_image("architecture_diagram")
    if img:
        add_shape(slide, Inches(0.6), Inches(1.7), Inches(7.0), Inches(5.3),
                  BG_CARD, border_color=BLUE_PRIMARY)
        slide.shapes.add_picture(img, Inches(0.8), Inches(1.9), Inches(6.6), Inches(4.9))

    # Right side explanation
    add_shape(slide, Inches(8.0), Inches(1.7), Inches(4.8), Inches(5.3),
              BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))

    tiers = [
        ("Presentation Tier", "HTML5, CSS3 with Glassmorphism, JavaScript & "
         "Jinja2 Templates for UI rendering.", BLUE_PRIMARY),
        ("Application Tier", "Python Flask handles routing, authentication, "
         "business logic & transaction processing.", CYAN),
        ("Data Tier", "MySQL via XAMPP stores users, hashed PINs, "
         "balances, and transaction records.", GREEN),
    ]

    for i, (title, desc, color) in enumerate(tiers):
        y = Inches(2.0 + i * 1.65)
        add_rect(slide, Inches(8.25), y, Inches(0.08), Inches(0.4), color)
        text_box(slide, Inches(8.55), y, Inches(4.0), Inches(0.35),
                 title, size=16, color=color, bold=True)
        text_box(slide, Inches(8.55), y + Inches(0.42), Inches(4.0), Inches(1.0),
                 desc, size=12, color=LIGHT_GRAY)

    slide_number(slide, slide_num)


def slide_08_database(prs, slide_num):
    """Slide 8: Database Design (ER Diagram)"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    section_title(slide, "Database Design",
                  "Entity-Relationship Diagram & Schema")

    # ER Diagram
    img = find_image("er_diagram")
    if img:
        add_shape(slide, Inches(0.6), Inches(1.7), Inches(6.8), Inches(5.3),
                  BG_CARD, border_color=BLUE_PRIMARY)
        slide.shapes.add_picture(img, Inches(0.8), Inches(1.9), Inches(6.4), Inches(4.9))

    # Users Table
    add_shape(slide, Inches(7.7), Inches(1.7), Inches(5.0), Inches(2.4),
              BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))
    add_rect(slide, Inches(7.7), Inches(1.7), Inches(5.0), Inches(0.45), BLUE_PRIMARY)
    text_box(slide, Inches(7.9), Inches(1.73), Inches(4.6), Inches(0.4),
             "👤 Users Table", size=15, color=WHITE, bold=True)
    user_fields = [
        "id — INT (Primary Key, Auto Increment)",
        "account_number — VARCHAR(20) Unique",
        "name — VARCHAR(100)",
        "pin — VARCHAR(255) Hashed",
        "balance — DOUBLE (Default: 10,000)",
    ]
    multi_text(slide, Inches(7.9), Inches(2.2), Inches(4.6), Inches(1.6),
               user_fields, size=11, color=OFF_WHITE, bullet="•")

    # Transactions Table
    add_shape(slide, Inches(7.7), Inches(4.3), Inches(5.0), Inches(2.7),
              BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))
    add_rect(slide, Inches(7.7), Inches(4.3), Inches(5.0), Inches(0.45), CYAN)
    text_box(slide, Inches(7.9), Inches(4.33), Inches(4.6), Inches(0.4),
             "📋 Transactions Table", size=15, color=WHITE, bold=True)
    txn_fields = [
        "id — INT (Primary Key, Auto Increment)",
        "user_id — INT (Foreign Key → Users)",
        "type — VARCHAR(50)",
        "description — VARCHAR(255)",
        "amount — DOUBLE",
        "date_time — TIMESTAMP",
    ]
    multi_text(slide, Inches(7.9), Inches(4.85), Inches(4.6), Inches(2.0),
               txn_fields, size=11, color=OFF_WHITE, bullet="•")

    slide_number(slide, slide_num)


def slide_09_features(prs, slide_num):
    """Slide 9: Key Features & Services"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    section_title(slide, "Key Features & Services",
                  "Core Banking Operations")

    services = [
        ("💰", "Cash Withdrawal", "Withdraw up to ₹50,000 with real-time balance check", BLUE_PRIMARY),
        ("💵", "Balance Inquiry", "View current balance in Indian currency format", CYAN),
        ("🔄", "Fund Transfer", "Inter-account transfers with recipient verification", GREEN),
        ("📋", "Bill Payment", "Electricity, mobile recharge & water bill payments", PURPLE),
        ("📊", "Transaction History", "Complete activity log with timestamps & details", ORANGE),
        ("📄", "Mini Statement", "Quick summary of last 5 transactions", PINK),
        ("🔐", "Change PIN", "Secure PIN update with current PIN verification", RED),
        ("🎲", "Generate PIN", "Auto-generate random 4-digit PIN", GOLD),
        ("⚙️", "Settings", "Manage preferences, PIN & account navigation", BLUE_GLOW),
    ]

    for i, (icon, title, desc, color) in enumerate(services):
        col = i % 3
        row = i // 3
        x = Inches(0.6 + col * 4.1)
        y = Inches(1.7 + row * 1.8)
        add_shape(slide, x, y, Inches(3.8), Inches(1.55),
                  BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))
        # Color accent top
        add_rect(slide, x, y, Inches(3.8), Inches(0.04), color)
        text_box(slide, x + Inches(0.15), y + Inches(0.12), Inches(0.45), Inches(0.4),
                 icon, size=20, align=PP_ALIGN.CENTER)
        text_box(slide, x + Inches(0.6), y + Inches(0.15), Inches(3.0), Inches(0.3),
                 title, size=14, color=color, bold=True)
        text_box(slide, x + Inches(0.15), y + Inches(0.55), Inches(3.5), Inches(0.8),
                 desc, size=11, color=LIGHT_GRAY)

    slide_number(slide, slide_num)


def slide_10_ui_login(prs, slide_num):
    """Slide 10: UI — Login Screen"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    ui_slide(slide, "User Interface — Login Screen",
             "PIN Entry & Authentication", "login_screen",
             [
                 "Glassmorphism card with frosted glass effect",
                 "Animated bank card logo illustration",
                 "4-digit PIN entry with individual input boxes",
                 "Login attempt counter (3 max)",
                 "Account lockout on failed attempts",
                 "Forgot PIN recovery option",
                 "Smooth fade-in page animations",
                 "Dark navy theme with blue accents",
             ], slide_num)


def slide_11_ui_dashboard(prs, slide_num):
    """Slide 11: UI — Dashboard"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    ui_slide(slide, "User Interface — Dashboard",
             "Main Control Panel After Login", "dashboard_screen",
             [
                 "Top navigation with brand & user avatar",
                 "Personalized welcome greeting",
                 "Real-time balance display (₹ formatted)",
                 "7 feature cards in responsive grid",
                 "Icon-based navigation with descriptions",
                 "Quick access to all banking services",
                 "Logout with session cleanup",
                 "Staggered fade-in animations",
             ], slide_num)


def slide_12_ui_withdrawal(prs, slide_num):
    """Slide 12: UI — Cash Withdrawal"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    ui_slide(slide, "User Interface — Cash Withdrawal",
             "ATM Cash Withdrawal Service", "withdrawal_screen",
             [
                 "Quick-select denomination buttons",
                 "Custom amount input field",
                 "Real-time balance validation",
                 "₹50,000 per-transaction limit",
                 "Insufficient balance error handling",
                 "Success screen with amount display",
                 "Auto transaction logging to DB",
                 "Updated balance after withdrawal",
             ], slide_num)


def slide_13_ui_transfer(prs, slide_num):
    """Slide 13: UI — Fund Transfer"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    ui_slide(slide, "User Interface — Fund Transfer",
             "Inter-Account Money Transfer", "transfer_screen",
             [
                 "12-digit recipient account input",
                 "Recipient account validation",
                 "Self-transfer prevention",
                 "Dual transaction logging",
                 "Atomic operation with rollback",
                 "Balance deduction & credit together",
                 "Success message with recipient name",
                 "Real-time balance update",
             ], slide_num)


def slide_14_ui_bills(prs, slide_num):
    """Slide 14: UI — Bill Payment"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    ui_slide(slide, "User Interface — Bill Payment",
             "Electricity, Mobile & Water Payments", "bill_payment_screen",
             [
                 "3 bill types: Electricity, Mobile, Water",
                 "10 electricity distribution providers",
                 "4 mobile operators (Jio, Airtel, Vi, BSNL)",
                 "5 water boards across India",
                 "Consumer/mobile number validation",
                 "Provider-specific descriptions",
                 "Instant balance deduction & logging",
                 "Payment success receipt display",
             ], slide_num)


def slide_15_ui_transactions(prs, slide_num):
    """Slide 15: UI — Transaction History"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    ui_slide(slide, "User Interface — Transactions",
             "Transaction History & Mini Statement", "transactions_screen",
             [
                 "Recent 10 transactions view",
                 "Color-coded credit/debit indicators",
                 "Green arrows for credits received",
                 "Red arrows for debits/payments",
                 "Formatted date/time display",
                 "Indian currency formatting (₹)",
                 "Full history view link",
                 "Printable mini-statement format",
             ], slide_num)


def slide_16_future(prs, slide_num):
    """Slide 16: Future Scope & Security"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    section_title(slide, "Security & Future Scope",
                  "Protection Measures & Planned Enhancements")

    # Security card - Left
    add_shape(slide, Inches(0.6), Inches(1.7), Inches(5.8), Inches(5.3),
              BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))
    text_box(slide, Inches(0.9), Inches(1.9), Inches(5.2), Inches(0.4),
             "🔒 Security Features", size=20, color=RED, bold=True)
    add_rect(slide, Inches(0.9), Inches(2.35), Inches(2.0), Inches(0.03), RED)

    security = [
        ("PIN Hashing", "Werkzeug scrypt — PINs never stored in plaintext", BLUE_PRIMARY),
        ("Session Management", "Flask secure sessions with server-side state", CYAN),
        ("Account Lockout", "3-attempt limit — locks after failures", RED),
        ("SQL Injection Prevention", "Parameterized queries throughout", GREEN),
        ("Input Validation", "Server-side regex for mobile, account numbers", PURPLE),
        ("Transaction Safety", "Atomic operations with rollback on failure", ORANGE),
    ]

    for i, (title, desc, color) in enumerate(security):
        y = Inches(2.55 + i * 0.72)
        add_rect(slide, Inches(0.9), y, Inches(0.06), Inches(0.35), color)
        text_box(slide, Inches(1.15), y - Inches(0.02), Inches(4.9), Inches(0.3),
                 title, size=13, color=color, bold=True)
        text_box(slide, Inches(1.15), y + Inches(0.28), Inches(4.9), Inches(0.35),
                 desc, size=11, color=LIGHT_GRAY)

    # Future scope card - Right
    add_shape(slide, Inches(6.8), Inches(1.7), Inches(5.8), Inches(5.3),
              BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))
    text_box(slide, Inches(7.1), Inches(1.9), Inches(5.2), Inches(0.4),
             "🚀 Future Enhancements", size=20, color=GREEN, bold=True)
    add_rect(slide, Inches(7.1), Inches(2.35), Inches(2.0), Inches(0.03), GREEN)

    future = [
        "📱 Mobile responsive PWA",
        "👆 Biometric authentication (Face ID / Fingerprint)",
        "🤖 AI-powered fraud detection system",
        "📷 QR code-based payments",
        "💳 UPI integration for real-time payments",
        "🌐 Multi-language support (Hindi, Tamil, etc.)",
        "☁️ Cloud deployment (AWS / Azure)",
        "📧 Email/SMS transaction notifications",
        "📈 Admin analytics dashboard",
    ]
    multi_text(slide, Inches(7.1), Inches(2.55), Inches(5.2), Inches(4.2),
               future, size=12, color=OFF_WHITE, spacing=6)

    slide_number(slide, slide_num)


def slide_17_thankyou(prs, slide_num):
    """Slide 17: Conclusion & Thank You"""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)

    # Top accent bar
    add_rect(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), BLUE_PRIMARY)

    # Decorative background shapes
    add_circle(slide, Inches(-1), Inches(-1), Inches(4), RGBColor(0x0A, 0x15, 0x30))
    add_circle(slide, Inches(10.5), Inches(5.5), Inches(3.5), RGBColor(0x08, 0x12, 0x28))

    # Conclusion card
    add_shape(slide, Inches(1.5), Inches(1.0), Inches(10.3), Inches(2.5),
              BG_CARD, border_color=RGBColor(0x1E, 0x29, 0x3B))

    text_box(slide, Inches(1.8), Inches(1.15), Inches(9.7), Inches(0.4),
             "CONCLUSION", size=14, color=CYAN, bold=True, align=PP_ALIGN.CENTER)
    add_rect(slide, Inches(5.8), Inches(1.58), Inches(1.6), Inches(0.03), CYAN)

    text_box(slide, Inches(2.0), Inches(1.8), Inches(9.3), Inches(1.5),
             "The Smart ATM Banking System successfully demonstrates a modern, secure, and "
             "feature-rich web-based ATM simulation. Built with Python Flask and MySQL, it "
             "offers a complete banking experience with cash withdrawal, fund transfer, bill "
             "payment, transaction history, and PIN management — all wrapped in a stunning "
             "glassmorphism dark-theme UI. The system is production-ready with robust security "
             "measures and can be extended as a SaaS platform.",
             size=14, color=LIGHT_GRAY, align=PP_ALIGN.CENTER)

    # Thank You
    text_box(slide, Inches(1.5), Inches(4.0), Inches(10.3), Inches(1.2),
             "Thank You!", size=58, color=WHITE,
             bold=True, align=PP_ALIGN.CENTER)

    text_box(slide, Inches(1.5), Inches(5.2), Inches(10.3), Inches(0.5),
             "Questions & Discussion", size=22, color=CYAN,
             bold=True, align=PP_ALIGN.CENTER)

    # Divider
    add_rect(slide, Inches(5.5), Inches(5.9), Inches(2.3), Inches(0.03), BLUE_PRIMARY)

    # Tech footer
    text_box(slide, Inches(2.5), Inches(6.1), Inches(8.3), Inches(0.35),
             "Smart ATM Banking System  •  Python Flask  •  MySQL  •  HTML/CSS/JS",
             size=12, color=MED_GRAY, align=PP_ALIGN.CENTER)

    text_box(slide, Inches(2.5), Inches(6.5), Inches(8.3), Inches(0.3),
             "April 2026", size=11, color=DIM_GRAY, align=PP_ALIGN.CENTER)

    # Bottom bar
    add_rect(slide, Inches(0), Inches(7.44), SLIDE_WIDTH, Inches(0.06), BLUE_PRIMARY)
    slide_number(slide, slide_num)


# ── Main ──────────────────────────────────────────────────────────

def main():
    prs = Presentation()
    prs.slide_width = SLIDE_WIDTH
    prs.slide_height = SLIDE_HEIGHT

    slides = [
        ("Slide  1: Title / Front Page", slide_01_title),
        ("Slide  2: Introduction & Overview", slide_03_introduction),
        ("Slide  3: Problem Statement", slide_04_problem),
        ("Slide  4: Project Objectives", slide_05_objectives),
        ("Slide  5: Technology Stack", slide_06_tech_stack),
        ("Slide  6: System Architecture", slide_07_architecture),
        ("Slide  7: Database Design", slide_08_database),
        ("Slide  8: Key Features & Services", slide_09_features),
        ("Slide  9: UI -- Login Screen", slide_10_ui_login),
        ("Slide 10: UI -- Dashboard", slide_11_ui_dashboard),
        ("Slide 11: UI -- Cash Withdrawal", slide_12_ui_withdrawal),
        ("Slide 12: UI -- Fund Transfer", slide_13_ui_transfer),
        ("Slide 13: UI -- Bill Payment", slide_14_ui_bills),
        ("Slide 14: UI -- Transaction History", slide_15_ui_transactions),
        ("Slide 15: Security & Future Scope", slide_16_future),
        ("Slide 16: Conclusion & Thank You", slide_17_thankyou),
    ]

    print("Generating Smart ATM Banking System Presentation...")
    print("=" * 55)

    for idx, (label, builder) in enumerate(slides, 1):
        print(f"  {label}")
        builder(prs, idx)

    output_path = os.path.join(
        r"c:\Users\DELL\OneDrive\Desktop\smar_atm",
        "Smart_ATM_Banking_Presentation.pptx"
    )
    prs.save(output_path)
    print("=" * 55)
    print(f"[OK] Presentation saved: {output_path}")
    print(f"   Total slides: {len(prs.slides)}")


if __name__ == '__main__':
    main()
