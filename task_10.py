import os
def my_xml_serializer(data, root_name="root"):
    xml = f"<{root_name}>"
    if isinstance(data, dict):
        for key, value in data.items():
            if isinstance(data[key], dict):
                xml += my_xml_serializer(value, key)
            else:
                xml += f"<{key}>{value}</{key}>"
    xml += f"</{root_name}>"
    return xml
def task_10():
    data = {
        "name": "Алексей",
        "role": "admin",
        "settings": {
            "theme": "dark",
            "font": 12
        }
    }
    xml_result = my_xml_serializer(data)
    with open("resources/result_10.xml", "w", encoding="utf-8") as f:
        f.write(xml_result)
    print("XML файл создан!")
    print("Содержимое:", xml_result)
if __name__ == "__main__":
    task_10()
