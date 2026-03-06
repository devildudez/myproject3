# This is a sample Python script.

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.
from utils import calculate_average, find_max, find_min
import random;


# Клонированная версия проекта
def greet(name):
    print(f"Привет, {name}!")


def main():
    greet("Зина")
    numbers = [4, 8, 15, 16, 23, 42]
    print(f"Среднее значение: {calculate_average(numbers)}")
    print(f"Максимум: {find_max(numbers)}")
    print(f"Минимум: {find_min(numbers)}")
    print(f"Количество элементов: {len(numbers)}")


num = random.randint()
ch = 7


def guess(lower, high, gc=0):
    while gc < ch:
        gc += 1
        a = int(input('Enter your guess: '))
        if guess == num:
            print(f'Correct! The number is {num}. You guessed it in {gc} attempts.')
            break
        elif gc >= ch and guess != num:
            print(f'Sorry! The number was {num}. Better luck next time.')

        elif guess > num:
            print('Too high! Try a lower number.')

        elif guess < num:
            print('Too low! Try a higher number.')


if __name__ == "__main__":
    main()
    main()