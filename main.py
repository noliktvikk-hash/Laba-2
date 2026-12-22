# Лабораторна робота 2: перегляд оцінок після входу в обліковий запис

users = {
    "ivan": {"password": "1111", "grades": [10, 8, 4, 12, 3, 7]},
    "olena": {"password": "2222", "grades": [12, 11, 9, 10, 5]},
    "petro": {"password": "3333", "grades": [2, 4, 6, 1, 8, 5]},
    "maria": {"password": "4444", "grades": [7, 9, 3, 11, 12, 4]},
}


def login():
    """Дає 3 спроби входу. Повертає логін або None."""
    for attempt in range(3, 0, -1):
        username = input("Логін: ").strip()
        password = input("Пароль: ").strip()

        if username in users and users[username]["password"] == password:
            return username

        print(f"Неправильний логін або пароль. Залишилось спроб: {attempt - 1}")
    return None


def show_grades(username):
    grades = users[username]["grades"]
    satisfactory = sum(1 for g in grades if 5 <= g <= 12)
    unsatisfactory = sum(1 for g in grades if 1 <= g <= 4)

    print(f"\nВітаємо, {username}!")
    print("Ваші оцінки:", ", ".join(map(str, grades)))
    print("Задовільних (5-12):", satisfactory)
    print("Незадовільних (1-4):", unsatisfactory)


def main():
    username = login()
    if username:
        show_grades(username)
    else:
        print("Доступ заборонено.")


if __name__ == "__main__":
    main()
