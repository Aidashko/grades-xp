import pytest
from grades import calculate_average, get_grade_label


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


@pytest.mark.parametrize("score, expected", [
    (100, "отлично"), (90, "отлично"),
    (89, "хорошо"), (75, "хорошо"),
    (74, "удовлетворительно"), (60, "удовлетворительно"),
    (59, "неудовлетворительно"), (0, "неудовлетворительно"),
])
def test_grade_label(score, expected):
    assert get_grade_label(score) == expected