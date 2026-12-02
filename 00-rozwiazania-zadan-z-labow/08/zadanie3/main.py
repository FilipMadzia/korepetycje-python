from licznik import Licznik

l = Licznik(5)
l2 = Licznik()

print(Licznik.liczba_licznikow)

print(Licznik.MAKS)
Licznik.MAKS = 10
print(Licznik.MAKS)

print("l.MAKS")
l.MAKS = 3
print(Licznik.MAKS)
print(l.MAKS)
print(l2.MAKS)