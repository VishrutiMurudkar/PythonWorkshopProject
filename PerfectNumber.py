import math


def is_perfect_number(number: int) -> bool:
  """Checks whether a given integer is a perfect number.

    A perfect number is a positive integer equal to the sum of its proper
    positive divisors.
    """
  # Negative numbers, 0, and 1 cannot be perfect numbers
  if number <= 1:
    return False

  divisor_sum = 1  # 1 is a proper divisor for all integers > 1

  # Loop only up to the square root for O(√n) efficiency
  for i in range(2, int(math.isqrt(number)) + 1):
    if number % i == 0:
      divisor_sum += i
      paired = number // i
      if i != paired:
        divisor_sum += paired

  return divisor_sum == number


def check_input(raw_input: str) -> bool:
  """Safely parses string input (handles ints, floats like 28.0, and invalid strings like 'abc')."""
  try:
    value = float(raw_input.strip())

    # Reject non-whole numbers (e.g., 28.5)
    if not value.is_integer():
      return False

    return is_perfect_number(int(value))
  except ValueError:
    # Handles invalid strings like "abc"
    return False


if __name__ == "__main__":
  # 1. Running the provided test cases
  test_cases = ["6", "28", "28.0", "-28", "abc"]
  print("--- Test Cases ---")
  for test in test_cases:
    print(f"Input: {test:<6} -> Output: {check_input(test)}")

  # 2. Taking dynamic input from the PyCharm console
  user_input = input("\nEnter a number to check: ")
  print(f"Output: {check_input(user_input)}")