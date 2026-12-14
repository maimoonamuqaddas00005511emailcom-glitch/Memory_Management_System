
# ==============================================
# MEMORY MANAGEMENT SYSTEM
# DESIGN AND THEME FILE
# ==============================================

# Main Background Colors
BACKGROUND = "#F5F3E8"
HEADER = "#365D47"
CARD = "#FFFFFF"
CARD_BORDER = "#D7DFD6"

# Button Colors
PRIMARY = "#365D47"
SECONDARY = "#578B70"
SUCCESS = "#4F805F"
DANGER = "#A64B43"
WARNING = "#C18A48"

# Text Colors
WHITE = "#2E2D2D"
DARK = "#263B30"
HEADING_COLOR = "#263B30"
LIGHT_TEXT = "#365D47"
MUTED = "#578B70"

# Memory Visualization Colors
MEMORY_USED = "#365D47"
MEMORY_FREE = "#DCE8DD"

# Input Colors
INPUT_BG = "#FFFFFF"
INPUT_BORDER = "#B8CBB9"

# Fonts
MAIN_FONT = ("Arial", 10)
HEADING_FONT = ("Arial", 21, "bold")
SUBHEADING_FONT = ("Arial", 12, "bold")
CARD_FONT = ("Arial", 20, "bold")

# Window Settings
WINDOW_TITLE = "Memory Management System"
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 750


# ==============================================
# CONFIGURE TABLE STYLE
# ==============================================

def configure_table_style(style):

    style.theme_use("clam")

    style.configure(
        "Treeview",
        background=CARD,
        foreground=DARK,
        fieldbackground=CARD,
        rowheight=35,
        font=("Arial", 10),
        borderwidth=0
    )

    style.configure(
        "Treeview.Heading",
        background="#DCE8DD",
        foreground=DARK,
        font=("Arial", 10, "bold"),
        padding=10
    )

    style.map(
        "Treeview",
        background=[("selected", "#578B70")],
        foreground=[("selected", WHITE)]
    )


# ==============================================
# CONFIGURE PROGRESS BAR
# ==============================================

def configure_progress_style(style):

    style.configure(
        "Memory.Horizontal.TProgressbar",
        troughcolor=CARD_BORDER,
        background=PRIMARY,
        thickness=13,
        borderwidth=0
    )
