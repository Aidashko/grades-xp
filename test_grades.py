import pytest
from grades import calculate_average


def test_average_of_three_grades():
    assert calculate_average([80, 90, 100]) == 90


def test_average_of_empty_list_raises_error():
    with pytest.raises(ValueError):
        calculate_average([])


def test_average_rejects_grade_above_100():
    with pytest.raises(ValueError):
        calculate_average([80, 105])


def test_average_rejects_negative_grade():
    with pytest.raises(ValueError):
        calculate_average([-5, 70])