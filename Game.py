import pygame
import random
import sys

pygame.init()
WIDTH, HEIGHT = 800, 600
CELL_SIZE = 20
FPS = 10

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()
font = pygame.font.SysFont('Arial', 30)

try:
    background = pygame.image.load('Background.jpg')
    background = pygame.transform.scale(background, (WIDTH, HEIGHT))
except:
    background = None

FOOD_COLOR = (255, 50, 50)
SNAKE_HEAD_COLOR = (0, 255, 0)
SNAKE_TAIL_COLOR = (0, 100, 0)

def draw_snake(snake):
    for i, segment in enumerate(snake):
        ratio = i / len(snake)
        color = (
            int(SNAKE_TAIL_COLOR[0] + ratio * (SNAKE_HEAD_COLOR[0]-SNAKE_TAIL_COLOR[0])),
            int(SNAKE_TAIL_COLOR[1] + ratio * (SNAKE_HEAD_COLOR[1]-SNAKE_TAIL_COLOR[1])),
            int(SNAKE_TAIL_COLOR[2] + ratio * (SNAKE_HEAD_COLOR[2]-SNAKE_TAIL_COLOR[2]))
        )
        pygame.draw.rect(screen, color, (*segment, CELL_SIZE, CELL_SIZE))

def draw_food(food, frame):
    size = CELL_SIZE + int(4 * abs((frame % 20) - 10) / 10)
    offset = (CELL_SIZE - size)//2
    pygame.draw.rect(screen, FOOD_COLOR, (food[0]+offset, food[1]+offset, size, size))

def show_score(score, level):
    text = font.render(f"Score: {score}  Level: {level}", True, (255, 255, 255))
    screen.blit(text, (10, 10))

snake = [(WIDTH//2, HEIGHT//2)]
dx, dy = CELL_SIZE, 0
food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
score = 0
level = 1
game_over = False
frame_count = 0

while True:
    frame_count += 1

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and dy == 0:
                dx, dy = 0, -CELL_SIZE
            elif event.key == pygame.K_DOWN and dy == 0:
                dx, dy = 0, CELL_SIZE
            elif event.key == pygame.K_LEFT and dx == 0:
                dx, dy = -CELL_SIZE, 0
            elif event.key == pygame.K_RIGHT and dx == 0:
                dx, dy = CELL_SIZE, 0
            elif event.key == pygame.K_r and game_over:
                snake = [(WIDTH//2, HEIGHT//2)]
                dx, dy = CELL_SIZE, 0
                food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
                score = 0
                level = 1
                FPS = 10
                game_over = False
                frame_count = 0

    if not game_over:
        head = (snake[-1][0] + dx, snake[-1][1] + dy)
        snake.append(head)

        if head == food:
            score += 1
            food = (random.randrange(0, WIDTH, CELL_SIZE), random.randrange(0, HEIGHT, CELL_SIZE))
            level = score // 5 + 1
            FPS = 10 + level*2
        else:
            snake.pop(0)

        if head[0] < 0 or head[0] >= WIDTH or head[1] < 0 or head[1] >= HEIGHT or head in snake[:-1]:
            game_over = True

    if background:
        screen.blit(background, (0,0))
    else:
        screen.fill((30,30,30))

    draw_snake(snake)
    draw_food(food, frame_count)
    show_score(score, level)

    if game_over:
        go_text = font.render("Game Over! Press R to Restart", True, (255, 0, 0))
        screen.blit(go_text, (WIDTH//2 - go_text.get_width()//2, HEIGHT//2))

    pygame.display.update()
    clock.tick(FPS)
