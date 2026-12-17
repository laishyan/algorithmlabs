"""Accept binary strings with an even number of ones."""


def accepts(bits: str) -> bool:
    state = "even"

    for bit in bits:
        if bit == "1":
            if state == "even":
                state = "odd"
            else:
                state = "even"
        elif bit != "0":
            return False
        # Reading a zero leaves the state unchanged.

    return state == "even"


if __name__ == "__main__":
    print(accepts("1010"))  # True
    print(accepts("1110"))  # False
