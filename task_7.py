import os
def task_7():
    target = "original.bin"
    if not os.path.exists(target):
        with open(target, "wb") as f:
            f.write(b"Hello, this is a binary secret message!")
        print(f"Файл {target} создан для теста.")
    def crypto(in_file, out_file, key, mode='enc'):
        with open(in_file, "rb") as f:
            data = f.read()
        res = bytearray()
        for b in data:
            if mode == 'enc':
                res.append((((b << 2) & 0xFF) | (b >> 6)) ^ key)
            else:
                unxor = b ^ key
                res.append(((unxor >> 2) | ((unxor << 6) & 0xFF)))
        with open(out_file, "wb") as f:
            f.write(res)
    crypto("resources/original.bin", "resources/encrypted.dat", 123, 'enc')
    print("Файл зашифрован в encrypted.dat")
    crypto("resources/encrypted.dat", "resources/decrypted.txt", 123, 'dec')
    print("Файл расшифрован в decrypted.txt")
if __name__ == "__main__":
    task_7()