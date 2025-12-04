# tasks.py
import random
from string import ascii_lowercase
from typing import Generator, List, Any
import itertools
import math


# ================== Задание 1 ==================
def task1_generator() -> Generator[str, None, None]:
    """
    Генератор, возвращающий 1_000_000 строк из случайных символов (длина 10).
    """
    for _ in range(1_000_000):
        s = ''.join(random.choice(ascii_lowercase) for _ in range(10))
        yield s


def show_first_five() -> List[str]:
    gen = task1_generator()
    return [next(gen) for _ in range(5)]


# ================== Задание 2 ==================
def arithmetic_generator(a0: float, d: float) -> Generator[float, None, None]:
    """
    Генератор арифметической последовательности: a_n = a_{n-1} + d.
    """
    current = a0
    while True:
        yield current
        current += d


def show_first_fifty(a0: float = -0.5, d: float = 0.1) -> List[float]:
    gen = arithmetic_generator(a0, d)
    return [next(gen) for _ in range(50)]


# ================== Задание 3 ==================
def filter_cities(cities_str: str) -> List[str]:
    """
    Возвращает список, где города длиной >5 остаются, остальные заменяются на '-'.
    """
    cities = cities_str.split()
    result = map(lambda city: city if len(city) > 5 else '-', cities)
    return list(result)


# ================== Общая функция для запуска всех задач ==================
def run_all_tasks() -> dict:
    result = {}
    result['task1'] = show_first_five()
    result['task2'] = show_first_fifty()
    result['task3'] = filter_cities("Москва Сочи Берлин Париж Лондон")
    return result


if __name__ == "__main__":
    print("Задание 1 (первые 5 строк):")
    print(show_first_five())
    print("\nЗадание 2 (первые 50 значений):")
    print(show_first_fifty())
    print("\nЗадание 3 (фильтр городов):")
    print(filter_cities("Москва Сочи Берлин Париж Лондон"))