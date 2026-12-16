if __name__ == "__main__":
    values = [int(part) for part in input("Введите 10 целых чисел: ").split()]
    if len(values) != 10:
        print("Ошибка: требуется ровно 10 элементов")
        raise SystemExit(1)
    selected = []
    total = 0
    for item in values:
        if item < 0 and item % 7 == 0:
            selected.append(item)
            total += item
    compact = [item for item in values if item < 0 and item % 7 == 0]
    print(f"Выбранные элементы: {selected}")
    print(f"Сумма: {total}")
    print(f"Количество: {len(selected)}")
    print(f"Результат включения: {compact}")
    print(f"Проверка равенства: {selected == compact}")
