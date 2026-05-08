def task_2():
    try:
        with open("resources/students.txt", "w", encoding="utf-8") as f:
            f.write("Иванов Иван:5,4,3,5\nПетров Петр:4,3,4,4\nСидорова Мария:5,5,5,5")
        students_data = []
        with open("resources/students.txt", "r", encoding="utf-8") as f:
            for line in f:
                name, grades_str = line.strip().split(":")
                grades = [int(g) for g in grades_str.split(",")]
                avg = sum(grades) / len(grades)
                students_data.append({"name": name, "avg": avg})
        with open("resources/result.txt", "w", encoding="utf-8") as f:
            for s in students_data:
                if s["avg"] > 4.0:
                    f.write(f"{s['name']}\n")
        best = max(students_data, key=lambda x: x["avg"])
        worst = min(students_data, key=lambda x: x["avg"])
        print(f"Лучший студент: {best['name']} ({best['avg']})")
        print(f"Студент с низким баллом: {worst['name']} ({worst['avg']})")
    except Exception as e:
        print(f"Ошибка: {e}")
if __name__ == "__main__":
    task_2()