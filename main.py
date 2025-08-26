
import pygame
import random

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("The Last Signal")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Player properties
PLAYER_SIZE = 30
player_x = SCREEN_WIDTH // 2 - PLAYER_SIZE // 2
player_y = SCREEN_HEIGHT // 2 - PLAYER_SIZE // 2
player_speed = 5

# Player stats
player_health = 100
player_oxygen = 100

# Resource properties
RESOURCE_SIZE = 20
resources = []

# Enemy properties
ENEMY_SIZE = 40
enemies = []

# Game state
game_over = False

# Fonts
font = pygame.font.Font(None, 36)

# --- Placeholder Assets ---
# In a real game, these would be loaded from image/sound files.
# For now, we'll use simple shapes and text.

def draw_player(x, y):
    pygame.draw.rect(SCREEN, BLUE, (x, y, PLAYER_SIZE, PLAYER_SIZE))

def draw_resource(x, y):
    pygame.draw.circle(SCREEN, GREEN, (x + RESOURCE_SIZE // 2, y + RESOURCE_SIZE // 2), RESOURCE_SIZE // 2)

def draw_enemy(x, y):
    pygame.draw.rect(SCREEN, RED, (x, y, ENEMY_SIZE, ENEMY_SIZE))

# --- Game Functions ---

def spawn_resource():
    x = random.randint(0, SCREEN_WIDTH - RESOURCE_SIZE)
    y = random.randint(0, SCREEN_HEIGHT - RESOURCE_SIZE)
    resources.append(pygame.Rect(x, y, RESOURCE_SIZE, RESOURCE_SIZE))

def spawn_enemy():
    x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE)
    y = random.randint(0, SCREEN_HEIGHT - ENEMY_SIZE)
    enemies.append(pygame.Rect(x, y, ENEMY_SIZE, ENEMY_SIZE))

# Initial spawns
for _ in range(10):
    spawn_resource()
for _ in range(3):
    spawn_enemy()

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        # Player movement
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_x += player_speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            player_y -= player_speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            player_y += player_speed

        # Keep player on screen
        player_x = max(0, min(player_x, SCREEN_WIDTH - PLAYER_SIZE))
        player_y = max(0, min(player_y, SCREEN_HEIGHT - PLAYER_SIZE))

        # Oxygen depletion
        player_oxygen -= 0.01 # Deplete slowly
        if player_oxygen <= 0:
            player_oxygen = 0
            game_over = True

        # Collision with resources
        player_rect = pygame.Rect(player_x, player_y, PLAYER_SIZE, PLAYER_SIZE)
        for resource in resources[:]:
            if player_rect.colliderect(resource):
                resources.remove(resource)
                player_oxygen = min(100, player_oxygen + 10) # Replenish oxygen
                spawn_resource() # Spawn a new resource

        # Collision with enemies (simple damage)
        for enemy in enemies[:]:
            if player_rect.colliderect(enemy):
                player_health -= 0.1 # Take damage slowly
                if player_health <= 0:
                    player_health = 0
                    game_over = True

        # Enemy movement (simple random walk)
        for i, enemy in enumerate(enemies):
            enemy.x += random.choice([-1, 0, 1]) * 2
            enemy.y += random.choice([-1, 0, 1]) * 2
            enemy.x = max(0, min(enemy.x, SCREEN_WIDTH - ENEMY_SIZE))
            enemy.y = max(0, min(enemy.y, SCREEN_HEIGHT - ENEMY_SIZE))

    # Drawing
    SCREEN.fill(BLACK) # Background

    for resource in resources:
        draw_resource(resource.x, resource.y)
    for enemy in enemies:
        draw_enemy(enemy.x, enemy.y)
    draw_player(player_x, player_y)

    # Display stats
    health_text = font.render(f"Health: {int(player_health)}", True, WHITE)
    oxygen_text = font.render(f"Oxygen: {int(player_oxygen)}", True, WHITE)
    SCREEN.blit(health_text, (10, 10))
    SCREEN.blit(oxygen_text, (10, 50))

    if game_over:
        game_over_text = font.render("GAME OVER!", True, WHITE)
        text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        SCREEN.blit(game_over_text, text_rect)

    pygame.display.flip()

    clock.tick(60) # Cap the frame rate

pygame.quit()


