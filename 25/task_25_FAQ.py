# Работать с масками можно с помощью библиотеки fnmatch, встроенной в python.
# https://stepik.org/lesson/870004/step/11?unit=874178
# https://sky.pro/media/kak-rabotat-s-modulem-fnmatch-v-python/
# https://docs-python.ru/standart-library/modul-fnmatch-python/
from fnmatch import fnmatch

mask = '123*45?'
mask = '1[02468]3*4[13579]?'  # учесть четность / нечётность разряда
step = 1  # или больше
for i in range(0, 10**10, step):
    if fnmatch(str(i), mask):  # True or False
        print(i, i // step)
# step - на что должно делиться число,
# mask - какой маске удовлетворять.

# Альтернатива fnmatch✅✅✅
from itertools import product
d = []
for i in range(4):
    d.extend([''.join(p) for p in product('0123456789', repeat=i)])
for a in '0123456789':
    for b in d:
        n = int(f'1{a}2157{b}4')
        ...

# Better ✅✅✅
from itertools import  *
alf = [''.join(i) for l in range(4) for i in product('0123456789', repeat=l)]



"""
1 не является простым числом. Согласно современному определению, 
простые числа — это натуральные числа больше 1, которые имеют ровно два различных делителя: единицу и само число. 
Число 1 имеет только один делитель — себя, что не соответствует этому условию

нетривиальными считаются все делители, кроме 1 и самого числа

Простое число — это натуральное число больше единицы, которое имеет ровно два делителя: 1 и само себя. 
Например, 2, 3, 5, 7 — простые числа, поскольку они делятся только на 1 и на самих себя. 
Число 1 не является простым, а числа, имеющие более двух делителей, называются составными (например, 4, 6)

Простые множители числа — это простые числа (делители, которые делятся только на 1 и на самих себя, 
например 2, 3, 5, 7, 11...), 
которые при перемножении дают исходное число.


У нечетного числа не может быть четных делителей.
Все делители нечетного числа также будут нечетными. 15 --> 1, 3, 5, 15

У четного числа могут быть делители разной четности.  6 -->  1, 2, 3, 6


Если сумма чисел числа делится на 3, то и само число делится на 3  --> 174 (1+7+4 = 12)  174 / 3 = 58

Число делится на 4 тогда, когда число, образованное его двумя последними цифрами, делится на 4,
или если оно оканчивается двумя нулями

Каждое число можно представить произведением простых чисел
Разложение чисел на простые множители:
https://tetrika-school.ru/blog/razlozhenie-chisel-na-prostye-mnozhiteli/
https://skysmart.ru/articles/mathematic/razlozhenie-chisel-na-prostye-mnozhiteli
"""


# Поиск натурального числа (простое число)
def prime(n):
    if n == 1:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if not n % i:
            return False  # 0
    return True  # 1

# короче
def prime(n):
    return n > 1 and all(n % i for i in range(2, int(n ** 0.5) + 1))

# Поиск натуральных делителей числа
def dv(n):
    res = set()
    for i in range(1, int(n ** 0.5) + 1):
        if not n % i:
            res.add(i)
            res.add(n // i)
            # res |= {i, n // i}  # короче
    return res

# Поиск натуральных минимальных и максимальных делителей числа (кроме 1 и самого числа)
def dv(num):
    for i in range(1, int(num ** 0.5) + 1):
        if not num % i:
            return i, num // i


# число, которое является квадратом другого числа, имеет нечетное количество делителей
# Короче: если квадратный корень числа не имеет дробной части, то это число имеет нечетное количество делителей
for i in range(3, 26):
    if i**0.5 == int(i**0.5):  # далее работаем только с теми числами, которые имеют нечетное количество делителей
        print(i, end=' ')  # 4 9 16 25


# Простое число.
# Число > 1 и не имеет больше других делителей (кроме самого себя)
def fn(n):
    if n == 1: return False
    for i in range(2, int(n**0.5) + 1):
        if not n % i:
            return False
    return True

print(fn(17)) # True
print(fn(18)) # False


def prime(n, p=2):
    """"поиск всех простых множителей (делителей) числа"""
    for i in range(p, int(n**0.5 + 1)):
        if not n % i:
            return [i] + prime(n // i, i)
    return [n]  # последний простой делитель ИЛИ само число простое

def f(n):
    res = set()
    for i in range(2, int(n ** 0.5 + 1)):
        if not n % i:
            res |= {i, n // i}
    return res

print(f(12))  # {2, 3, 4, 6}
print(set(prime(12)))  # {2, 3}


# Разложить число на простые множители (множители ПРОСТЫЕ числа. Любое число можно разложить) ✅
def f(n):
    d = []
    for i in range(2, int(n**0.5 + 1)):
        while not n % i:
            d.append(i)
            n //= i
    if n > 1:  # само число простое
        d.append(n)
    return d

# variant 1 (немного быстрее)
def f(n):
    ml = []
    d = 2
    while d**2 <= n:
        while not n % d:
            ml.append(d)
            n //= d
        d += 1
    if n:  # само число простое
        ml.append(n)
    return ml


# variant 2 (коротко и быстро) 👍
""" разложить число на простые множители (делители) """
def f(n):  # найти простые множители числа
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]  # само число простое

# variant 4





# Функция math.gcd() в Python используется для нахождения наибольшего общего делителя (НОД) целых чисел
# начиная с версии Python 3.5
from math import gcd
print(gcd(54, 24))  # 6
print(gcd(54, 0))  # 54
print(gcd(54, 108, 216))  #  54
print(gcd(0, 0))  # 0


""" Наименьшее общее кратное """
# начиная с версии Python 3.9
from math import lcm
print(lcm(14, 21))  # 42
print(lcm(4, 6, 8))  # 24


# Least Common Multiple (LCM)
# наименьшее натуральное число, которое делится и на «а», и на «b»
a, b = 3, 5
product = a * b

while b:
    a, b = b, a % b
print(product // a)  # 15

""" Наибольшее общее кратное """
def nok(a, b):
    mult = a * b
    while b:
        a, b = b, a % b
    return mult // a
print(nok(a, b))  # 15



""" Перемножить элементы списка """
# Перемножить элементы списка - var 1
from math import prod  # С версии Python 3.8

res = prod([2, 3, 4])  # 24

# Перемножить элементы списка - var 2
from functools import reduce
from operator import mul

res = reduce(mul, [2, 3, 4])  # 24



"""Для исключения лишнего перебора чисел"""
# Поиск ближайшего выше числа n кратное dv
n = 200
dv = 15
b = n - (n % dv) + dv
print(b)  # 210
print(b//15)  # 14


# Поиск ближайшего ниже числа n кратное dv
n = 200
dv = 15
b = n - (n % dv)
print(b)  # 210
print(b//15)  # 14

