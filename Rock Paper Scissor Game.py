import pygame
import random
import time
import pathlib

# Assets folder
assets_dir = pathlib.Path("assets")

pygame.init()

# Set up the game window
width, height = 1000, 600
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Rock, Paper, Scissors")

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)

# Fonts
font = pygame.font.SysFont(None, 40)
large_font = pygame.font.SysFont(None, 60)

# Load images
rock_img = pygame.image.load(assets_dir / "rock.png").convert_alpha()
paper_img = pygame.image.load(assets_dir / "paper.png").convert_alpha()
scissors_img = pygame.image.load(assets_dir / "scissors.png").convert_alpha()

# Scale images
img_size = (300, 300)
rock_img = pygame.transform.scale(rock_img, img_size)
paper_img = pygame.transform.scale(paper_img, img_size)
scissors_img = pygame.transform.scale(scissors_img, img_size)

def draw_text(text, font, color, x, y):
    img = font.render(text, True, color)
    text_rect = img.get_rect(center=(x, y))
    window.blit(img, text_rect)

def draw_button(text, x, y, w, h, inactive_color, active_color):
    mouse = pygame.mouse.get_pos()
    if x + w > mouse[0] > x and y + h > mouse[1] > y:
        pygame.draw.rect(window, active_color, (x, y, w, h))
    else:
        pygame.draw.rect(window, inactive_color, (x, y, w, h))

    text_surf = font.render(text, True, BLACK)
    text_rect = text_surf.get_rect(center=(x + w / 2, y + h / 2))
    window.blit(text_surf, text_rect)

    return x + w > mouse[0] > x and y + h > mouse[1] > y

def game_loop():
    player_choice = None
    computer_choice = None
    result = None
    player_score = 0
    computer_score = 0
    round_in_progress = False

    animation_images = [rock_img, paper_img, scissors_img]
    animation_index = 0
    last_animation_time = time.time()

    click_handled = False
    running = True

    while running:
        current_time = time.time()
        mouse_clicked = False

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_clicked = True

        window.fill(WHITE)

        # Draw buttons and handle choices
        if not round_in_progress:
            # Animate the images in the center
            if current_time - last_animation_time >= 1:
                animation_index = (animation_index + 1) % 3
                last_animation_time = current_time

            animation_rect = animation_images[animation_index].get_rect(center=(width // 2, height // 2.5))
            window.blit(animation_images[animation_index], animation_rect)

            rock_hover = draw_button("Rock", 50, 450, 200, 100, RED, (255, 100, 100))
            paper_hover = draw_button("Paper", 300, 450, 200, 100, GREEN, (100, 255, 100))
            scissors_hover = draw_button("Scissors", 550, 450, 200, 100, BLUE, (100, 100, 255))

            if mouse_clicked and not click_handled:
                if rock_hover:
                    player_choice = "rock"
                    round_in_progress = True
                elif paper_hover:
                    player_choice = "paper"
                    round_in_progress = True
                elif scissors_hover:
                    player_choice = "scissors"
                    round_in_progress = True

                if round_in_progress:
                    computer_choice = random.choice(["rock", "paper", "scissors"])
                    click_handled = True

                    if player_choice == computer_choice:
                        result = "It's a Tie"
                    elif (player_choice == "rock" and computer_choice == "scissors") or \
                         (player_choice == "paper" and computer_choice == "rock") or \
                         (player_choice == "scissors" and computer_choice == "paper"):
                        result = "You Win!!"
                        player_score += 10
                    else:
                        result = "Computer Wins!!"
                        computer_score += 10

        # Display choices and results
        if round_in_progress:
            # Player choice
            player_img = rock_img if player_choice == "rock" else paper_img if player_choice == "paper" else scissors_img
            player_rect = player_img.get_rect(center=(200, height // 2))
            window.blit(player_img, player_rect)

            # Computer choice
            computer_img = rock_img if computer_choice == "rock" else paper_img if computer_choice == "paper" else scissors_img
            computer_rect = computer_img.get_rect(center=(width - 200, height // 2))
            window.blit(computer_img, computer_rect)

            draw_text(result, large_font, BLACK, width // 2, 100)

            # Draw next round button
            next_round_hover = draw_button("Next Round", 300, 500, 200, 70, (200, 200, 200), (150, 150, 150))
            if next_round_hover and mouse_clicked and not click_handled:
                player_choice = None
                computer_choice = None
                result = None
                round_in_progress = False
                click_handled = True

        # Display scores
        draw_text(f'Player: {player_score}', font, BLACK, 100, 50)
        draw_text(f'Computer: {computer_score}', font, BLACK, width - 120, 50)

        # Back to menu button
        back_hover = draw_button("Back to Menu", 800, 500, 180, 70, (200, 200, 200), (150, 150, 150))
        if back_hover and mouse_clicked and not click_handled:
            return  # Exit to menu

        pygame.display.update()

        if not mouse_clicked:
            click_handled = False

def main_menu():
    menu_running = True
    while menu_running:
        window.fill(WHITE)

        draw_text("Rock Paper Scissors", large_font, BLACK, width // 2, 150)

        play_hover = draw_button("Play", 400, 250, 200, 80, GREEN, (100, 255, 100))
        quit_hover = draw_button("Quit", 400, 350, 200, 80, RED, (255, 100, 100))

        mouse_clicked = False
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                mouse_clicked = True

        if mouse_clicked:
            if play_hover:
                game_loop()   # Go to game
            elif quit_hover:
                pygame.quit()
                return
            else:
                pygame.display.update()

# Start with menu
main_menu()
