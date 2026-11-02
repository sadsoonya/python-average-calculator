def calculate_average(numbers):
    """Вычисляет среднее арифметическое списка чисел."""

    if not numbers:
        return None

    return sum(numbers) / len(numbers)


def main():
    numbers_list = [10, 20, 30, 40]

    result = calculate_average(numbers_list)

    if result is not None:
        print(f"Среднее значение: {result}")
    else:
        print("Список пуст")


if __name__ == "__main__":
    main()