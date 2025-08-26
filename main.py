
import pygame
import random
from config import *

# Initialize Pygame
pygame.init()

# Screen setup
SCREEN = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption(CAPTION)

# Fonts
font = pygame.font.Font(None, 36)

class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([PLAYER_SIZE, PLAYER_SIZE])
        self.image.fill(BLUE)
        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2)
        self.health = INITIAL_HEALTH
        self.oxygen = INITIAL_OXYGEN

    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.rect.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.rect.x += PLAYER_SPEED
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.rect.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.rect.y += PLAYER_SPEED

        # Keep player on screen
        self.rect.x = max(0, min(self.rect.x, SCREEN_WIDTH - PLAYER_SIZE))
        self.rect.y = max(0, min(self.rect.y, SCREEN_HEIGHT - PLAYER_SIZE))

        # Oxygen depletion
        self.oxygen -= OXYGEN_DEPLETION_RATE
        if self.oxygen <= 0:
            self.oxygen = 0
            return True # Indicate game over
        return False

    def draw(self, screen):
        screen.blit(self.image, self.rect)

class Resource(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([RESOURCE_SIZE, RESOURCE_SIZE])
        self.image.fill(GREEN)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, SCREEN_WIDTH - RESOURCE_SIZE)
        self.rect.y = random.randint(0, SCREEN_HEIGHT - RESOURCE_SIZE)

    def draw(self, screen):
        screen.blit(self.image, self.rect)

class Enemy(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface([ENEMY_SIZE, ENEMY_SIZE])
        self.image.fill(RED)
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(0, SCREEN_WIDTH - ENEMY_SIZE)
        self.rect.y = random.randint(0, SCREEN_HEIGHT - ENEMY_SIZE)

    def update(self):
        # Simple random walk
        self.rect.x += random.choice([-1, 0, 1]) * ENEMY_MOVE_SPEED
        self.rect.y += random.choice([-1, 0, 1]) * ENEMY_MOVE_SPEED

        # Keep enemy on screen
        self.rect.x = max(0, min(self.rect.x, SCREEN_WIDTH - ENEMY_SIZE))
        self.rect.y = max(0, min(self.rect.y, SCREEN_HEIGHT - ENEMY_SIZE))

    def draw(self, screen):
        screen.blit(self.image, self.rect)

# Game setup
player = Player()
all_sprites = pygame.sprite.Group()
all_sprites.add(player)

resources = pygame.sprite.Group()
for _ in range(INITIAL_RESOURCES):
    resource = Resource()
    resources.add(resource)
    all_sprites.add(resource)

enemies = pygame.sprite.Group()
for _ in range(INITIAL_ENEMIES):
    enemy = Enemy()
    enemies.add(enemy)
    all_sprites.add(enemy)

# Game state
game_over = False

# Game loop
running = True
clock = pygame.time.Clock()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not game_over:
        # Update player
        game_over = player.update()

        # Update enemies
        enemies.update()

        # Collision with resources
        collected_resources = pygame.sprite.spritecollide(player, resources, True)
        for resource in collected_resources:
            player.oxygen = min(100, player.oxygen + RESOURCE_OXYGEN_REPLENISH)
            new_resource = Resource()
            resources.add(new_resource)
            all_sprites.add(new_resource)

        # Collision with enemies
        hit_enemies = pygame.sprite.spritecollide(player, enemies, False)
        for enemy in hit_enemies:
            player.health -= ENEMY_DAMAGE
            if player.health <= 0:
                player.health = 0
                game_over = True

    # Drawing
    SCREEN.fill(BLACK) # Background

    all_sprites.draw(SCREEN)

    # Display stats
    health_text = font.render(f"Health: {int(player.health)}", True, WHITE)
    oxygen_text = font.render(f"Oxygen: {int(player.oxygen)}", True, WHITE)
    SCREEN.blit(health_text, (10, 10))
    SCREEN.blit(oxygen_text, (10, 50))

    if game_over:
        game_over_text = font.render("GAME OVER!", True, WHITE)
        text_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        SCREEN.blit(game_over_text, text_rect)

    pygame.display.flip()

    clock.tick(FPS) # Cap the frame rate

pygame.quit()


