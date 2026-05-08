import os
def task_1():
    filename = "resources/text.txt"
    lines_to_write = [
        "Первая строка текста\n",
        "Вторая строка посложнее\n",
        "Третья строка для счета слов\n",
        "Четвертая строка самая длинная из всех представленных здесь\n",
        "Пятая строка\n"
    ]
    with open(filename, "w", encoding="utf-8") as f:
        f.writelines(lines_to_write)
    with open(filename, "r", encoding="utf-8") as f:
        content = f.readlines()
    line_count = len(content)
    word_count = sum(len(line.split()) for line in content)
    longest_line = max(content, key=len).strip()
    vowels = "аеёиоуыэюяaeiouy"
    consonants = "бвгджзйклмнпрстфхцчшщbcdfghjklmnpqrstvwxyz"
    all_text = "".join(content).lower()
    v_count = sum(1 for char in all_text if char in vowels)
    c_count = sum(1 for char in all_text if char in consonants)
    print(f"Строк: {line_count}")
    print(f"Слов: {word_count}")
    print(f"Самая длинная строка: {longest_line}")
    print(f"Гласных: {v_count}, Согласных: {c_count}")
if __name__ == "__main__":
    task_1()