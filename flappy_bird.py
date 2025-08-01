import pygame
import sys
import random

pygame.init()

# Screen setup (rectangular, wider than tall)
WIDTH, HEIGHT = 800, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Flappy Bird - made by eswar")

# Colors
BG_COLOR = (135, 206, 235)
BIRD_COLOR = (255, 255, 0)
PIPE_COLOR = (0, 255, 0)
PIPE_BORDER_COLOR = (0, 200, 0)  # Darker green for pipe border
GROUND_HEIGHT = 80
TEXT_COLOR = (255, 255, 255)

# Bird properties 
bird_radius = 12
flap_strength = -7
gravity = 0.3
pipe_width = 70
pipe_gap = 140  # Adjusted gap for rectangular screen
pipe_speed = 4  # Slightly faster for bigger screen

font = pygame.font.SysFont(None, 50)

def create_pipe(x_pos):
    height = random.randint(50, HEIGHT - GROUND_HEIGHT - pipe_gap - 50)
    top_pipe = pygame.Rect(x_pos, 0, pipe_width, height)
    bottom_pipe = pygame.Rect(x_pos, height + pipe_gap, pipe_width, HEIGHT - GROUND_HEIGHT - (height + pipe_gap))
    return {"top": top_pipe, "bottom": bottom_pipe, "passed": False}

def reset_game():
    global bird_x, bird_y, bird_velocity, pipes, score, game_over
    bird_x = 100
    bird_y = HEIGHT // 2
    bird_velocity = 0
    pipes = []
    for i in range(4): 
        pipe = create_pipe(WIDTH + i * 250)
        pipes.append(pipe)
    score = 0
    game_over = False

def show_home_page():
    screen.fill(BG_COLOR)
    title_text = font.render("Flappy Bird", True, TEXT_COLOR)
    start_text = font.render("Press any key to start", True, TEXT_COLOR)
    
    # Position the title and start text
    title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 50))
    start_rect = start_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 50))
    
    screen.blit(title_text, title_rect)
    screen.blit(start_text, start_rect)
    pygame.display.flip()

# Initialize game variables
reset_game()
show_home = True

run = True
clock = pygame.time.Clock()
game_over = False

while run:
    clock.tick(60)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False

        if event.type == pygame.KEYDOWN:
            if show_home:
                show_home = False  # Start the game
            elif not game_over:
                if event.key == pygame.K_f:
                    bird_velocity = flap_strength
            else:
                if event.key == pygame.K_SPACE:
                    reset_game()
                    game_over = False
                    show_home = True  # Return to home page

    if not show_home:
        if not game_over:
            bird_velocity += gravity
            bird_y += bird_velocity

            # Bird rect for collision
            bird_rect = pygame.Rect(bird_x - bird_radius, bird_y - bird_radius, bird_radius*2, bird_radius*2)

            # Move pipes and check collisions
            remove_pipes = []
            for pipe in pipes:
                pipe["top"].x -= pipe_speed
                pipe["bottom"].x -= pipe_speed

                if bird_rect.colliderect(pipe["top"]) or bird_rect.colliderect(pipe["bottom"]):
                    game_over = True

                if pipe["top"].right < 0:
                    remove_pipes.append(pipe)

                # Increase score when bird passes pipe
                if pipe["top"].right < bird_x and not pipe["passed"]:
                    score += 1
                    pipe["passed"] = True

            for pipe in remove_pipes:
                pipes.remove(pipe)
                new_x = pipes[-1]["top"].x + 250 if pipes else WIDTH
                new_pipe = create_pipe(new_x)
                pipes.append(new_pipe)

            if bird_y + bird_radius > HEIGHT - GROUND_HEIGHT or bird_y - bird_radius < 0:
                game_over = True

        # Drawing
        screen.fill(BG_COLOR)

        for pipe in pipes:
            # Draw pipe with border
            pygame.draw.rect(screen, PIPE_COLOR, pipe["top"])
            pygame.draw.rect(screen, PIPE_COLOR, pipe["bottom"])
            pygame.draw.rect(screen, PIPE_BORDER_COLOR, pipe["top"], 5)  # Pipe border
            pygame.draw.rect(screen, PIPE_BORDER_COLOR, pipe["bottom"], 5)  # Pipe border

        pygame.draw.rect(screen, (150, 75, 0), (0, HEIGHT - GROUND_HEIGHT, WIDTH, GROUND_HEIGHT))

        pygame.draw.circle(screen, BIRD_COLOR, (bird_x, int(bird_y)), bird_radius)

        score_text = font.render(str(score), True, TEXT_COLOR)
        screen.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 50))

        if game_over:
            over_text = font.render("Game Over! Press space to Retry", True, TEXT_COLOR)
            over_rect = over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            screen.blit(over_text, over_rect)

        pygame.display.flip()
    
    else:  # Show home page
        show_home_page()

pygame.quit()
sys.exit()
