"""
Tamrin 3: Snake Game dar terminal
Controls: W/A/S/D ya arrow keys, Q baraye khoroj.
"""
import os
import random
import time
import sys

WIDTH, HEIGHT = 24, 12
TICK = 0.16


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def read_key():
    if os.name == "nt":
        import msvcrt
        if not msvcrt.kbhit():
            return ""
        key = msvcrt.getwch()
        if key in ("\x00", "\xe0"):
            key = msvcrt.getwch()
            return {"H": "UP", "P": "DOWN", "K": "LEFT", "M": "RIGHT"}.get(key, "")
        return key.lower()
    else:
        import select
        import termios
        import tty
        fd = sys.stdin.fileno()
        old = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            ready, _, _ = select.select([sys.stdin], [], [], 0)
            if not ready:
                return ""
            key = sys.stdin.read(1).lower()
            if key == "\x1b":
                sys.stdin.read(1)
                code = sys.stdin.read(1)
                return {"A": "UP", "B": "DOWN", "C": "RIGHT", "D": "LEFT"}.get(code, "")
            return key
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old)


def place_food(snake):
    while True:
        food = (random.randint(1, WIDTH - 2), random.randint(1, HEIGHT - 2))
        if food not in snake:
            return food


def draw(snake, food, score):
    board = [[" " for _ in range(WIDTH)] for _ in range(HEIGHT)]
    for x in range(WIDTH):
        board[0][x] = board[HEIGHT - 1][x] = "#"
    for y in range(HEIGHT):
        board[y][0] = board[y][WIDTH - 1] = "#"
    fx, fy = food
    board[fy][fx] = "*"
    for index, (x, y) in enumerate(snake):
        board[y][x] = "@" if index == 0 else "o"
    clear()
    print(f"Snake | Score: {score} | Food: * | Controls: WASD/Arrow | Q: Quit")
    print("\n".join("".join(row) for row in board))


def main():
    print("Snake Game - terminal")
    input("Baraye shoroo Enter bezanid...")
    snake = [(WIDTH // 2, HEIGHT // 2), (WIDTH // 2 - 1, HEIGHT // 2)]
    direction = (1, 0)
    food = place_food(snake)
    score = 0
    directions = {
        "w": (0, -1), "UP": (0, -1),
        "s": (0, 1), "DOWN": (0, 1),
        "a": (-1, 0), "LEFT": (-1, 0),
        "d": (1, 0), "RIGHT": (1, 0),
    }
    while True:
        draw(snake, food, score)
        key = read_key()
        if key == "q":
            print("Bazi motavaqef shod.")
            return
        new_direction = directions.get(key)
        if new_direction and new_direction != (-direction[0], -direction[1]):
            direction = new_direction

        head_x, head_y = snake[0]
        new_head = (head_x + direction[0], head_y + direction[1])
        if (new_head[0] <= 0 or new_head[0] >= WIDTH - 1 or
                new_head[1] <= 0 or new_head[1] >= HEIGHT - 1):
            break

        eating = new_head == food
        body_to_check = snake if eating else snake[:-1]
        if new_head in body_to_check:
            break

        snake.insert(0, new_head)
        if eating:
            score += 10
            food = place_food(snake)
        else:
            snake.pop()
        time.sleep(max(0.06, TICK - score * 0.002))

    draw(snake, food, score)
    print(f"Game Over! Score: {score}")
    input("Baraye bastan Enter bezanid...")


if __name__ == "__main__":
    main()
