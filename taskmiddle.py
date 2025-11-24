def insertion_sort_visualized():
    """
    Полная программа сортировки вставками с визуализацией
    """
    print("=" * 60)
    print("АЛГОРИТМ СОРТИРОВКИ ВСТАВКАМИ")
    print("=" * 60)

    # Получаем числа от пользователя
    input_str = input("Введите числа через пробел: ")

    try:
        numbers = [int(x) for x in input_str.split()]

        if len(numbers) < 2:
            print("❌ Для сортировки нужно как минимум 2 числа!")
            return

        print(f"\n📋 Исходный список: {numbers}")
        print(f"🔢 Количество элементов: {len(numbers)}")

        # Выполняем сортировку
        sorted_numbers = insertion_sort_detailed(numbers)

        print("=" * 60)
        print("✅ РЕЗУЛЬТАТ СОРТИРОВКИ")
        print("=" * 60)
        print(f"Исходный список: {numbers}")
        print(f"Отсортированный список: {sorted_numbers}")

        # Проверяем корректность сортировки
        if sorted_numbers == sorted(numbers):
            print("🎉 Сортировка выполнена корректно!")
        else:
            print("⚠️ Возникла ошибка при сортировке!")

    except ValueError:
        print("❌ Ошибка: Введите целые числа, разделенные пробелами!")


def insertion_sort_detailed(numbers):
    """
    Детальная реализация с пошаговой визуализацией
    """
    arr = numbers.copy()
    n = len(arr)

    print("\n🔍 ПРОЦЕСС СОРТИРОВКИ:")
    print("-" * 50)

    for i in range(1, n):
        key = arr[i]
        j = i - 1

        # Визуализация текущего состояния
        print(f"\nШаг {i}: Вставляем элемент [{key}]")
        print_visual_array(arr, i)

        # Поиск позиции для вставки
        comparisons = 0
        shifts = 0

        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
            comparisons += 1
            shifts += 1
            print(f"   Сравнение {comparisons}: сдвигаем {arr[j + 2]} → {arr[j + 1]}")

        # Вставка элемента
        arr[j + 1] = key
        print(f"   Вставляем {key} на позицию {j + 1}")
        print(f"   Текущий список: {arr}")
        print(f"   Статистика шага: сравнений - {comparisons}, сдвигов - {shifts}")

    return arr


def print_visual_array(arr, current_index):
    """
    Визуализация массива с выделением текущего элемента
    """
    visual = []
    for idx, val in enumerate(arr):
        if idx == current_index:
            visual.append(f"[{val}]")  # Текущий элемент
        else:
            visual.append(str(val))

    # Разделяем отсортированную и неотсортированную части
    sorted_part = " ".join(visual[:current_index])
    current_element = visual[current_index]
    unsorted_part = " ".join(visual[current_index + 1:])

    print(f"   {sorted_part} {current_element} {unsorted_part}")

if __name__ == "__main__":
    insertion_sort_visualized()