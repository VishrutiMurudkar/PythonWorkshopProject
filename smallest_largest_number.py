def get_smallest_number(number: int) -> int:
    # Pad with leading zeros to keep 4 digits (helpful later for Kaprekar's routine)
    digits = sorted(f"{number:04d}")
    return int("".join(digits))


def get_largest_number(number: int) -> int:
    digits = sorted(f"{number:04d}", reverse=True)
    return int("".join(digits))


def main():
    user_input = input("Enter a 4-digit number: ").strip()

    if not user_input.isdigit() or len(user_input) != 4:
        print("Please enter a valid 4-digit number.")
        return

    number = int(user_input)
    smallest = get_smallest_number(number)
    largest = get_largest_number(number)

    print(f"Smallest number: {smallest}")
    print(f"Largest number: {largest}")


if __name__ == "__main__":
    main()
