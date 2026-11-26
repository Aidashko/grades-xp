from grades import calculate_average


def test_average_of_three_grades():
    assert calculate_average([80, 90, 100]) == 90