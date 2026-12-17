"""Считает средний балл студентов по данным из CSV-файла."""
import csv
from pathlib import Path


def average(scores):
    """Среднее арифметическое непустого списка оценок."""
    if not scores:
        raise ValueError("список оценок пуст")
    return sum(scores) / len(scores)


def read_grades(path):
    """Возвращает словарь {студент: [оценки]}."""
    with open(path, encoding="utf-8", newline="") as file:
        rows = csv.reader(file)
        next(rows)  # заголовок
        return {row[0]: [int(x) for x in row[1:]] for row in rows}


if __name__ == "__main__":
    data = read_grades(Path(__file__).with_name("grades.csv"))
    for name, scores in data.items():
        print(f"{name}: {average(scores):.2f}")
