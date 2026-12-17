"""Find the one number that appears only once."""


def single_number_1(numbers: list[int]) -> int:
    # Every other number appears twice. Equal numbers cancel with XOR.
    result = 0
    for number in numbers:
        result = result ^ number
    return result


def single_number_2(numbers: list[int]) -> int:
    # Every other number appears three times.
    # Tripled values contribute three copies to both sums below.
    unique_sum = sum(set(numbers))
    total = sum(numbers)
    # The single number contributes two extra copies to the difference.
    return (3 * unique_sum - total) // 2


if __name__ == "__main__":
    print(single_number_1([4, 1, 2, 1, 2]))  # 4
    print(single_number_2([2, 2, 3, 2]))     # 3
