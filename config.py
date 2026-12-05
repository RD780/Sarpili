# Fișier central de configurare (dimensiuni, viteze, culori, stări și direcții)

# --- DIMENSIUNI GRID ȘI FEREASTRĂ ---
CELL_SIZE = 30          # Dimensiunea unei celule din grid (în pixeli)
GRID_COLS = 20          # Numărul de coloane ale tablei
GRID_ROWS = 20          # Numărul de rânduri ale tablei
HUD_HEIGHT = 60         # Înălțimea barei de scor/stare din partea de sus (în pixeli)

# Dimensiunile totale ale ferestrei, calculate automat din grid + HUD
WINDOW_WIDTH = GRID_COLS * CELL_SIZE
WINDOW_HEIGHT = GRID_ROWS * CELL_SIZE + HUD_HEIGHT

# --- VITEZĂ ȘI PERFORMANȚĂ ---
FPS = 60                # Cadre pe secundă pentru randare și procesarea tastelor
SNAKE_STEP_MS = 150     # Intervalul în milisecunde între pașii șarpelui

# --- CULORI (RGB / RGBA) ---
HUD_BG_COLOR = (20, 24, 33)        # Fundalul barei de HUD
HUD_BORDER_COLOR = (50, 60, 80)    # Linia de separare dintre HUD și tablă
GRID_COLOR_1 = (28, 33, 45)        # Prima nuanță pentru pătrățelele tablei
GRID_COLOR_2 = (34, 40, 54)        # A doua nuanță pentru efectul de tablă de șah
SNAKE_HEAD_COLOR = (74, 222, 128)  # Culoarea capului șarpelui
SNAKE_BODY_COLOR = (34, 197, 94)   # Culoarea segmentelor din corpul șarpelui
APPLE_COLOR = (239, 68, 68)        # Culoarea mărului
TEXT_COLOR = (241, 245, 249)       # Culoarea textului din HUD și overlay-uri
OVERLAY_COLOR = (10, 12, 18, 175)  # Fundal semi-transparent (RGBA) pentru ecranele de stare

# --- STĂRI ALE JOCULUI ---
STATE_MENU = "menu"
STATE_PLAYING = "playing"
STATE_PAUSED = "paused"
STATE_GAME_OVER = "game_over"

# --- DIRECȚII ---
# Vectori (dx, dy) adaptați axelor Pygame (originea (0, 0) este în colțul stânga-sus)
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)