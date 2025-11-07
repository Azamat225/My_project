import random

def menu():
    print("Привет, мой друг!\nВыберите цифру из меню:\n1. Игра 'Виселица'\n2. Калькулятор\n3. Угадай число\n4. Список дел\n5. Симулятор кубика\n6. Счетчик слов\n7. Последовательность Фибоначчи\n8. Проверка палиндрома\n9. Выход")
    choice = input("Введите ваш выбор: ")
    return choice

def hangman():
    words = ['python', 'hangman', 'programming', 'code']
    word = random.choice(words)
    guesses = ''
    attempts = 6

    while attempts > 0:
        for char in word:
            if char in guesses:
                print(char, end=' ')
            else:
                print('_', end=' ')
        print()

        guess = input("Угадайте букву: ")
        guesses += guess

        if guess not in word:
            attempts -= 1

        if set(word) <= set(guesses):
            print("Поздравляем! Вы угадали слово.")
            break
        elif attempts == 0:
            print("Извините, у вас закончились попытки. Загаданное слово:", word)

def calculator():
    num1 = float(input("Введите первое число: "))
    operator = input("Введите оператор (+, -, *, /): ")
    num2 = float(input("Введите второе число: "))

    if operator == '+':
        print(num1 + num2)
    elif operator == '-':
        print(num1 - num2)
    elif operator == '*':
        print(num1 * num2)
    elif operator == '/':
        print(num1 / num2)
    else:
        print("Неверный оператор")

def guess_the_number():
    number = random.randint(1, 100)
    attempts = 0

    while True:
        guess = int(input("Сделайте предположение: "))
        attempts += 1

        if guess < number:
            print("Слишком мало!")
        elif guess > number:
            print("Слишком много!")
        else:
            print("Поздравляем! Вы угадали число за", attempts, "попыток.")
            break

def todo_list():
    tasks = []

    while True:
        print("1. Добавить задачу")
        print("2. Просмотреть задачи")
        print("3. Удалить задачу")
        print("4. Выйти")

        choice = input("Введите ваш выбор: ")

        if choice == '1':
            task = input("Введите задачу: ")
            tasks.append(task)
        elif choice == '2':
            if tasks:
                print("Задачи:")
                for task in tasks:
                    print(task)
            else:
                print("Нет задач.")
        elif choice == '3':
            if tasks:
                task = input("Введите задачу для удаления: ")
                if task in tasks:
                    tasks.remove(task)
                    print("Задача удалена.")
                else:
                    print("Задача не найдена.")
            else:
                print("Нет задач.")
        elif choice == '4':
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

def dice_simulator():
    num_dice = int(input("Введите количество кубиков: "))
    rolls = []

    for _ in range(num_dice):
        roll = random.randint(1, 6)
        rolls.append(roll)

    print("Результаты:", rolls)

def word_counter():
    text = input("Введите текст: ")
    words = text.split()
    count = len(words)

    print("Количество слов:", count)

def fibonacci_sequence():
    num_terms = int(input("Введите количество членов последовательности: "))
    sequence = [0, 1]

    for _ in range(2, num_terms):
        next_term = sequence[-1] + sequence[-2]
        sequence.append(next_term)

    print("Последовательность Фибоначчи:", sequence)

def palindrome_checker():
    word = input("Введите слово или фразу: ")
    word = word.lower()
    word = word.replace(" ", "")

    if word == word[::-1]:
        print("Палиндром!")
    else:
        print("Не палиндром.")

def main():
    while True:
        choice = menu()
        if choice == '1':
            hangman()
        elif choice == '2':
            calculator()
        elif choice == '3':
            guess_the_number()
        elif choice == '4':
            todo_list()
        elif choice == '5':
            dice_simulator()
        elif choice == '6':
            word_counter()
        elif choice == '7':
            fibonacci_sequence()
        elif choice == '8':
            palindrome_checker()
        elif choice == '9':
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()