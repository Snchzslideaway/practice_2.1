import json
import os
def task_5():
    filename = "resources/library.json"
    if not os.path.exists(filename):
        initial_data = [
            {"id": 1, "title": "Мастер и Маргарита", "author": "Булгаков", "year": 1967, "available": True}
        ]
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(initial_data, f, ensure_ascii=False, indent=4)
        print(f"Файл {filename} создан.")
    def load_data():
        with open(filename, "r", encoding="utf-8") as f:
            return json.load(f)
    def save_data(data):
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
    books = load_data()
    while True:
        print("\n1. Просмотр 2. Поиск 3. Добавить 4. Статус 5. Удалить 6. Экспорт 0. Выход")
        choice = input("> ")
        if choice == "0": break
        try:
            if choice == "1":
                for b in books: print(f"ID: {b['id']} | {b['title']} - {'Доступна' if b['available'] else 'Выдана'}")
            elif choice == "3":
                new_id = max([b['id'] for b in books], default=0) + 1
                books.append(
                    {"id": new_id, "title": input("Название: "), "author": input("Автор: "), "year": input("Год: "),
                     "available": True})
                save_data(books)
            elif choice == "6":
                with open("resources/available_books.txt", "w", encoding="utf-8") as f:
                    for b in books:
                        if b['available']: f.write(f"{b['title']} - {b['author']}\n")
                print("Список доступных книг сохранен в available_books.txt")
        except Exception as e:
            print(f"Ошибка: {e}")
if __name__ == "__main__":
    task_5()