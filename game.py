"""Логика змейки без отрисовки и без ввода, поэтому её легко тестировать."""
import random

UP, DOWN, LEFT, RIGHT = (0, -1), (0, 1), (-1, 0), (1, 0)
OPPOSITE = {UP: DOWN, DOWN: UP, LEFT: RIGHT, RIGHT: LEFT}


class Game:
    def __init__(self, width=30, height=20, rng=None):
        if width < 5 or height < 5:
            raise ValueError("поле должно быть не меньше 5x5")
        self.width, self.height = width, height
        self.rng = rng or random.Random()
        mid = (width // 2, height // 2)
        self.snake = [mid, (mid[0] - 1, mid[1]), (mid[0] - 2, mid[1])]
        self.direction = RIGHT
        self.pending = RIGHT  # следующий ход, чтобы нельзя было развернуться за один тик
        self.score = 0
        self.over = False
        self.food = self._place_food()

    def turn(self, new_dir):
        """Поворот. Разворот на 180 градусов игнорируется."""
        if new_dir in OPPOSITE and new_dir != OPPOSITE[self.direction]:
            self.pending = new_dir

    def step(self):
        """Один шаг змейки. Возвращает True, если съела еду."""
        if self.over:
            return False
        self.direction = self.pending
        hx, hy = self.snake[0]
        dx, dy = self.direction
        head = (hx + dx, hy + dy)

        if not (0 <= head[0] < self.width and 0 <= head[1] < self.height):
            self.over = True
            return False

        ate = head == self.food
        body = self.snake if ate else self.snake[:-1]  # хвост уходит, если не съели
        if head in body:
            self.over = True
            return False

        self.snake.insert(0, head)
        if ate:
            self.score += 10
            self.food = self._place_food()
            return True
        self.snake.pop()
        return False

    def _place_food(self):
        free = [(x, y) for x in range(self.width) for y in range(self.height) if (x, y) not in self.snake]
        if not free:
            return None
        return self.rng.choice(free)

    def speed_ms(self):
        """Интервал между шагами: с ростом счёта змейка ускоряется, но не быстрее 60 мс."""
        return max(60, 150 - (self.score // 10) * 5)
