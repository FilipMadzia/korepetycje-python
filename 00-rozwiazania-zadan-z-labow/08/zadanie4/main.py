from prostokat import Prostokat

k = Prostokat.kwadrat(5)
print(k.czy_kwadrat(), k.pole)

print(Prostokat.czy_poprawny_bok(-1))
print(k.czy_poprawny_bok(-1))

print(k.opis())