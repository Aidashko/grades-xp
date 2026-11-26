MIN_GRADE = 0
MAX_GRADE = 100


def calculate_average(grades):
    if not grades:
        raise ValueError("Список оценок пуст")
    if any(g < MIN_GRADE or g > MAX_GRADE for g in grades):
        raise ValueError("Оценка должна быть от 0 до 100")
    return sum(grades) / len(grades)