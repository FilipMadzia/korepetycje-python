# Klasy i Obiekty w Pythonie

Programowanie obiektowe (OOP – *Object-Oriented Programming*) to paradygmat programowania, w którym kod organizuje się wokół **obiektów** łączących w sobie dane (atrybuty) oraz zachowania (metody).

---

## 1. Do czego używa się klas i obiektów?

* **Modelowanie rzeczywistości:** Pozwalają odwzorować rzeczywiste byty w kodzie (np. `Użytkownik`, `Samochód`, `Zamówienie`, `Produkt`).
* **Organizacja i porządek (Enkapsulacja):** Grupują powiązane ze sobą zmienne i funkcje w jednym miejscu, zamiast rozrzucać je po całym programie.
* **Wielokrotne użycie kodu (DRY – *Don't Repeat Yourself*):** Raz napisana klasa służy jako szablon do tworzenia tysięcy niezależnych obiektów.
* **Łatwiejsze utrzymanie i rozbudowa:** Dzięki mechanizmom takim jak *dziedziczenie*, można tworzyć nowe klasy na bazie już istniejących, bez konieczności przepisywania kodu.

---

## 2. Klasa vs Obiekt – podstawowa różnica

* **Klasa (`class`)** – to **szablon**, przepis lub projekt architektoniczny. Definiuje, jakie cechy i zachowania będzie miał dany byt, ale sama w sobie nie jest konkretnym bytem.
* **Obiekt (instancja)** – to **konkretny egzemplarz** utworzony na podstawie klasy. Na podstawie jednego projektu domu (klasy) można wybudować wiele konkretnych domów (obiektów), różniących się np. kolorem elewacji.

---

## 3. Jak tworzy się klasę i obiekty?

Klasę definiujemy za pomocą słowa kluczowego `class`. Nazwy klas w Pythonie piszemy zgodnie z konwencją **PascalCase** (każde słowo z wielkiej litery, bez podkreśleń).

```python
# Definicja prostej klasy
class Pies:
    pass  # Słowo kluczowe oznaczające pusty blok kodu

# Tworzenie obiektów (instancji) klasy
reksio = Pies()
azor = Pies()
```

---

## 4. Konstruktor (`__init__`) i słowo kluczowe `self`

Konstruktor to specjalna metoda, która uruchamia się **automatycznie** w momencie tworzenia nowego obiektu. Służy do nadania obiektowi jego początkowych cech.

* **`__init__`** – nazwa metody konstruktora (z podwójnym podkreśleniem z przodu i z tyłu, tzw. *dunder method*).
* **`self`** – odniesienie do **konkretnego obiektu**, na którym aktualnie operujemy. Musi być pierwszym parametrem każdej zwykłej metody w klasie.

```python
class Pies:
    # Konstruktor
    def __init__(self, imie, wiek):
        self.imie = imie  # Atrybut instancji
        self.wiek = wiek  # Atrybut instancji

# Tworzenie obiektów z przekazaniem argumentów do konstruktora
pies1 = Pies("Reksio", 3)
pies2 = Pies("Azor", 5)

print(pies1.imie)  # Wynik: Reksio
print(pies2.wiek)  # Wynik: 5
```

---

## 5. Atrybuty: Klasowe vs Instancji

W Pythonie wyróżniamy dwa rodzaje atrbutów (zmiennych wewnątrz klasy):

| Cecha | Atrybuty instancji (obiektu) | Atrybuty klasy |
| :--- | :--- | :--- |
| **Gdzie są definiowane?** | Wewnątrz konstruktora `__init__` (z użyciem `self.`). | Bezpośrednio w ciele klasy (poza metodami). |
| **Do kogo należą?** | Do konkretnego obiektu. | Są współdzielone przez **wszystkie** obiekty danej klasy. |
| **Zastosowanie** | Unikalne cechy obiektu (np. imię, PESEL, cena). | Stałe lub cechy wspólne dla wszystkich (np. gatunek, stawka VAT). |

### Przykład:
```python
class Samochod:
    # Atrybut klasy (wspólny dla wszystkich aut)
    liczba_kol = 4

    def __init__(self, marka, kolor):
        # Atrybuty instancji (unikalne dla każdego auta)
        self.marka = marka
        self.kolor = kolor

auto1 = Samochod("Toyota", "Czerwony")
auto2 = Samochod("Ford", "Niebieski")

print(auto1.marka)       # Toyota (unikalne)
print(auto2.marka)       # Ford (unikalne)
print(auto1.liczba_kol)  # 4 (wspólne)
print(Samochod.liczba_kol) # 4 (dostęp bezpośrednio przez nazwę klasy)
```

---

## 6. Metody (zachowania obiektów)

Metody to funkcje zdefiniowane wewnątrz klasy, które określają, co obiekt potrafi robić.

```python
class KontoBankowe:
    def __init__(self, wlasciciel, saldo=0):
        self.wlasciciel = wlasciciel
        self.saldo = saldo

    # Metoda instancji
    def wplac(self, kwota):
        self.saldo += kwota
        print(f"Wpłacono {kwota} zł. Nowe saldo: {self.saldo} zł.")

    def wyplac(self, kwota):
        if kwota <= self.saldo:
            self.saldo -= kwota
            print(f"Wypłacono {kwota} zł. Pozostało: {self.saldo} zł.")
        else:
            print("Brak wystarczających środków!")

konto = KontoBankowe("Jan Kowalski", 100)
konto.wplac(50)   # Wpłacono 50 zł. Nowe saldo: 150 zł.
konto.wyplac(200) # Brak wystarczających środków!
```

---

## 7. Dekorator `@property` (Właściwości zarządzane / Gettery i Settery)

Pozwala traktować metodę jak zwykły atrybut (bez nawiasów `()`), co umożliwia bezpieczne kontrolowanie odczytu i zapisu danych (enkapsulacja).

```python
class Pracownik:
    def __init__(self, imie, pensja):
        self.imie = imie
        self._pensja = pensja  # Podkreślenie sugeruje atrybut "prywatny"

    # Getter - odczyt wartości
    @property
    def pensja(self):
        return f"{self._pensja} PLN"

    # Setter - bezpieczna zmiana wartości z walidacją
    @pensja.setter
    def pensja(self, nowa_pensja):
        if nowa_pensja < 0:
            print("Błąd: Pensja nie może być ujemna!")
        else:
            self._pensja = nowa_pensja

p = Pracownik("Anna", 5000)
print(p.pensja)   # Wynik: 5000 PLN (wywołuje getter)
p.pensja = -100   # Wynik: Błąd: Pensja nie może być ujemna! (wywołuje setter)
p.pensja = 6000   # Poprawna zmiana
print(p.pensja)   # Wynik: 6000 PLN
```

---

## 8. Rodzaje metod w klasie (Zwykłe, `@classmethod`, `@staticmethod`)

Oprócz zwykłych metod operujących na obiekcie (`self`), Python oferuje dwa dekoratory zmieniające zachowanie metod:

| Rodzaj metody | Dekorator | Pierwszy parametr | Dostęp do danych | Główny cel |
| :--- | :--- | :--- | :--- | :--- |
| **Metoda instancji** | *brak* | `self` (obiekt) | Atrybuty obiektu i klasy | Operacje na konkretnym obiekcie. |
| **Metoda klasy** | `@classmethod` | `cls` (klasa) | Tylko atrybuty i metody klasy | Modyfikacja stanu klasy, **alternatywne konstruktory**. |
| **Metoda statyczna** | `@staticmethod` | *brak* | Brak (nie zna ani `self`, ani `cls`) | Funkcja pomocnicza logicznie powiązana z klasą. |

### Przykład użycia wszystkich trzech rodzajów metod:

```python
class KontoBankowe:
    oprocentowanie = 0.05  # Atrybut klasy

    def __init__(self, wlasciciel, saldo=0):
        self.wlasciciel = wlasciciel
        self.saldo = saldo

    # 1. Zwykła metoda instancji (operuje na konkretnym koncie - self)
    def wplac(self, kwota):
        if self.czy_poprawna_kwota(kwota):
            self.saldo += kwota
            print(f"Wpłacono {kwota} zł. Nowe saldo: {self.saldo} zł.")

    # 2. Metoda klasy (operuje na klasie - cls)
    @classmethod
    def zmien_oprocentowanie(cls, nowe_oprocentowanie):
        cls.oprocentowanie = nowe_oprocentowanie

    # Częste zastosowanie @classmethod: Alternatywny konstruktor (fabryka obiektów)
    @classmethod
    def z_tekstu(cls, dane_tekstowe):
        wlasciciel, saldo = dane_tekstowe.split("-")
        return cls(wlasciciel, float(saldo))  # Zwraca nowy obiekt KontoBankowe

    # 3. Metoda statyczna (nie potrzebuje ani self, ani cls)
    @staticmethod
    def czy_poprawna_kwota(kwota):
        return kwota > 0

# Użycie metody statycznej (bez tworzenia obiektu)
print(KontoBankowe.czy_poprawna_kwota(100))  # Wynik: True

# Użycie metody klasy (zmiana dla wszystkich kont)
KontoBankowe.zmien_oprocentowanie(0.07)

# Użycie alternatywnego konstruktora (@classmethod)
konto_z_pliku = KontoBankowe.z_tekstu("Anna Nowak-1500")
print(konto_z_pliku.wlasciciel, konto_z_pliku.saldo)  # Anna Nowak 1500.0
```

## 💡 Podsumowanie w pigułce

1. **`class Nazwa:`** – tworzy szablon.
2. **`obiekt = Nazwa()`** – tworzy konkretny egzemplarz.
3. **`__init__`** – uruchamia się przy tworzeniu obiektu.
4. **`self`** – wskazuje na "ten konkretny obiekt".