if __name__ == "__main__":
    original = [float(part) for part in input("Введите числа: ").split()]
    a = int(input("Левая граница a: "))
    b = int(input("Правая граница b: "))
    if not original or a > b:
        print("Ошибка: список должен быть непустым и a <= b")
        raise SystemExit(1)
    max_index = 0
    first_positive = None
    for index, item in enumerate(original):
        if abs(item) > abs(original[max_index]):
            max_index = index
        if first_positive is None and item > 0:
            first_positive = index
    print(f"Индекс первого максимума по модулю: {max_index}")
    if first_positive is None:
        print("Недостаточно граничных элементов")
    else:
        print(f"Сумма после первого положительного: {sum(original[first_positive + 1:])}")
    transformed = original.copy()
    transformed[:] = ([item for item in original if a <= int(item) <= b]
                      + [item for item in original if not a <= int(item) <= b])
    print(f"Исходный список: {original}")
    print(f"Итоговый список: {transformed}")
