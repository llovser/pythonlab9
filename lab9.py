import csv

INPUT_FILENAME = 'gdp_per_capita_growth_2019.csv'
OUTPUT_FILENAME = 'search_results_2019.csv'

def load_data(filename):
    try:
        with open(filename, mode='r', encoding='utf‑8') as f:
            reader = csv.DictReader(f)
            data = list(reader)
        return data
    except FileNotFoundError:
        print(f"Помилка: файл «{filename}» не знайдено.")
        return None
    except Exception as e:
        print(f"Сталася помилка при відкритті файлу: {e}")
        return None

def print_data(data):
    if not data:
        return
    headers = data[0].keys()
    print(','.join(headers))
    for row in data:
        print(','.join(row[h] for h in headers))

def search_countries(data, country_names):
    results = []
    for row in data:
        country = row.get('Country Name') or row.get('Country')
        if country and country in country_names:
            results.append(row)
    return results

def save_results(filename, data):
    if not data:
        print("Немає даних для збереження.")
        return
    headers = data[0].keys()
    try:
        with open(filename, mode='w', encoding='utf‑8', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=headers)
            writer.writeheader()
            for row in data:
                writer.writerow(row)
        print(f"Результати збережено у файл «{filename}».")
    except Exception as e:
        print(f"Помилка при збереженні файлу: {e}")

def main():
    data = load_data(INPUT_FILENAME)
    if data is None:
        return

    print("---- Усі дані ----")
    print_data(data)

    user_input = input("Введіть назви країн через кому (наприклад: Ukraine, Germany, Japan): ")
    country_names = [name.strip() for name in user_input.split(',') if name.strip()]
    if not country_names:
        print("Не введено жодної країни.")
        return

    results = search_countries(data, country_names)
    print("\n---- Результати пошуку ----")
    print_data(results)

    save_results(OUTPUT_FILENAME, results)

if __name__ == '__main__':
    main()
