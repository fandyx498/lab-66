def task2(filename):
    fin = open(filename, encoding='utf-8')

    russian_letters = 0
    digits = 0

    while True:
        s = fin.readline()
        if not s:
            break

        for ch in s:
            if 'а' <= ch <= 'я' or 'А' <= ch <= 'Я':
                russian_letters += 1
            elif ch.isdigit():
                digits += 1

    fin.close()

    if russian_letters > digits:
        print("Больше русских букв")
    elif digits > russian_letters:
        print("Больше цифр")
    else:
        print("Одинаково")