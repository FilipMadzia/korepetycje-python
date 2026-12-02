from licznik import Licznik

l = Licznik(5)
l.zwieksz(3)
print(l.wartosc)

print(l.__dict__)

l._Licznik__wartosc = 20

print(l.wartosc)