# Лаба 2: перегляд оцінок за логіном і паролем

# Імітована база користувачів: логін -> пароль і список оцінок
users = {
    "ivan":  {"password": "1111", "grades": [12, 10, 8, 5, 11, 3]},
    "olena": {"password": "2222", "grades": [9, 7, 12, 4, 6, 10]},
    "petro": {"password": "3333", "grades": [2, 3, 5, 8, 1, 7]},
    "maria": {"password": "4444", "grades": [11, 12, 10, 9, 12, 8]},
}

login = input("Логін: ")
password = input("Пароль: ")

if login in users and users[login]["password"] == password:
    grades = users[login]["grades"]

    good = 0  # оцінки 5-12
    bad = 0   # оцінки 1-4
    for g in grades:
        if g >= 5:
            good += 1
        else:
            bad += 1

    print("\nВаші оцінки:", grades)
    print("Задовільних (5-12):", good)
    print("Незадовільних (1-4):", bad)
else:
    print("Невірний логін або пароль!")
