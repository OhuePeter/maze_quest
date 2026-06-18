# settings.py

from pathlib import Path

# =========================
# DISPLAY
# =========================

WIDTH = 1280
HEIGHT = 720
FPS = 60

TITLE = "NeuroMaze"

# =========================
# COLORS
# =========================

BACKGROUND = (10, 14, 25)
PANEL = (18, 28, 45)

NEON_BLUE = (0, 220, 255)
NEON_GREEN = (0, 255, 180)

WHITE = (240, 245, 255)
LIGHT_GREY = (180, 190, 210)

WALL_COLOR = (45, 65, 100)
PLAYER_COLOR = (0, 255, 180)

# =========================
# PATHS
# =========================

BASE_DIR = Path(__file__).parent

ASSETS_DIR = BASE_DIR / "assets"
LEVEL_DIR = BASE_DIR / "levels"

FONT_NAME = "arial"

# =========================
# GAMEPLAY
# =========================

TILE_SIZE = 40

PLAYER_SPEED = 240

WALL_HIT_PENALTY = 1