import os
import csv
def load_data(filename):
    products = []
    try:
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                row['Цена'] = float(row['Цена'])
                row['Количество'] = int(row['Количество'])
                products.append(row)
    except FileNotFoundError:
        pass
    return products


def save_data(filename, data):
    if not data: return
    with open(filename, "w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=data[0].keys())
        writer.writeheader()
        writer.writerows(data)


def task_3():
    filename = "resources/products.csv"
    if not os.path.exists(filename):
        save_data(filename, [{"Название": "Яблоки", "Цена": 100, "Количество": 50}])
    products = load_data(filename)
    while True:
        print("\n1. Показать 2. Добавить 3. Поиск 4. Итог 5. Сортировка 0. Выход")
        choice = input("Выбор: ")
        if choice == "1":
            for p in products: print(p)
        elif choice == "2":
            name = input("Название: ")
            price = float(input("Цена: "))
            qty = int(input("Количество: "))
            products.append({"Название": name, "Цена": price, "Количество": qty})
            save_data(filename, products)
        elif choice == "3":
            name = input("Что ищем? ")
            found = [p for p in products if name.lower() in p['Название'].lower()]
            print(found)
        elif choice == "4":
            total = sum(p['Цена'] * p['Количество'] for p in products)
            print(f"Общая стоимость: {total}")
        elif choice == "5":
            sorted_p = sorted(products, key=lambda x: x['Цена'])
            save_data("sorted_products.csv", sorted_p)
            print("Сохранено в sorted_products.csv")
        elif choice == "0":
            break


if __name__ == "__main__":
    task_3()
