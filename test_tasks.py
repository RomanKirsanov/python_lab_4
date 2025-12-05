# test_tasks.py
import pytest
import tasks


def test_task1_generator_length():
    gen = tasks.task1_generator()
    for _ in range(10):
        s = next(gen)
        assert len(s) == 10
        assert s.isalpha() and s.islower()


def test_task2_generator():
    gen = tasks.arithmetic_generator(0, 1)
    assert next(gen) == 0
    assert next(gen) == 1
    assert next(gen) == 2


def test_filter_cities():
    result = tasks.filter_cities("Москва Сочи Берлин Париж Лондон")
    assert result == ['Москва', '-', 'Берлин', '-', 'Лондон']


def test_show_first_five():
    result = tasks.show_first_five()
    assert len(result) == 5
    for s in result:
        assert len(s) == 10


def test_show_first_fifty():
    result = tasks.show_first_fifty(0, 1)
    assert len(result) == 50
    assert result[0] == 0

    assert result[49] == 49
