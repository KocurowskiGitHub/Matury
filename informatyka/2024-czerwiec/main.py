from collections import Counter
# Zadanie 1.2
# zrobione nie optymalnie ale przeze mnie


def wyznacz_cyfre(w,k,n):
    potega = 1
    liczba = 1
    while liczba <= n:
        potega += 1
        liczba *= 2
    potega -= 1
    liczba_bin = [0] * potega
    dl_bin = potega
    x = 0
    while n > 0:
        liczba = 1
        l = 0
        while l < potega-1:
            liczba *= 2
            l += 1
        if n // liczba != 0:
            liczba_bin[x] = 1
            n -= (n // liczba) * liczba
        x += 1
        potega -= 1
    reszta = (w * k - 1) % dl_bin
    cyfra = liczba_bin[reszta]
    return cyfra

#print(wyznacz_cyfre(5,3,16))
#print(wyznacz_cyfre(5,3,19))
#print(wyznacz_cyfre(4,5,179))

# Funkcje pomocne
def pobierz(sciezka):
    with open(sciezka,"r") as plik:
        return [line.strip() for line in plik.readlines()]

def zapisz(sciezka,linie):
    with open(sciezka,"w") as plik:
        plik.writelines(linie)

def dopisz(sciezka,linie):
    with open(sciezka,"a") as plik:
        plik.writelines(linie)

# Zadanie 3.1
def zad3_1():
    linie = pobierz("slowa.txt")
    Odp = ["Zadanie 3.1\n"]
    licznik = 0
    for linia in linie:
        for i in range(len(linia)-2):
            akt_litera = linia[i]
            pozniejsza_litera = linia[i+2]
            if akt_litera == "k" and pozniejsza_litera == "t":
                licznik += 1
    Odp.append(f"{licznik}\n")
    zapisz("wyniki3.txt",Odp)


zad3_1()


# Zadanie 3.2
def zad3_2():
    linie = pobierz("slowa.txt")
    Odp = ["Zadanie 3.2\n"]
    licznik = 0
    najdluzsze_slowo = ""
    indeks_a = ord("a")
    indeks_z = ord("z")
    for linia in linie:
        zakodowana = ""
        for litera in linia:
            indeks_litery = ord(litera)
            if indeks_litery + 13 > indeks_z:
                zakodowana += chr(indeks_a - 1 + (indeks_litery + 13) % indeks_z)
            else:
                zakodowana += chr(indeks_litery + 13)
            if linia == zakodowana[::-1]:
                licznik += 1
                if len(linia) > len(najdluzsze_slowo):
                    najdluzsze_slowo = linia
    Odp.append(f"{licznik}\n{najdluzsze_slowo}\n")
    dopisz("wyniki3.txt",Odp)


zad3_2()

# Zadanie 3.3

def zad3_3():
    linie = pobierz("slowa.txt")
    Odp = ["Zadanie 3.3\n"]
    slowa = []
    for linia in linie:
        licznik = Counter(linia)
        dl_linii = len(linia)
        for wartosc in licznik.values():
            if wartosc >= dl_linii/2:
                slowa.append(linia)
                break
    Odp.append(f"{"\n".join(slowa)}\n")
    dopisz("wyniki3.txt",Odp)


zad3_3()

# Zadanie 4.2

def zad4_2():
    Odp = ["Zadanie 4.2\n"]
    odbiorcy = pobierz("odbiorcy.txt")
    zbiorOdbiorcow = set(odbiorcy)
    Odp.append(f"{len(odbiorcy)-len(zbiorOdbiorcow)}\n")
    zapisz("wyniki4.txt",Odp)


zad4_2()

# Zadanie 4.3

def zad4_3():
    Odp = ["Zadanie 4.3\n"]
    odbiorcy = [int(odbiorca) for odbiorca in pobierz("odbiorcy.txt")]
    slownik = {}
    # Runda 1
    # slownik [ nrPakietu ] = komputer
    for i in range(len(odbiorcy)):
        odbiorca = odbiorcy[i]
        slownik[i + 1] = odbiorca
    # Rundy 2+
    nrRundy = 1
    nrPakietu = 0
    while True:
        for pakiet,komputer in slownik.items():
            if pakiet == komputer:
                nrPakietu = pakiet
                break
        if nrPakietu != 0:
            break
        for pakiet in slownik.keys():
            komputer = slownik[pakiet]
            slownik[pakiet] = odbiorcy[komputer - 1]
        nrRundy += 1
    Odp.append(f"{nrRundy} {nrPakietu}\n")
    dopisz("wyniki4.txt", Odp)


zad4_3()


# Zadanie 4.4

def zad4_4():
    Odp = ["Zadanie 4.4\n"]
    odbiorcy = [int(odbiorca) for odbiorca in pobierz("odbiorcy.txt")]
    slownik = {}
    # Runda 1
    # slownik [ nrPakietu ] = komputer
    for i in range(len(odbiorcy)):
        odbiorca = odbiorcy[i]
        slownik[i + 1] = odbiorca
    licznik = Counter(slownik.values())
    Odp.append(f"{licznik.most_common(1)[0][1]} ")
    # Rundy 2-8
    for nrRundy in range(2,9):
        for pakiet in slownik.keys():
            komputer = slownik[pakiet]
            slownik[pakiet] = odbiorcy[komputer-1]
        if nrRundy in [2,4,8]:
            licznik = Counter(slownik.values())
            Odp.append(f"{licznik.most_common(1)[0][1]} ")
    Odp.append("\n")
    dopisz("wyniki4.txt",Odp)


zad4_4()