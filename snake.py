import random
import pygame

# 初期化
pygame.init()

# 画面サイズ
WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Snake Game")
clock = pygame.time.Clock()

# 色
BLACK = (0, 0, 0)
GREEN = (0, 255, 0)
RED = (255, 0, 0)

# スネーク設定
SNAKE_BLOCK = 10
SNAKE_SPEED = 15

font = pygame.font.SysFont(None, 35)


def draw_snake(block: int, snake_list: list[list[float]]) -> None:
    for x_pos, y_pos in snake_list:
        pygame.draw.rect(screen, GREEN, [x_pos, y_pos, block, block])


def show_score(score: int) -> None:
    value = font.render(f"Score: {score}", True, RED)
    screen.blit(value, [0, 0])


def random_food_position() -> tuple[float, float]:
    food_x = round(random.randrange(0, WIDTH - SNAKE_BLOCK) / 10.0) * 10
    food_y = round(random.randrange(0, HEIGHT - SNAKE_BLOCK) / 10.0) * 10
    return food_x, food_y


def game_loop() -> None:
    while True:
        game_over = False
        game_close = False

        x_pos = WIDTH / 2
        y_pos = HEIGHT / 2
        x_change = 0
        y_change = 0

        snake_list: list[list[float]] = []
        snake_length = 1

        food_x, food_y = random_food_position()

        while not game_over:
            while game_close:
                screen.fill(BLACK)
                msg = font.render("Game Over - Q quit / C play again", True, RED)
                screen.blit(msg, [WIDTH / 6, HEIGHT / 3])
                show_score(snake_length - 1)
                pygame.display.update()

                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        return
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_q:
                            pygame.quit()
                            return
                        if event.key == pygame.K_c:
                            game_close = False
                            game_over = True

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    return

                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_LEFT:
                        x_change = -SNAKE_BLOCK
                        y_change = 0
                    elif event.key == pygame.K_RIGHT:
                        x_change = SNAKE_BLOCK
                        y_change = 0
                    elif event.key == pygame.K_UP:
                        y_change = -SNAKE_BLOCK
                        x_change = 0
                    elif event.key == pygame.K_DOWN:
                        y_change = SNAKE_BLOCK
                        x_change = 0

            if x_pos >= WIDTH or x_pos < 0 or y_pos >= HEIGHT or y_pos < 0:
                game_close = True

            x_pos += x_change
            y_pos += y_change

            screen.fill(BLACK)
            pygame.draw.rect(screen, RED, [food_x, food_y, SNAKE_BLOCK, SNAKE_BLOCK])

            snake_head = [x_pos, y_pos]
            snake_list.append(snake_head)

            if len(snake_list) > snake_length:
                del snake_list[0]

            for block in snake_list[:-1]:
                if block == snake_head:
                    game_close = True

            draw_snake(SNAKE_BLOCK, snake_list)
            show_score(snake_length - 1)
            pygame.display.update()

            if x_pos == food_x and y_pos == food_y:
                food_x, food_y = random_food_position()
                snake_length += 1

            clock.tick(SNAKE_SPEED)


if __name__ == "__main__":
    game_loop()
