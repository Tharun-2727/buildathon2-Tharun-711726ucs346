"""
My Buildathon 2 project (Pygame)
TODO: change this line to your game's name

Run (terminal inside the project-pygame folder):
    python game.py

This boilerplate already works: a start screen, a player you move with the arrow keys,
and a game-over screen. Fill in the TODOs to turn it into YOUR game.

Game states:  "start"  ->  SPACE  ->  "playing"  ->  (your rule)  ->  "game_over"  ->  SPACE  ->  "playing"
"""
import random      # for random positions: random.randint(0, WIDTH - 40)

import pygame

# ---------- Setup ----------
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Maja Game")          # TODO: your game's name
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 36)
big_font = pygame.font.SysFont(None, 80)

# Colours (R, G, B). TODO: choose your own
BG = (24, 26, 38)
WHITE = (255, 255, 255)
PLAYER_COLOR = (80, 200, 255)
GOLD = (255, 210, 0)

PLAYER_SPEED = 7


def reset_game():
    """Set every game variable back to its starting value (start and restart)."""
    global player, score,block,bullets,ball
    player = pygame.Rect(WIDTH // 2 - 25, HEIGHT - 80, 50, 50)
    block=pygame.Rect(random.randint(0,WIDTH - 40),0,40,40)
    score = 0
    bullets=[]
    ball=pygame.Rect(random.randint(0,WIDTH - 25),0,25,25)
    
        


def draw_text(text, the_font, color, center_y):
    """Draw text centred horizontally at height center_y."""
    surface = the_font.render(text, True, color)
    screen.blit(surface, surface.get_rect(center=(WIDTH // 2, center_y)))


reset_game()
state = "start"
running = True

# ---------- Game loop ----------
while running:
    # ===== 1. EVENTS =====
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
            if state in ("start", "game_over"):
                reset_game()
                state = "playing"
        elif event.type==pygame.KEYDOWN and event.key==pygame.K_f and state=="playing":
                bullet=pygame.Rect(player.centerx - 2,player.top - 10,4,10)
                bullets.append(bullet)
        # TEMPORARY: press Q to test the game-over screen. Remove it when you add your own rule.
        if event.type == pygame.KEYDOWN and event.key == pygame.K_q and state == "playing":
            state = "game_over"

    # ===== 2. UPDATE =====
    if state == "playing":
        for bullet in bullets[:]:
            bullet.y-=8
            if bullet.bottom<0:
                bullets.remove(bullet)
            elif bullet.colliderect(block):
                bullets.remove(bullet)
                score+=1
                block.y=0
                block.x=random.randint(0,WIDTH - block.width)
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player.x -= PLAYER_SPEED
        if keys[pygame.K_RIGHT]:
            player.x += PLAYER_SPEED
        if keys[pygame.K_UP]:
            player.y -= PLAYER_SPEED
        if keys[pygame.K_DOWN]:
            player.y += PLAYER_SPEED
        player.clamp_ip(screen.get_rect())      # stay inside the window

        block.y+=5
        if player.colliderect(block):
            state="game_over"
        if block.y>HEIGHT:
            block.x=random.randint(0,WIDTH - block.width)
            block.y=0
            score+=1
            ball.y+=4
        if player.colliderect(ball):
            score+=5
            ball.x=random.randint(0,WIDTH - 25)
            ball.y=0
        if ball.y>HEIGHT:
            ball.x=random.randint(0,WIDTH - 25)
            ball.y=0

    # ===== 3. DRAW =====
    screen.fill(BG)

    if state == "start":
        draw_text("Maja Game", big_font, GOLD, 230)              # TODO: your game's name
        draw_text("Arrow keys to move,F to shoot", font, WHITE, 320)      # TODO: your instructions
        draw_text("Press SPACE to start", font, WHITE, 370)
        

    elif state == "playing":
        for bullet in bullets:
            pygame.draw.rect(screen,(255,255,0),bullet)
        pygame.draw.rect(screen, PLAYER_COLOR, player, border_radius=8)
        pygame.draw.rect(screen,GOLD,block)
        pygame.draw.ellipse(screen,(0,255,255),ball)
        screen.blit(font.render(f"Score: {score}", True, WHITE), (10, 10))
        

    else:  # game_over
        draw_text("GAME OVER", big_font, (255, 90, 90), 230)
        draw_text(f"Score: {score}", font, WHITE, 320)
        draw_text("Press SPACE to play again", font, WHITE, 370)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
