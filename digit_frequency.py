def find_digit_frequency(number: str, target_digit: str) -> int:
    # Remove any negative sign so we only count digits
    number = number.lstrip("-")
    return number.count(target_digit)


def main():
    number_input = input("Enter the number: ").strip()
    digit_input = input("Enter the digit to find frequency: ").strip()

    # Basic validation
    if not number_input.lstrip("-").isdigit():
        print("Please enter a valid integer.")
        return

    if not digit_input.isdigit() or len(digit_input) != 1:
        print("Please enter a single digit (0-9).")
        return

    frequency = find_digit_frequency(number_input, digit_input)
    print(f"Frequency of {digit_input} in {number_input}: {frequency}")


if __name__ == "__main__":
    main()