import math


def get_primes(start: int, end: int) -> list[int]:
    """Return all prime numbers within an inclusive range."""
    sieve = [True] * (end + 1)
    sieve[0] = False

    if end >= 1:
        sieve[1] = False

    for number in range(2, math.isqrt(end) + 1):
        if sieve[number]:
            for multiple in range(number * number, end + 1, number):
                sieve[multiple] = False

    return [
        number
        for number in range(start, end + 1)
        if sieve[number]
    ]


def is_prime(number: int) -> bool:
    """Check whether a number is prime."""
    if number < 2:
        return False

    if number == 2:
        return True

    if number % 2 == 0:
        return False

    for divisor in range(3, math.isqrt(number) + 1, 2):
        if number % divisor == 0:
            return False

    return True


def get_factors(number: int) -> list[int]:
    """Return all positive factors of a number."""
    factors = set()

    for divisor in range(1, math.isqrt(number) + 1):
        if number % divisor == 0:
            factors.add(divisor)
            factors.add(number // divisor)

    return sorted(factors)


def calculate_gcd(a: int, b: int) -> int:
    return math.gcd(a, b)


def calculate_lcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0

    return abs((a // math.gcd(a, b)) * b)


def generate_fibonacci(count: int) -> list[int]:
    sequence = []
    a, b = 0, 1

    for _ in range(count):
        sequence.append(a)
        a, b = b, a + b

    return sequence


def generate_collatz(number: int) -> list[int]:
    """Generate the Collatz sequence until it reaches 1."""
    sequence = [number]

    while number != 1:
        if number % 2 == 0:
            number //= 2
        else:
            number = 3 * number + 1

        sequence.append(number)

    return sequence