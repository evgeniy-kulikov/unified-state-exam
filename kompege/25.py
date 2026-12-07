""" https://kompege.ru/task """
"""
315 
1867 2588 2590 2594 3376 4335 4739 4741 5224 5642 5736 6095 6210 6276 8481 8511 8960 8696 9076 9170
10725 11249 11672 12477 12932 17536 17564 17642 11814 19255
21909 23207 23282 23382 23569 23763 26557 27635 28944 29355 
31130 31134 31161 31231 31369 
"""



"""Взято на мой курс"""
# 315 Джобс 28.09.2020 (Уровень: Средний)
def dv(n):
    r = set()
    for i in range(1, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n // i}
    return r

for n in range(326496, 649632):
    d = dv(n)
    if len(d) >= 140 and not len(d) % 2:
        a = b = 0
        for i in d:
            if i % 2:
                b += 1
            else:
                a += 1
        if a == b:
            print(n, min(i for i in d if i > 1000))
"""
450450 1001
589050 1050
630630 1001
"""


""" Взято на мой курс """
# 1867 Основная волна 2021 (Уровень: Базовый)
def dv(n):
    r = set()
    for i in range(9, int(n**0.5 + 1)):  # число, оканчивающееся на 8, при этом этот делитель не равен 8
        if not n % i:
            r |= {i, n // i}
    return r

c = 5
for n in range(500_001, 10**10):
    d = dv(n)
    res = [i for i in d if i % 10 == 8]
    if res:
        print(n, min(res))
        c -= 1
    if not c:
        break
"""
500002 178
500004 18
500016 48
500018 58
500020 4348
"""


# 2588 (Уровень: Базовый)
def dv(n):
    r = set()
    for i in range(1, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n //i}
    return sorted([i for i in r if not i % 2], reverse=True)

for n in range(190226, 190261):
    d = dv(n)
    if len(d) == 4:
        print(*d[:2])
"""
190226 838
190234 17294
190238 2606
190252 95126
190258 758
"""


# 2590 (Уровень: Базовый)
for n in range(6080068, 6080177):
    if all(n % i for i in range(2, int(n**0.5 + 1))):
        print(n)
"""
6080069
6080131
6080141
6080147
6080149
6080153
6080161
"""


# 2594 (Уровень: Гроб) 🌶️🌶️🌶️
def dv(n):
    r = set()
    for i in range(1, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n // i}
    return r

for n in range(113_000_000, 114_000_001, 2):
    p = n // 2  # эти две строчки очень сильно
    if  int(p**0.5)**2 == p:  # ускоряют код (логику не понял)
        d = dv(n)
        r = sorted(i for i in d if not i % 2)
        if len(r) == 3:
            print(n, r[1])
"""
113010578 15034
113191058 15046
113371682 15058
113612738 15074
113733362 15082
113914418 15094
113974802 15098
"""


"""Взято на мой курс"""
# 3376 Джобс 22.04.2022 (Уровень: Базовый)
from fnmatch import *
for n in range(0, 123456790, 21):
    if fnmatch(str(n), '1*5*9'):
        if all(a < b for a, b in zip(str(n), str(n)[1:])):
            print(n, n//21)
"""
12579 599
123459 5879
134589 6409
1234569 58789
1356789 64609
"""


"""Взято на мой курс"""
# 4335 Пробный 06.2022 /dev/inf advanced (Уровень: Базовый)
def dv(n):
    r = set()
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n//i}
    return r

def prime(n):
    return all(n % i for i in range(2, int(n ** 0.5 + 1)))

c = 5
for n in range(960_000, 10**6):
    d = dv(n)
    simple = [i for i in d if prime(i) and i // 10 % 10 == 3]
    if len(simple) >= 3:
        print(n, sum(simple))
        c -= 1
    if not c:
        break
"""
960063 119
960066 799
960102 389
960219 299
960227 609
"""


""" Взято на мой курс """
# 5224 (Уровень: Средний)
from fnmatch import *
for n in range(10**5):  # int((10**10)**0.5) == 10**5
    if fnmatch(str(n**2), '4*1?009'):
        print(n, n**2)
"""
2003 4012009
6497 42211009
63997 4095616009
64997 4224610009
69003 4761414009
"""


# 5642 (Уровень: Средний)
from fnmatch import *
def dv(n):
    r = set()
    for i in range(1, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n // i}
    return r

c = 5
for n in range(500_001, 10**10):
    d = dv(n)
    res = [i for i in d if fnmatch(str(i), '*1?3')]
    if len(res) == 3:
        d.remove(n)  # не считая самого числа❗
        print(n, max(d))  # максимальй делитель из ВСЕХ❗ (кроме самого числа)
        c -= 1
    if not c:
        break
"""
500786 250393
501963 167321
503006 251503
503217 167739
506142 253071
"""


"""Взято на мой курс"""
# 5736 (Уровень: Средний)
def dv(n):
    r = set()
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n // i}
    return max(r)

c = 5
for n in range(10**9, 10**10):
    if str(n) == str(n)[::-1]:
        r = dv(n)
        if not r % 7:
            c -= 1
            print(n, r)
        if not c:
            break
"""
1001771001 333923667
1002002001 334000667
1003003001 143286143
1004774001 334924667
1005005001 335001667
"""



# 6095 /dev/inf 02.2023 (Уровень: Базовый) 🌶️🌶️🌶️
from fnmatch import fnmatch
# Маска кончается на 7424 — такие числа идут с шагом 10 000, перебираем только их.
for n in range(7424, 10 ** 8 + 1, 10_000):
    if fnmatch(str(n), '*15*7424'):
        ls = []
        for d in (111, 113, 127):
            if not n % d:
                ls.append(d)
        if len(ls) == 1:  # ровно на одно
            print(n, n // ls[0])

# variant (формируем только числа из маски)
res = set()  # когда i==k получаютя дубли
alf = [[''], [*map(str, range(10))], [*map(str, range(10, 100))]]
for a in range(3):
    for b in range(3 - a):
        num = [f'{i}15{k}7424' for i in alf[a] for k in alf[b]]  # когда i==k получаютя дубли
        for i in num:
            r = [not int(i) % k for k in (111,113,127)]
            if sum(r) == 1:
                res |= {(int(i), (111,113,127)[r.index(True)])}
[print(n, n // d) for n, d in sorted(res)]
"""
1587424 14048
15147424 134048
15227424 137184
15457424 121712
28157424 221712
85157424 767184
"""


""" Взято на мой курс """
# 6210 (Уровень: Средний)
from fnmatch import *
def dv(n):
    r = set()
    for i in range(1, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n//i}
    return r

for n in range(53, 10**7, 53):
    if fnmatch(str(n), '*2?2*') and str(n) == str(n)[::-1]:
        r = dv(n)
        if len(r) > 30:
            print(n, sum(r))
"""
212212 508032
2527252 5588352
4282824 13789440
4626264 11787120
8125218 19595520
8824288 19908504
"""


# 6276 Danov2302 (Уровень: Средний)
from fnmatch import *
for n in range(0, 2*10**9, 2023):
    if fnmatch(str(n), '1?1?1?1*1') and sum(map(int, str(n))) == 22:
        print(n)
"""
19131511
1012141291
1319111311
1516111051
"""



#  8481 (Уровень: Базовый)
from fnmatch import fnmatch as f
for n in range(0, 82000000, 237):
    if f(str(n), '81?2*80') and not f(str(n), '*9*'):
        print(n, n // 237)
"""
815280 3440
8162280 34440
81324180 343140
81727080 344840
81821880 345240
"""


# 8511 Апробация 17.05 (Уровень: Базовый)
from fnmatch import *
for n in range(0, 10**8+1, 253):
    if fnmatch(str(n), '12??15*6'):
        print(n, n//253)
"""
1278156 5052
12531596 49532
12741586 50362
12951576 51192
"""


""" Взято на мой курс """
# 8960 Джобс 02.06.2023 (Уровень: Базовый)
from fnmatch import *
def dv(n):
    r = set()
    for i in range(1, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n//i}
    return sum(r)

c = 5
for n in range(500_000, 10**10):
    d = dv(n)
    if fnmatch(str(d), '*7?'):
        print(n, d)
        c -= 1
    if not c:
        break
"""
500001 666672
500048 968874
500069 500070
500079 666776
500114 750174
"""


# 8696 (Уровень: Средний)
from fnmatch import *
def dv(n):
    r = set()
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n//i}
    return sum(r)

def prime(n):
    return all(n % i for i in range(2, int(n ** 0.5 + 1)))

c = 5
for n in range(1273547, 10**10):
    m = dv(n)
    if m and prime(m % 100_000):
        print(n, m)
        c -= 1
    if not c:
        break
"""
1273566 1637537
1273570 1139869
1273578 1287317
1273582 651769
1273590 2225609
"""


# 9076 Danov2306 (Уровень: Базовый)
from fnmatch import *
for n in range(0, 10**9, 2023):
    r = sum(map(int, str(n)))
    if r < 20 and not r % 7:
        if fnmatch(str(n), '20*13_(23)'):
            print(n)
"""
2023
204323
2025023
20232023
202302023
"""


# 9170 (Уровень: Средний)
from fnmatch import *
def dv(n):
    r = set()
    for i in range(1, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n//i}
    return r

for n in range(10**6-1, 0, -1):
    d = [*dv(n)]
    if len(d) >= 24:
        d_24 = [i for i in d if fnmatch(str(i), '4*')]
        if len(d_24) == 24:
            print(n, max(d_24))
            break  # результат всего один (+ долгий перебор)
"""
997920 498960
"""





# 10725 (Уровень: Средний)
from fnmatch import *
def dv(n):
    r = set()
    for i in range(1, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n//i}
    return r

c = 7
for n in range(65_000, 10**10):
    if fnmatch(str(n), '6*97*5?'):
        d = dv(n)
        even = [i for i in d if not i % 2]
        if len(even) >= 4:
            print(n, sum(even))
            c -= 1
    if not c:
        break
"""
69750 129792
69752 122080
69756 139536
69758 75152
609750 1103232
609752 1291248
609754 630840
"""


""" Взято на мой курс """
# 11249 (Уровень: Базовый)
# ✅ Без fnmatch ✅
for n in range(0, 8 * 10**9, 9627):
    s = str(n)
    if s[0] == '7' and '61' in s[1:-3] and s[-3:] == '331':
        print(n, n // 9627)

from fnmatch import *
for n in range(0, 8 * 10**9, 9627):
    if fnmatch(str(n), '7*61*331'):
        print(n, n // 9627)
"""
706169331 73353
7069616331 734353
7406561331 769353
7416188331 770353
7618355331 791353
7676117331 797353
"""


""" Взято на мой курс """
# 11672 (Уровень: Базовый)
from fnmatch import *
for n in range(21025, 10**10, 21025):
    if fnmatch(str(n), '12*34?5'):
        even = sum(i in '02468' for i in str(n))
        odd = sum(i in '13579' for i in str(n))
        if even == odd:
            print(n, n // 21025)

# Variant
from itertools import  *
alf = [''.join(i) for l in range(5) for i in product('0123456789', repeat=l)]
for a in alf:
    for b in '0123456789':
        n = int(f'12{a}34{b}5')
        if not n % 21025:
        # if n <= 10**10 and not n % 21025:
            if sum(int(i) % 2 for i in str(n)) == sum(int(i) % 2 == 0 for i in str(n)):
                print(n , n//21025)
"""
1214803475 57779
1233263425 58657
1240033475 58979
1241673425 59057
1258493425 59857
1265263475 60179
1283723425 61057
"""


""" Взято на мой курс """
# 12477 PRO100 ЕГЭ 29.12.13_(23) (Уровень: Средний)
from fnmatch import *
for n in range(301111, 4_000_000):
    if fnmatch(str(n), '3?1111*'):
        if all(n % i for i in range(2, int(n**0.5 + 1))):
            print(n)
"""
311111
361111
3011117
3011119
3311117
3611119
3811117
3911111
"""


# 12932 PRO100 ЕГЭ 26.01.24 (Уровень: Базовый)
from fnmatch import *
for n in range(0, 1930000000, 2024):
    if fnmatch(str(n), '1?2*4'):
        if int(n**0.5) == n**0.5:
            print(n, n // 2024)
"""
1024144 506
1327290624 655776
1721586064 850586
"""


""" Взято на мой курс """
# 17536 Основная волна 07.06.24 (Уровень: Средний)
def f(n):
    r = set()
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n // i}
    return sorted(r)

c = 5
for n in range(800_000, 10**10):
    d = f(n)
    if d:
        m = d[0] + d[-1]
        if m % 10 == 4:
            print(n, m)
            c -= 1
    if not c:
        break
"""
800004 400004
800009 114294
800013 266674
800024 400014
800033 61554
"""


# 17564 Основная волна 08.06.24 (Уровень: Средний)
def dv(n):
    r = set()
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n // i}
    return r

c = 5
for n in range(700_000, 10**10):
    r = dv(n)
    if r:
        m = min(r) + max(r)
        if m % 10 == 4:
            print(n, m)
            c -= 1
    if not c:
        break
"""
700004 350004
700009 41194
700023 233344
700024 350014
700044 350024
"""


# 11814 (Уровень: Средний)
from fnmatch import *
for n in range(0, 22*10**8, 1777):
    if fnmatch(str(n), '21???68?79'):
        print(n, n // 1777)
""""""
# quick work
dv, a = 1777, 2100068079  # a минимальное число маски
a = a + (dv - a % dv) # минимальное стартовое число одходящее маске и кратное 1777
for x in range(a, 22*10**8, dv):
    if fnmatch(str(x), '21*68?79'):
        print(x, x // dv)
"""
2110768579 1187827
2135468879 1201727
2137068179 1202627
2161768479 1216527
2186468779 1230427
2188068079 1231327
"""


""" Взято на мой курс """
# 17642 Основная волна 19.06.24 (Уровень: Базовый)
def dv(n):
    r = set()
    for i in range(10, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n //i}
    return [i for i in r if i % 10 == 9]

c = 5
for n in range(800000, 10**10):
    d = dv(n)
    if d:
        print(n, min(d))
        c -= 1
    if not c:
        break
"""
800001 309
800003 47059
800004 409
800006 269
800007 39
"""


# 19255 ЕГКР 21.12.24 (Уровень: Базовый)
from fnmatch import *
# for n in range(0, 10**10, 18579):
for n in range(0, 6*10**9, 18579):
    if fnmatch(str(n), '54?1?3*7'):
        print(n, n // 18579)
"""
545163597 29343
5411932647 291293
5421036357 291783
5451134337 293403
5461538577 293963
5481232317 295023
5491636557 295583
"""





# 21909 Открытый вариант 2025 (Уровень: Базовый)
def dv(n):
    r = set()
    for i in range(1, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n // i}
    return sum(r)

c = 5
for n in range(500_000, 10**10):
    r = dv(n)
    if r % 10 == 6:
        c -= 1
        print(n, r)
    if not c:
        break
"""
500032 1070356
500035 606816
500039 501456
500050 949716
500052 1333696
"""


# 23207 Основная волна 10.06.25(Уровень: Средний)
from itertools import combinations
def f(n):
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]  # само число простое
# def f(n):  # вариант
#     d = [n]
#     for i in range(2, int(n**0.5 + 1)):
#         while not n % i:
#             d.append(i)
#             n //= i
#     if n:  # само число простое
#         d.append(n)
#     return d

c = 5
for n in range(1_324_728, 10**10):
    m = f(n)
    if len(m):  # только из состава простых множителей числа, или достаточно одного ???
        m = [i for i in m if str(i).count('5') == 1]
        if len(m) > 1:
            for a, b in combinations(m, 2):
                if a * b == n:
                    print(n, max(a, b))
                    c -= 1
                    break
    if not c:
        break
"""
1324795 264959
1324801 1151
1324903 2543
1325015 265003
1325029 5279
"""



# 23282 Основная волна 11.06.25 (Уровень: Средний)
def f(n):
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]

c = 5
for n in range(5_400_001, 10**10):
    m = f(n)
    if len(m) > 1:
        m = min(m) + max(m)
        if m > 60_000 and str(m) == str(m)[::-1]:
            print(n, m)
            c -= 1
    if not c:
        break
"""
5400042 900009
5400420 90009
5400866 158851
5406116 1351531
5406420 90109
"""


# 23382 Резервный день 19.06.25 (Уровень: Средний)
def dv(n):
    r = set()
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            r |= {i, n // i}
    return r

def smpl(n):
    s = [n % i for i in range(2, int(n**0.5 + 1))]
    return all(n % i for i in range(2, int(n**0.5 + 1)))

c = 5
for n in range(6_651_220, 10**10):
    if not c:
        break
    r = dv(n)
    res = [i for i in r if smpl(i) and str(i).count('2')]
    if res:
        if min(res) * max(res) == n:  # ❓ число может быть только из такого варианта 🤔
            c -= 1
            print(n, max(res))

# Вариант
c = 5
for n in range( 6_651_220, 10**10):
    if not c:
        break
    dv_num = dv(n)
    if dv_num:
        d = [i for i in dv_num if smpl(i) and str(i).count('2')]
        if d:
            for p in product(d, repeat=2):
                if p[0] * p[1] == n:  # ✔️ Так точно найдем
                    print(n, max(p))
                    c -= 1
                    break
"""
6651241 2579
6651262 3325631
6651286 3325643
6651314 3325657
6651347 289189
"""


# 23569 Пересдача 03.07.25 (Уровень: Средний)
from itertools import combinations
def f(n):
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]

c = 5
for n in range(6_086_056, 10**10):
    m = f(n)
    if len(m):  # только из состава простых множителей числа, или достаточно одного ???
        m = [i for i in m if str(i).count('6') == 1]
        if len(m) > 1:
            for a, b in combinations(m, 2):
                if a * b == n:
                    print(n, max(a, b))
                    c -= 1
                    break
    if not c:
        break
"""
6086089 2467
6086161 3673
6087281 9467
6087317 36451
6087727 2683
"""


# 23763 Демоверсия 2026 (Уровень: Базовый)
def dv(n):
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return i + n // i  # ✅ первыми находятся мин. и макс. делители. Другие уже не нужны ❗❗❗
c = 5
for n in range(800_001, 10**10):
    m = dv(n)
    if m and m % 10 == 4:
        print(n, m)
        c -= 1
    if not c:
        break
"""
800004 400004
800009 114294
800013 266674
800024 400014
800033 61554
"""


# 26557 Апробация 14.05.26(Уровень: Базовый)
def f(n):
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]  # само число простое

c = 5
for n in range(7_800_001, 10**10):
    if not c: break
    m = set(f(n))  # различных простых делителей ❗❗❗
    if len(m):
        d = min(m) + max(m)
        if d % 100 == 63 and not d % len(m):
            print(n, d)
            c -= 1
"""
7800610 780063
7801042 8463
7801312 1863
7801916 8163
7802032 69663
"""


# 27635 Апробация 04.03.26(Уровень: Базовый)
from fnmatch import fnmatch
for n in range(171, 20_000_000, 171):
    if fnmatch(str(n), '1*23??56'):
        print(n, n // 171)
"""
1237356 7236
10231956 59836
12232656 71536
14233356 83236
16234056 94936
18234756 106636
"""


# 28944 ЕГКР 18.04.26 (Уровень: Базовый)
# раздожить число на простые множители ✅
def mul(n):
	d = []
	for i in range(2, int(n**0.5 + 1)):
		while not n % i:
			d.append(i)
			n //= i
	if n > 1:
		d.append(n)
	return d

c = 5
for n in range(8_996_452, 10**10):
    div = mul(n)
    if len(div) == 2 and all(str(i).count('3') == 2 for i in div):
        print(n, div[1])
        c -= 1
    if not c:
        break
"""
9001609 24133
9002887 38639
9006149 38653
9012167 3853
9012373 23531
"""


# 29355 Открытый вариант 2026(Уровень: Базовый)
from fnmatch import fnmatch
for n in range(9874, 10**10, 9874):
    if fnmatch(str(n), '89*6?7?9?'):
        print(n, n // 9874)
"""
8901677598 901527
8905627198 901927
8912617990 902635
8941667298 905577
8952607690 906685
8970607992 908508
8988647790 910335
"""



# 31130 Основная волна 18.06.26(Уровень: Средний)
from itertools import combinations
def f(n):
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]

c = 5
for n in range(2_626_695_891, 10**10):
    if not c: break
    m = f(n)
    m = [i for i in m if str(i).count('67') == 1]
    if m:
        for a, b, in combinations(m, 2):
            if a * b == n:
                print(n, min(a, b))
                c -= 1
"""
2626696861 6793
2626700987 1567
2626704089 167
2626711691 2267
2626713493 67
"""



# 31134 Основная волна 18.06.26(Уровень: Средний)
def f(n):
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]

c = 5
for n in range(8_007_494_155, 10**10):
    if not c: break
    m = f(n)
    if m:
        m = min(m) + max(m)
        if m > 80_000 and len(f(m)) == 1 and str(m).count('567') == 1:
            print(n, m)
            c -= 1
"""
8007495062 615679
8007495772 5671033
8007531302 856789
8007532410 5679103
8007559070 1567039
"""



# 31161 Основная волна 19.06.26(Уровень: Средний)
def f(n):
    """ разложить число на простые множители (делители) """
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]

def smpl(n):
    return all(n % i for i in range(2, int(n**0.5 + 1)))

c = 5
for n in range(8_117_600_757, 10**10):
    d = f(n)
    m = max(d) - min(d)
    # if m and smpl(m) and str(m).count('1') >= 4:
    if m and len(f(m)) == 1 and str(m).count('1') >= 4:  # простое число через f(n)
        print(n, m)
        c -= 1
    if not c:
        break
"""
8117601578 1117817
8117603854 11117
8117607130 811760711
8117608904 1014701111
8117611292 111119
"""


# 31231 Резерв 22.06.26(Уровень: Средний)
from itertools import combinations
def f(n):
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]

c = 5
for n in range(1_104_285_718, 10**15):
    if not c: break
    m = f(n)
    m = [i for i in m if str(i).count('16') == 1]
    if len(m):
        for a, b in combinations(m, 2):
            if a * b == n:
                print(n, min(a, b))
                c -= 1
                break
"""
1104293251 16691
1104315547 1669
1104332237 1669
1104342251 1669
1104352547 163
"""


# 31369 Пересдача 08.07.26(Уровень: Средний)
from itertools import combinations
def f(n):
    for i in range(2, int(n**0.5 + 1)):
        if not n % i:
            return [i] + f(n // i)
    return [n]

c = 5
for n in range(2_726_695_892, 10**12):
    if not c: break
    m = f(n)
    m = [i for i in m if str(i).count('67') == 1]
    if len(m):
        for a, b in combinations(m, 2):
            if a * b == n:
                print(n, min(a, b))
                c -= 1
                break
"""
2726706667 6703
2726714689 967
2726723191 51767
2726723341 16267
2726730289 67
"""
