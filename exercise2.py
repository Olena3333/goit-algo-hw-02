from collections import deque

def is_palindrome(text: str) -> bool:
    # Нормалізація рядка: прибираємо пробіли та знижуємо регістр
    cleaned = "".join(char.lower() for char in text if char.isalnum())

    # Створюємо двосторонню чергу з символів
    d = deque(cleaned)

    # Порівнюємо символи з обох кінців
    while len(d) > 1:
        if d.popleft() != d.pop():
            return False

    return True


# Приклади використання
test_strings = [
    "A man a plan a canal Panama",
    "Ледойдед",
    "Не паліндром",
    "Was it a car or a cat I saw",
    "No lemon no melon"
]

for s in test_strings:
    print(f"'{s}' -> {is_palindrome(s)}")
