from konto import Konto

k1 = Konto("Cezary Baryka", 100)
k2 = Konto("Hipolit Wieloslawski", 500)

print(k1.wplac(40))
print(k1.saldo)

print(k1.wyplac(1000))
k1.wplac(-10)
print(k1.saldo)

print(f"Nr konta k1: {k1.nr_konta}")
print(f"Nr konta k2: {k2.nr_konta}")

k2.wplac(100)
k2.wyplac(60)
k2.wplac(10)
k2.wyplac(300)
for akcja in k2.historia:
    print(akcja)

k1.wlasciciel = ""
print(k1.wlasciciel)

k3 = Konto.promocyjne("Stanislaw Wokulski")
print(k3.saldo)

print(Konto.suma_srodkow)