def universal_deduplicate_sort():
    """
    Универсальное решение с обработкой разных типов данных
    """
    print("=" * 70)
    print("УНИВЕРСАЛЬНОЕ УДАЛЕНИЕ ДУБЛИКАТОВ И СОРТИРОВКА")
    print("=" * 70)

    input_str = input("Введите элементы через пробел: ")

    if not input_str.strip():
        print("❌ Не введено данных!")
        return

    elements = input_str.split()

    print(f"\n📋 Исходный список: {elements}")

    # Анализ типа данных
    print("\n🔍 Анализ входных данных...")
    data_types = analyze_data_types(elements)

    # Преобразование к одному типу
    print("\n🔄 Преобразование данных...")
    converted_elements, conversion_type = convert_to_common_type(elements)

    # Удаление дубликатов с сохранением порядка
    print("\n🗑️ Удаление дубликатов...")
    unique_elements, duplicates_removed = remove_duplicates_preserve_order(converted_elements)

    # Сортировка
    print("\n📊 Сортировка...")
    sorted_elements = sort_elements(unique_elements, conversion_type)

    # Вывод результатов
    print("\n" + "=" * 70)
    print("🎯 ФИНАЛЬНЫЙ РЕЗУЛЬТАТ")
    print("=" * 70)
    print(f"Тип данных: {conversion_type}")
    print(f"Исходный список: {elements}")
    print(f"После преобразования: {converted_elements}")
    print(f"После удаления дубликатов: {unique_elements}")
    print(f"Отсортированный результат: {sorted_elements}")
    print(f"\n📈 Статистика:")
    print(f"   Всего элементов: {len(elements)}")
    print(f"   Уникальных элементов: {len(unique_elements)}")
    print(f"   Удалено дубликатов: {duplicates_removed}")
    print(f"   Эффективность: {(1 - len(unique_elements) / len(elements)) * 100:.1f}% дубликатов")


def analyze_data_types(elements):
    """Анализирует типы данных в списке"""
    types_count = {}

    for elem in elements:
        # Пробуем определить тип
        try:
            float(elem)
            if '.' in elem:
                elem_type = "float"
            else:
                elem_type = "int"
        except ValueError:
            elem_type = "string"

        types_count[elem_type] = types_count.get(elem_type, 0) + 1

    print("📊 Распределение типов данных:")
    for type_name, count in types_count.items():
        print(f"   - {type_name}: {count} элементов")

    return types_count


def convert_to_common_type(elements):
    """Преобразует все элементы к общему типу"""
    # Пробуем преобразовать все к float
    converted = []
    all_numeric = True

    for elem in elements:
        try:
            converted.append(float(elem))
        except ValueError:
            converted.append(elem)
            all_numeric = False

    if all_numeric:
        # Проверяем, все ли целые
        all_integers = all(isinstance(x, float) and x.is_integer() for x in converted)
        if all_integers:
            converted = [int(x) for x in converted]
            return converted, "целые числа"
        return converted, "дробные числа"
    else:
        return converted, "смешанные данные (строки)"


def remove_duplicates_preserve_order(elements):
    """Удаляет дубликаты с сохранением порядка первого вхождения"""
    seen = set()
    unique = []
    duplicates = 0

    for elem in elements:
        if elem not in seen:
            seen.add(elem)
            unique.append(elem)
        else:
            duplicates += 1

    return unique, duplicates


def sort_elements(elements, data_type):
    """Сортирует элементы в зависимости от типа данных"""
    if "числа" in data_type:
        return sorted(elements)
    else:
        # Для смешанных данных сортируем как строки
        return sorted(elements, key=str)


if __name__ == "__main__":
    universal_deduplicate_sort()