# Zad 1
def skroc(x):
    if len(x) == 1:
        return 0
    return int(x[0:-1])
def dopisz(x):
    if x == "0":
        return 0
    return int(f'{x}0')
def ostatnia(x):
    return int(x[-1])

globals()["iloscWykonan"] = 0
globals()["iloscW=W+a"] = 0
def f(a,b):
    globals()["iloscWykonan"] += 1
    if b == 0:
        return 0
    k = ostatnia(str(b))
    w = f(a,skroc(str(b)))
    w = dopisz(str(w))
    while k > 0:
        w = w + a
        globals()["iloscW=W+a"] += 1
        k = k - 1
    return w

print(f(42,2))
print(f(4,125))
print(f(103,104))
print("----------------")

# Zad 1_2
globals()["iloscWykonan"] = 0
f(987654321, 123456789)
print(globals()["iloscWykonan"])
print("----------------")
# Zad 1_3
globals()["iloscW=W+a"] = 0
f(2024,1000)
print(globals()["iloscW=W+a"])
globals()["iloscW=W+a"] = 0
f(2024,1234)
print(globals()["iloscW=W+a"])

# Zad 2_1
def ciecie_na_polowe(k):
    temp = k
    dlugosc = 0
    while temp > 0:
        temp //= 10
        dlugosc += 1
    i = 0
    a = 0
    b = 0
    while i < (dlugosc/2):
        zpotegowane = 1
        potega = 1
        while potega <= i:
            zpotegowane *= 10
            potega += 1
        b += k % 10 * zpotegowane
        k//= 10
        i += 1
    i = 0
    while i < (dlugosc/2):
        zpotegowane = 1
        potega = 1
        while potega <= i:
            zpotegowane *= 10
            potega += 1
        a += k % 10 * zpotegowane
        k //= 10
        i += 1
    return a,b


# print(ciecie(123456))
# print(ciecie(120056))

#
# Do przyszłych zadan i/o
#
def pobierz(sciezka):
    with open(sciezka,"r") as plik:
        return [line.strip() for line in plik.readlines()]

def zapisz(sciezka,tekst):
    with open(sciezka,"w") as plik:
        plik.writelines(tekst)

# Zad 2_2

# dla zadania mozna byloby sprawdzic jezeli wogole jest liczba zamiast liczyc
# nwd (zas dalem tutaj NWD, jako przypomnienie robienia NWD w algorytmie)
def NWD(a,b):
    dlugoscPetli = (a if a<=b else b) + 1
    dzielnik = 1
    for i in range(2,dlugoscPetli):
        if a % i == 0 and b % i == 0:
            dzielnik = i
    return dzielnik


def zad2_2():
    lines = pobierz("liczby1.txt")
    Odp = ["Zadanie 2.2:\n"]
    ilosc = 0
    for line in lines:
        a,b = ciecie_na_polowe(int(line))
        if NWD(a,b) == 1:
            ilosc += 1
    Odp.append(f'{ilosc}\n')
    zapisz("wyniki2_2.txt",Odp)

zad2_2()

# Zad 2_3

def ciecia(k):
    Odpowiedzi = []
    k = str(k)
    for i in range(len(k)-1):
        a = int(k[0:i+1])
        b = int(k[i+1:len(k)])
        Odpowiedzi.append((a,b))
    return Odpowiedzi

def zad2_3():
    lines = pobierz("liczby2.txt")
    Odp = ["Zadanie 2.3:\n"]
    liczba = 0
    maksStopien = 0
    for line in lines:
        ilosc_ciec = 0
        linia = int(line)
        wszystkie_ciecia = ciecia(linia**2)
        for ciecie in wszystkie_ciecia:
            if ciecie[0] + ciecie[1] <= linia:
                ilosc_ciec += 1
        if ilosc_ciec > maksStopien:
            maksStopien = ilosc_ciec
            liczba = linia
    Odp.append(f'{maksStopien}\n{liczba}\n')
    zapisz("wyniki2_3.txt",Odp)

zad2_3()

# Zad 3_1
def zad3_1():
    line = pobierz("dane.txt")[0]
    Odp = ["Zadanie 3.1:\n"]
    ilosc = 0
    akt_liczba = []
    for i in range(len(line)):
        if not line[i].isdigit():
            akt_liczba = []
            continue
        akt_liczba.append(line[i])
        if len(akt_liczba) == 2 and akt_liczba[0] == '5' and akt_liczba[1] == '0':
            ilosc += 1
    Odp.append(f'{ilosc}\n')
    zapisz("wyniki3_1.txt",Odp)

zad3_1()

# Zad 3_2

def zad3_2():
    line = pobierz("dane.txt")[0]
    Odp = ["Zadanie 3.2:\n"]
    maks_liczba = 0
    maks_liczba_wystapien = 0
    slownik = {0: 0, 1: 0, 2: 0, 3: 0, 4: 0, 5: 0, 6: 0,7: 0, 8: 0, 9: 0}
    for i in range(len(line)):
        if not line[i].isdigit():
            continue
        akt_liczba = line[i]
        slownik[int(akt_liczba)] += 1
    for klucz,wartosc in slownik.items():
        if wartosc > maks_liczba_wystapien:
            maks_liczba_wystapien = wartosc
            maks_liczba = klucz
    Odp.append(f'{maks_liczba}\n{maks_liczba_wystapien}\n')
    zapisz("wyniki3_2.txt", Odp)

zad3_2()

# Zad 3_3
def zad3_3():
    line = pobierz("dane.txt")[0]
    Odp = ["Zadanie 3.3:\n"]
    nr_telefonow = []
    akt_liczba = ""
    for i in range(len(line)):
        if not line[i].isdigit():
            akt_liczba = ""
            continue
        akt_liczba += line[i]
        if len(akt_liczba) == 10 and akt_liczba[0] == '5':
            nr_telefonow.remove(akt_liczba[0:9])
        if len(akt_liczba) == 9 and akt_liczba[0] == '5':
            nr_telefonow.append(akt_liczba)
    Odp.append("".join([f'{nr}\n' for nr in nr_telefonow]))
    zapisz("wyniki3_3.txt", Odp)

zad3_3()

# Zad 3_4

def zad3_4():
    line = pobierz("dane.txt")[0]
    Odp = ["Zadanie 3.4:\n"]
    nr_telefonow = []
    akt_liczba = ""
    for i in range(len(line)):
        if not line[i].isdigit():
            akt_liczba = ""
            continue
        akt_liczba += line[i]
        if len(akt_liczba) == 10:
            nr_telefonow.remove([akt_liczba[0:9],len(set(akt_liczba[0:9]))])
        if len(akt_liczba) == 9:
            nr_telefonow.append([akt_liczba[0:9],len(set(akt_liczba[0:9]))])
    min_ilosc_roznych_cyfr = 9
    liczby_spelniajace_warunek = []
    for i in range(len(nr_telefonow)):
        if nr_telefonow[i][1] < min_ilosc_roznych_cyfr:
            min_ilosc_roznych_cyfr = nr_telefonow[i][1]
            liczby_spelniajace_warunek = [nr_telefonow[i][0]]
        if nr_telefonow[i][1] == min_ilosc_roznych_cyfr:
            liczby_spelniajace_warunek.append(nr_telefonow[i][0])
    Odp.append("".join([f'{nr}\n' for nr in set(liczby_spelniajace_warunek)]))
    zapisz("wyniki3_4.txt", Odp)

zad3_4()