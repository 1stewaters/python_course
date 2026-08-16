import shutil

# ============================================================
# settings.py — GLOBAL COURSE SETTINGS (Left aligned)
# ============================================================

# ------------------------------------------------------------
# COLOR THEME — SOFT PASTEL (Theme D)
# ------------------------------------------------------------
RESET   = "\033[0m"
RED     = "\033[91m"   # light red
GREEN   = "\033[92m"   # light green
YELLOW  = "\033[93m"   # light yellow
BLUE    = "\033[94m"   # light blue
MAGENTA = "\033[95m"   # light magenta
CYAN    = "\033[96m"   # light cyan
WHITE   = "\033[97m"   # bright white

# ------------------------------------------------------------
# TERMINAL WIDTH UTILITY (kept for future use)
# ------------------------------------------------------------
def get_term_width(default=80):
    try:
        return shutil.get_terminal_size().columns
    except Exception:
        return default

# ------------------------------------------------------------
# FORMATTING HELPERS (kept but not used for automatic centering)
# ------------------------------------------------------------
def center(text, width=None):
    if width is None:
        width = get_term_width()
    padding = max((width - len(text)) // 2, 0)
    return " " * padding + text

def right(text, width=None):
    if width is None:
        width = get_term_width()
    padding = max(width - len(text), 0)
    return " " * padding + text

def center_block(lines, width=None):
    if width is None:
        width = get_term_width()
    block_width = max(len(line) for line in lines) if lines else 0
    left = max((width - block_width) // 2, 0)
    return [(" " * left) + line for line in lines]

# ------------------------------------------------------------
# DIFFICULTY LEVELS
# ------------------------------------------------------------
DIFFICULTY_LEVELS = {
    "1": "easy",
    "2": "medium",
    "3": "hard",
    "4": "mixed"
}

# ------------------------------------------------------------
# EXERCISE MODES
# ------------------------------------------------------------
EXERCISE_MODES = {
    "1": "quick",
    "2": "full",
    "3": "challenge",
    "4": "skip"
}

# ------------------------------------------------------------
# SHARED MENUS
# ------------------------------------------------------------
SKIP_MENU = [
    "1) Return to exercise menu",
    "2) Return to main menu"
]

POST_EXERCISE_MENU = [
    "1) Continue practicing (same difficulty + same mode)",
    "2) Change mode/difficulty",
    "3) Restart exercises",
    "4) Return to main menu"
]

# ------------------------------------------------------------
# SHARED SANDBOX EXECUTION (safe print() capture)
# ------------------------------------------------------------
def run_student_code(code):
    import traceback
    output_capture = []

    def fake_print(*args, **kwargs):
        output_capture.append(" ".join(str(a) for a in args))

    sandbox = {"print": fake_print}

    try:
        exec(code, sandbox)
        return output_capture, None
    except Exception:
        return None, traceback.format_exc()

# ------------------------------------------------------------
# GLOBAL UTILITY: colored output helpers (LEFT aligned)
# ------------------------------------------------------------
def header(text):
    print(CYAN + text + RESET)

def subheader(text):
    print(BLUE + text + RESET)

def success(text):
    print(GREEN + text + RESET)

def error(text):
    print(RED + text + RESET)

def prompt(text):
    print(YELLOW + text + RESET)

def example(text):
    print(MAGENTA + text + RESET)

# ------------------------------------------------------------
# FUTURE GLOBAL SETTINGS (reserved)
# ------------------------------------------------------------
# SOUND_EFFECTS = {}
# ACHIEVEMENTS = {}
# PROGRESS_TRACKING = {}
# GLOBAL_EXERCISE_BANK = {}
# GLOBAL_LESSON_METADATA = {}
