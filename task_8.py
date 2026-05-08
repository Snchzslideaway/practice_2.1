import struct
import os
def task_8():
    filename = "resources/numbers.bin"
    if not os.path.exists(filename):
        with open(filename, "wb") as f:
            for i in range(1, 50):
                f.write(struct.pack('<q', i))
        print(f"Файл {filename} с числами от 1 до 49 создан.")
    with open(filename, "r+b") as f:
        while True:
            pos = f.tell()
            chunk = f.read(8)
            if not chunk: break
            val = struct.unpack('<q', chunk)[0]
            if val % 7 == 0:
                new_val = int(val * 100 / 5358)
                f.seek(pos)
                f.write(struct.pack('<q', new_val))
                f.flush()
    print("Числа, кратные 7, обновлены в файле.")
if __name__ == "__main__":
    task_8()
