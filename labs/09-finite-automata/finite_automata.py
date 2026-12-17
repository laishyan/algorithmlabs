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

    return state == "even"


if __name__ == "__main__":
    print(accepts("1010"))
    print(accepts("1110"))
