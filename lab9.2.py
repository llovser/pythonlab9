import json

FILE_NAME = 'employees.json'

initial_data = [
    {"last_name": "Ivanov", "address": "Shevchenko str.", "position": "Manager"},
    {"last_name": "Petrov", "address": "Soborna str.", "position": "Developer"},
    {"last_name": "Sidorov", "address": "Pirogova str.", "position": "Designer"},
    {"last_name": "Kovalenko", "address": "Moskovska str.", "position": "HR"},
    {"last_name": "Belyaev", "address": "Svobody str.", "position": "Manager"},
    {"last_name": "Orlov", "address": "Khortytsia str.", "position": "Developer"},
    {"last_name": "Fedorov", "address": "Pushkin str.", "position": "Sales"},
    {"last_name": "Shevchenko", "address": "Tsentralna str.", "position": "Manager"},
    {"last_name": "Dovzhenko", "address": "Kotsiubynskoho str.", "position": "Support"},
    {"last_name": "Tarasov", "address": "Kyivska str.", "position": "Designer"}
]



def load_data():
    try:
        with open(FILE_NAME, 'r', encoding='utf-8') as file:
            data = json.load(file)
    except FileNotFoundError:
        with open(FILE_NAME, 'w', encoding='utf-8') as file:
            json.dump(initial_data, file, indent=4, ensure_ascii=False)
        data = initial_data
    return data


def save_data(data):
    with open(FILE_NAME, 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def print_data():
    data = load_data()
    for entry in data:
        print(entry)


def add_employee():
    last_name = input("Введіть прізвище нового співробітника: ")
    address = input("Введіть адресу: ")
    position = input("Введіть посаду: ")
    data = load_data()
    new_employee = {"last_name": last_name, "address": address, "position": position}
    data.append(new_employee)
    save_data(data)
    print(f"Співробітника {last_name} додано.")



def remove_employee():
    last_name = input("Введіть прізвище співробітника, якого потрібно видалити: ")
    data = load_data()
    data = [employee for employee in data if employee["last_name"] != last_name]
    save_data(data)
    print(f"Співробітника {last_name} видалено.")


def search_by_letter():
    letter = input("Введіть першу літеру прізвища: ").upper()
    data = load_data()
    found = False
    for employee in data:
        if employee["last_name"].startswith(letter):
            print(f"Прізвище: {employee['last_name']}, Адреса: {employee['address']}")
            found = True
    if not found:
        print("Співробітників з таким прізвищем не знайдено.")


def main():
    while True:
        print("\nОберіть дію:")
        print("1. Вивести вміст JSON файлу")
        print("2. Додати новий запис")
        print("3. Видалити запис")
        print("4. Пошук співробітників за першою літерою прізвища")
        print("5. Вихід")

        choice = input("Вибір: ")

        if choice == '1':
            print_data()
        elif choice == '2':
            add_employee()
        elif choice == '3':
            remove_employee()
        elif choice == '4':
            search_by_letter()
        elif choice == '5':
            break
        else:
            print("Невірний вибір, спробуйте ще раз.")


if __name__ == "__main__":
    main()
