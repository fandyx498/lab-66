import random
import struct

# Формат для записи целого числа (4 байта)
INT_FORMAT = 'i'
INT_SIZE = struct.calcsize(INT_FORMAT)


def create_file_f(filename: str, n: int):
    """Создает файл f и заполняет его n случайными целыми числами"""
    with open(filename, 'wb') as f:
        for _ in range(n):
            number = random.randint(-100, 100)
            f.write(struct.pack(INT_FORMAT, number))


def create_file_g(file_f: str, file_g: str):
    """Создает файл g из четных чисел файла f"""
    with open(file_f, 'rb') as f, open(file_g, 'wb') as g:
        while True:
            bytes_read = f.read(INT_SIZE)
            if not bytes_read:
                break
            number = struct.unpack(INT_FORMAT, bytes_read)[0]
            if number % 2 == 0:
                g.write(struct.pack(INT_FORMAT, number))


def print_file(filename: str):
    """Выводит содержимое бинарного файла"""
    with open(filename, 'rb') as f:
        numbers = []
        while True:
            bytes_read = f.read(INT_SIZE)
            if not bytes_read:
                break
            number = struct.unpack(INT_FORMAT, bytes_read)[0]
            numbers.append(number)
        print(f"{filename}: {numbers}")


if __name__ == "__main__":
    f_name = "f.bin"
    g_name = "g.bin"

    create_file_f(f_name, 10)
    create_file_g(f_name, g_name)

    print_file(f_name)
    print_file(g_name)