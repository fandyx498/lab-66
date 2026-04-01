from mypackage import module1
from mypackage import module2
from random import randint

f_name = 'mypackage/f.bin'
g_name = 'mypackage/g.bin'

module1.create_file_f(f_name, 10)
module1.create_file_g(f_name, g_name)

module1.print_file(f_name)
module1.print_file(g_name)

mas = []
for i in range(randint(1, 10)):
    mas.append(randint(1, 10))

module2.task2('mypackage/file2.txt')