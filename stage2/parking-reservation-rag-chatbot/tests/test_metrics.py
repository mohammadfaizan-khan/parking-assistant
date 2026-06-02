from app.evaluation.metrics import (
    calculate_recall,
    calculate_precision
)


def test_recall():

    recall = calculate_recall(9, 10)

    assert recall == 0.9


def test_precision():

    precision = calculate_precision(3, 4)

    assert precision == 0.75