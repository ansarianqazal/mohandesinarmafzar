"""
Tamrin 1: Peymayesh va miyangin-e se-tayi
Python 3 - terminal
"""
import random

SIZE = 100
MIN_VALUE = 1
MAX_VALUE = 100


def main():
    first_array = [random.randint(MIN_VALUE, MAX_VALUE) for _ in range(SIZE)]

    # Window haye se-tayi-ye motavali: (0,1,2), (1,2,3), ... (97,98,99)
    second_array = [
        sum(first_array[i:i + 3]) / 3
        for i in range(len(first_array) - 2)
    ]

    print("Araye aval (100 adad):")
    print(first_array)
    print("\nAraye dovom (98 miyangin-e se-tayi):")
    print(second_array)

    print("\nNatije har se-tayi:")
    for i, average in enumerate(second_array):
        values = first_array[i:i + 3]
        print(f"{i + 1:02d}. {values} -> miyangin = {average:.2f}")


if __name__ == "__main__":
    main()
