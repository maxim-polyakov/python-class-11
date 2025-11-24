def find_minimum():
    """
    Программа для нахождения минимального числа в списке
    """
    print("=" * 50)
    print("ПОИСК МИНИМАЛЬНОГО ЧИСЛА")
    print("=" * 50)

    # Получаем числа от пользователя
    input_str = input("Введите числа через пробел: ")

    try:
        # Преобразуем строку в список чисел
        numbers = [float(x) for x in input_str.split()]

        if not numbers:
            print("❌ Ошибка: Не введено ни одного числа!")
            return

        # Находим минимальное значение
        min_value = min(numbers)

        # Выводим результат
        print("\n" + "=" * 50)
        print("РЕЗУЛЬТАТ")
        print("=" * 50)
        print(f"Список чисел: {numbers}")
        print(f"Минимальное число: {min_value}")
        print(f"Количество чисел: {len(numbers)}")

    except ValueError:
        print("❌ Ошибка: Введите только числа, разделенные пробелами!")

if __name__ == "__main__":
    find_minimum()