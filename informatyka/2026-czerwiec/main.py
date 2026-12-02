def pobierz(sciezka):
    with open(sciezka, 'r') as plik:
        return [line.strip() for line in plik.readlines()]


def zapisz(sciezka, tekst):
    with open(sciezka, 'w') as plik:
        plik.writelines(tekst)


def dopisz(sciezka, tekst):
    with open(sciezka, 'a') as plik:
        plik.writelines(tekst)


def zad3_1():
    lines = pobierz('dane.txt')
    odp = ["Zadanie 3.1:\n"]
    licznik = 0
    for line in lines:
        ostatnia_para = line[0:2]
        for i in range(2, len(line) - 1, 2):
            np_para = line[i:i + 2]
            if ostatnia_para == np_para: licznik += 1
            ostatnia_para = np_para
    odp.append(f'{licznik}\n')
    zapisz('wyniki3.txt', odp)


def czyPierwsza(n):
    if n == 1:
        return False
    zakres = int(n ** 0.5) + 1
    for i in range(2, zakres):
        if n % i == 0:
            return False
    return True


def zad3_2():
    lines = pobierz('dane.txt')
    odp = ["Zadanie 3.2:\n"]
    szukany = ""
    for line in lines:
        for i in range(0, len(line) - 1, 2):
            akt_szukany = line[i:i + 2]
            for j in range(i + 2, len(line) - 1, 2):
                np_para = line[j:j + 2]
                akt_szukany += np_para
                suma = sum([ord(c) for c in akt_szukany])
                if czyPierwsza(suma) and len(akt_szukany) > len(szukany):
                    szukany = akt_szukany

    odp.append(f'{szukany}\n')
    dopisz('wyniki3.txt', odp)


def zad3_3():
    lines = pobierz('dane.txt')
    odp = ["Zadanie 3.3:\n"]
    slownik = {}
    np_pary = []
    for line in lines:
        for i in range(0, len(line) - 1, 2):
            np_para = line[i:i + 2]
            np_pary.append(np_para)
    set_np_par = set(np_pary)
    for item in set_np_par:
        slownik[item] = 0
    for item in np_pary:
        slownik[item] += 1
    slownik = sorted(slownik.items(), key=lambda tuple_duple: tuple_duple[1])
    odp.append(f'{"".join([tuple_duple[0] for tuple_duple in slownik])}\n')
    dopisz('wyniki3.txt', odp)


def zad4_1():
    lines = pobierz('mapa.txt')
    odp = ["Zadanie 4.1:\n"]
    indeks_miasta = 1
    maks_populacja = 0
    for i in range(len(lines)):
        podzielona = lines[i].split(" ")
        if int(podzielona[2]) > maks_populacja:
            maks_populacja = int(podzielona[2])
            indeks_miasta = i + 1
    odp.append(f'{indeks_miasta} {maks_populacja}\n')
    zapisz('wyniki4.txt', odp)


def zad4_2():
    lines = pobierz('mapa.txt')
    odp = ["Zadanie 4.2:\n"]
    koordynaty = []
    min_dlugosc = 1001  # maksymalna odlegosc to np. punkty -250 -250 : 250 250 gdzie d = 1000
    for i in range(len(lines) - 1):
        podzielona1 = lines[i].split(" ")
        for j in range(i + 1, len(lines) - 1):
            podzielona2 = lines[j].split(" ")
            d = abs(int(podzielona1[0]) - int(podzielona2[0])) + abs(int(podzielona1[1]) - int(podzielona2[1]))
            if d == min_dlugosc:
                koordynaty.append((i + 1, j + 1))
            if d < min_dlugosc:
                koordynaty = [(i + 1, j + 1)]
                min_dlugosc = d
    odp.append(f'{min_dlugosc}\n')
    for item in koordynaty:
        odp.append(f'{item[0]} {item[1]}\n')
    dopisz('wyniki4.txt', odp)

def zad4_3():
    lines = pobierz('mapa.txt')
    odp = ["Zadanie 4.3:\n"]
    populacja = 0
    bok_kw = 0
    for x in range(1,250): # x i y bedzie te same bo jak x = 1 to y = 1 bo musi byc kwadrat
        suma = 0
        for item in lines:
            podzielona = item.split(" ")
            if 0 < int(podzielona[0]) < x and 0 < int(podzielona[1]) < x: suma += int(podzielona[2])
        gestosc = suma / x**2
        if gestosc > 2 and x ** 2 > bok_kw ** 2:
            populacja = suma
            bok_kw = x
    odp.append(f'{bok_kw} {populacja}\n')
    dopisz('wyniki4.txt', odp)


zad3_1()
zad3_2()
zad3_3()
zad4_1()
zad4_2()
zad4_3()