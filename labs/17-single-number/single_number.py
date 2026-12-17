def single_number_1(numbers: list[int]) -> int:
    result = 0
    for number in numbers:
        result = result ^ number
    return result


def single_number_2(numbers: list[int]) -> int:
    unique_sum = sum(set(numbers))
    total = sum(numbers)
    return (3 * unique_sum - total) // 2


if __name__ == "__main__":
    print(single_number_1([4, 1, 2, 1, 2]))
    print(single_number_2([2, 2, 3, 2]))
