import os
def my_json_serializer(obj):
    if isinstance(obj, str):
        return f'"{obj}"'
    if isinstance(obj, bool):
        return "true" if obj else "false"
    if isinstance(obj, (int, float)):
        return str(obj)
    if isinstance(obj, list):
        content = ", ".join(my_json_serializer(item) for item in obj)
        return "[" + content + "]"
    if isinstance(obj, dict):
        parts = []
        for key, value in obj.items():
            parts.append(f'"{key}": {my_json_serializer(value)}')
        return "{" + ", ".join(parts) + "}"
def task_9():
    data = {
        "fio": "Иванов Иван",
        "age": 21,
        "is_student": True,
        "grades": [5, 4, 5]
    }
    json_result = my_json_serializer(data)
    with open("resources/result_9.json", "w", encoding="utf-8") as f:
        f.write(json_result)
    print("JSON файл создан!")
    print("Содержимое:", json_result)
if __name__ == "__main__":
    task_9()
