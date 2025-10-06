def is_even(n):
    return n % 2 == 0

def is_odd(n):
    return n % 2 != 0

def count_even_odd(numbers):
    even_count = 0
    odd_count = 0

    for num in numbers:
        if is_even(num):
            even_count += 1
        elif is_odd(num):
            odd_count += 1

    return even_count, odd_count

if _name_ == "_main_":
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even, odd = count_even_odd(numbers)
    print(f"Even numbers: {even}")
    print(f"Odd numbers: {odd}")
