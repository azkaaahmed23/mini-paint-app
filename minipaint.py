import pygame
import sys
import random

# -------------------------------
# Configuration / Global Settings
# -------------------------------
WIDTH, HEIGHT = 800, 600
BG_COLOR = (30, 30, 30)       # background color
DEFAULT_COLOR = (0, 255, 0)   # default brush color
FPS = 60                      # frames per second (game speed)

# -------------------------------
# Initialize Pygame
# -------------------------------
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Mini Paint App 🎨")
clock = pygame.time.Clock()

# -------------------------------
# Variables
# -------------------------------
radius = 10           # starting brush size
color = DEFAULT_COLOR # current brush color


# -------------------------------
# Functions
# -------------------------------

def handle_events():
    """Process keyboard and quit events. Returns updated color, radius, and reset flag."""
    global color, radius

    for event in pygame.event.get():
        # Close the window
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Keyboard controls
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:       # increase brush size
                radius += 2
            elif event.key == pygame.K_DOWN:   # decrease brush size
                radius = max(2, radius - 2)

            # Color shortcuts
            elif event.key == pygame.K_r: color = (255, 0, 0)
            elif event.key == pygame.K_g: color = (0, 255, 0)
            elif event.key == pygame.K_b: color = (0, 0, 255)
            elif event.key == pygame.K_y: color = (255, 255, 0)
            elif event.key == pygame.K_w: color = (255, 255, 255)

            # Eraser (draw with background color)
            elif event.key == pygame.K_e:
                color = BG_COLOR

            # Clear canvas
            elif event.key == pygame.K_c:
                screen.fill(BG_COLOR)

            # Random color
            elif event.key == pygame.K_SPACE:
                color = (random.randint(0, 255),
                         random.randint(0, 255),
                         random.randint(0, 255))

            # Save drawing
            elif event.key == pygame.K_s:
                pygame.image.save(screen, "drawing.png")
                print("Saved drawing as drawing.png")


def draw():
    """Draw on the canvas if the mouse is pressed."""
    mouse_pos = pygame.mouse.get_pos()
    mouse_pressed = pygame.mouse.get_pressed()

    if mouse_pressed[0]:  # left click = draw
        pygame.draw.circle(screen, color, mouse_pos, radius)


def update_display():
    """Refresh the screen and window title."""
    pygame.display.set_caption(f"Mini Paint 🎨 | Brush Size: {radius} | Color: {color}")
    pygame.display.flip()


# -------------------------------
# Main Game Loop
# -------------------------------
def main():
    screen.fill(BG_COLOR)  # fill background once at start

    while True:
        handle_events()
        draw()
        update_display()
        clock.tick(FPS)


if __name__ == "__main__":
    main()
