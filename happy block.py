import pygame
import sys

# ------------------ INITIAL SETUP ------------------
pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Wheel Survivor")

clock = pygame.time.Clock()

# Colors
WHITE = (255, 255, 255)
BLUE = (0, 120, 255)
RED = (200, 0, 0)
GREEN = (0, 200, 0)
BLACK = (0, 0, 0)

# Font
font = pygame.font.SysFont(None, 48)

# ------------------ GAME OBJECTS ------------------

# Player
player = pygame.Rect(50, 450, 40, 40)
player_speed = 5
velocity_y = 0
gravity = 1
jump_power = -15

# Ground
ground = pygame.Rect(0, 550, WIDTH, 50)

# Spikes (obstacles)
spikes = [
    pygame.Rect(300, 520, 40, 30),
    pygame.Rect(450, 520, 40, 30),
    pygame.Rect(600, 520, 40, 30)
]

# Finish flag
finish = pygame.Rect(820, 480, 40, 70)

# Game state
game_over = False
win = False

# ------------------ FUNCTIONS ------------------

def draw_text(text, color, x, y):
    msg = font.render(text, True, color)
    screen.blit(msg, (x, y))


def reset_game():
    global game_over, win, velocity_y
    player.x, player.y = 50, 450
    velocity_y = 0
    game_over = False
    win = False


# ------------------ GAME LOOP ------------------

running = True
while running:
    screen.fill(WHITE)

    # ---------- EVENTS ----------
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and (game_over or win):
                reset_game()

    # ---------- GAME LOGIC ----------
    if not game_over and not win:
        keys = pygame.key.get_pressed()

        # Horizontal movement
        if keys[pygame.K_LEFT]:
            player.x -= player_speed
        if keys[pygame.K_RIGHT]:
            player.x += player_speed

        # Jump
        if keys[pygame.K_SPACE] and player.bottom >= ground.top:
            velocity_y = jump_power

        # Gravity
        velocity_y += gravity
        player.y += velocity_y

        # Ground collision
        if player.colliderect(ground):
            player.bottom = ground.top
            velocity_y = 0

        # Spike collision
        for spike in spikes:
            if player.colliderect(spike):
                game_over = True

        # Win condition
        if player.colliderect(finish):
            win = True

    # ---------- DRAWING ----------
    pygame.draw.rect(screen, BLUE, player)
    pygame.draw.rect(screen, GREEN, ground)

    for spike in spikes:
        pygame.draw.rect(screen, RED, spike)

    pygame.draw.rect(screen, BLACK, finish)

    # ---------- UI ----------
    if game_over:
        draw_text("GAME OVER 💀", RED, 350, 240)
        draw_text("Press R to Restart", BLACK, 320, 300)

    if win:
        draw_text("YOU WIN 🎉", GREEN, 360, 240)
        draw_text("Press R to Restart", BLACK, 320, 300)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
sys.exit()
