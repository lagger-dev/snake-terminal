"""Таблица рекордов в JSON-файле."""
import json
from pathlib import Path

DEFAULT = Path.home() / ".snake_scores.json"
KEEP = 5


def load(path=DEFAULT):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
        return [int(x) for x in data][:KEEP]
    except (OSError, ValueError, TypeError):
        return []


def add(score, path=DEFAULT):
    """Добавляет результат. Возвращает таблицу и место (1..KEEP) или None, если не попал."""
    scores = sorted(load(path) + [score], reverse=True)[:KEEP]
    try:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(scores, f)
    except OSError:
        pass
    place = scores.index(score) + 1 if score in scores else None
    return scores, place
