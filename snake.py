"""snake-terminal: змейка в терминале. Запуск: python snake.py"""
import curses
import time

import game as g
import scores

KEYS = {
    curses.KEY_UP: g.UP, ord("w"): g.UP, ord("W"): g.UP,
    curses.KEY_DOWN: g.DOWN, ord("s"): g.DOWN, ord("S"): g.DOWN,
    curses.KEY_LEFT: g.LEFT, ord("a"): g.LEFT, ord("A"): g.LEFT,
    curses.KEY_RIGHT: g.RIGHT, ord("d"): g.RIGHT, ord("D"): g.RIGHT,
}


def draw(screen, game, best):
    screen.erase()
    for x, y in game.snake:
        screen.addstr(y + 1, x * 2, "██")
    if game.food:
        fx, fy = game.food
        screen.addstr(fy + 1, fx * 2, "◆◆")
    screen.addstr(0, 0, f"Счёт: {game.score}   Рекорд: {best}   Выход: q")


def game_over_screen(screen, score, board):
    screen.erase()
    lines = ["Игра окончена", f"Счёт: {score}", ""]
    lines.append("Таблица рекордов:")
    for i, s in enumerate(board, 1):
        lines.append(f"  {i}. {s}")
    lines += ["", "R — сыграть ещё, Q — выход"]
    for i, line in enumerate(lines):
        screen.addstr(i + 1, 2, line)
    screen.refresh()
    while True:
        key = screen.getch()
        if key in (ord("r"), ord("R")):
            return True
        if key in (ord("q"), ord("Q"), 27):
            return False


def play(screen):
    curses.curs_set(0)
    screen.nodelay(True)
    screen.keypad(True)
    board = scores.load()
    while True:
        h = max(12, curses.LINES - 3)
        w = max(15, curses.COLS // 2 - 2)
        game = g.Game(width=min(w, 40), height=min(h, 25))
        best = board[0] if board else 0
        last = time.monotonic()
        while not game.over:
            key = screen.getch()
            if key in (ord("q"), ord("Q")):
                return
            if key in KEYS:
                game.turn(KEYS[key])
            now = time.monotonic()
            if (now - last) * 1000 >= game.speed_ms():
                game.step()
                last = now
            draw(screen, game, max(best, game.score))
            screen.refresh()
            time.sleep(0.01)
        board, _ = scores.add(game.score)
        if not game_over_screen(screen, game.score, board):
            return


def main():
    curses.wrapper(play)


if __name__ == "__main__":
    main()
