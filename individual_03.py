if __name__ == "__main__":
    names = tuple(input("Названия команд через пробел: ").split())
    points = tuple(int(part) for part in input("Очки команд: ").split())
    if not names or len(names) != len(points):
        print("Ошибка: нужны два непустых кортежа одинаковой длины")
        raise SystemExit(1)
    if any(item < 0 for item in points):
        print("Ошибка: очки должны быть неотрицательными")
        raise SystemExit(1)
    print(f"Команды: {names}")
    print(f"Очки: {points}")
    for index in range(1, len(points)):
        if points[index] > points[index - 1]:
            print(f"Первое нарушение: {names[index]}")
            break
    else:
        print("Результаты расположены по невозрастанию")
