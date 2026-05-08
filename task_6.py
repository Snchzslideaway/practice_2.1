import struct
import os
def task_6():
    filename = "resources/data.bin"
    if not os.path.exists(filename):
        with open(filename, "wb") as f:
            f.write(b'DATA')  # Сигнатура 4 байта
            f.write(struct.pack('<H', 1))
            f.write(struct.pack('<I', 2))
            f.write(struct.pack('<Q I h b', 1715000000, 101, 2550, 1))
            f.write(struct.pack('<Q I h b', 1715000100, 102, 1800, 0))
        print(f"Бинарный файл {filename} создан.")
    with open(filename, "rb") as f:
        sig = f.read(4)
        if sig != b'DATA': return print("Неверный формат!")
        ver = struct.unpack('<H', f.read(2))[0]
        count = struct.unpack('<I', f.read(4))[0]
        temps = []
        for _ in range(count):
            chunk = f.read(15)
            _, _, t_raw, _ = struct.unpack('<Q I h b', chunk)
            temps.append(t_raw / 100)
        print(f"Средняя температура в файле: {sum(temps) / len(temps):.2f}°C")
if __name__ == "__main__":
    task_6()