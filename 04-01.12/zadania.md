### Zadanie 1: Podstawowa klasa i metody instancji
**Cel:** Przećwiczenie tworzenia klasy, konstruktora `__init__` oraz prostych metod modyfikujących stan obiektu.

Napisz klasę `Ksiazka`, która reprezentuje pozycję w domowej biblioteczce.
1. Konstruktor `__init__` powinien przyjmować trzy parametry: `tytul`, `autor` oraz `liczba_stron`. Dodatkowo każdy nowy obiekt powinien mieć atrybut `przeczytana` ustawiony domyślnie na `False`.
2. Dodaj metodę `oznacz_jako_przeczytana()`, która zmienia wartość atrybutu `przeczytana` na `True`.
3. Dodaj metodę `opis()`, która zwraca czytelny tekst, np.:  
   `"Wiedźmin" (Andrzej Sapkowski), 332 str. - Status: Nieprzeczytana` (lub `Przeczytana`).

**Przykładowe użycie:**
```python
k1 = Ksiazka("Solaris", "Stanisław Lem", 290)
print(k1.opis())
k1.oznacz_jako_przeczytana()
print(k1.opis())
```

---

### Zadanie 2: Walidacja danych i stan obiektu
**Cel:** Obsługa logiki biznesowej wewnątrz metod oraz zabezpieczenie przed nieprawidłowymi wartościami.

Stwórz klasę `KontoBankowe`.
1. Konstruktor przyjmuje `wlasciciel` (napis) oraz opcjonalny parametr `saldo` (domyślnie `0.0`).
2. Dodaj metodę `wplac(kwota)` – zwiększa saldo, ale tylko jeśli `kwota > 0`. W przeciwnym razie wypisuje komunikat o błędzie.
3. Dodaj metodę `wyplac(kwota)` – zmniejsza saldo, jeśli `kwota > 0` oraz na koncie jest wystarczająca ilość środków (`kwota <= saldo`). W przeciwnym razie wypisuje odpowiedni komunikat (np. `"Brak wystarczających środków"`).
4. Zaimplementuj metodę specjalną `__str__`, aby wywołanie `print(konto)` wyświetlało: `Konto użytkownika [wlasciciel] | Saldo: [saldo] PLN`.

---

### Zadanie 3: Atrybuty klasy i licznik obiektów
**Cel:** Zrozumienie różnicy między atrybutem instancji (`self.x`) a atrybutem klasy (`Klasa.x`).

Zaprojektuj klasę `Gracz` do prostej gry wieloosobowej.
1. Klasa powinna posiadać **atrybut klasy** `liczba_graczy = 0`, który zlicza, ilu graczy aktualnie istnieje w grze.
2. Konstruktor przyjmuje `nick` oraz `klasa_postaci` (np. `"Wojownik"`, `"Mag"`). Przy utworzeniu nowego obiektu zwiększ `Gracz.liczba_graczy` o `1`.
3. Dodaj metodę `usun_z_gry()`, która zmniejsza `Gracz.liczba_graczy` o `1` i wypisuje komunikat, że gracz opuścił rozgrywkę.
4. Utwórz 3 obiekty graczy, wyświetl aktualną liczbę graczy za pomocą `Gracz.liczba_graczy`, usuń jednego gracza i sprawdź licznik ponownie.

---

### Zadanie 4: `@classmethod` i `@staticmethod`
**Cel:** Wykorzystanie metod klasy jako alternatywnych konstruktorów oraz metod statycznych jako funkcji pomocniczych.

Napisz klasę `Produkt` dla sklepu internetowego.
1. Konstruktor przyjmuje `nazwa` oraz `cena_netto`.
2. Dodaj **metodę statyczną** `@staticmethod` o nazwie `oblicz_brutto(cena_netto, stawka_vat=0.23)`, która zwraca cenę powiększoną o podatek VAT (zaokrągloną do 2 miejsc po przecinku).
3. Dodaj **metodę klasy** `@classmethod` o nazwie `z_tekstu(cls, tekst)`, która pozwala utworzyć obiekt na podstawie pojedynczego napisu w formacie `"Nazwa;Cena"`, np. `"Klawiatura mechaniczna;299.99"`.  
   *(Wskazówka: użyj metody `.split(";")` i zamień cenę na `float`).*

**Przykładowe użycie:**
```python
p1 = Produkt.z_tekstu("Mysz bezprzewodowa;150.00")
print(p1.nazwa, Produkt.oblicz_brutto(p1.cena_netto))
```

---

### Zadanie 5: Właściwości (`@property`) i enkapsulacja
**Cel:** Kontrola dostępu do atrybutów za pomocą getterów i setterów.

Stwórz klasę `Termostat`, która pilnuje bezpiecznej temperatury w pomieszczeniu.
1. W konstruktorze `__init__` zapisz temperaturę początkową w prywatnym atrybucie `self._temperatura` (domyślnie `20.0`).
2. Utwórz właściwość `@property` o nazwie `temperatura`, która zwraca wartość `self._temperatura`.
3. Utwórz setter `@temperatura.setter`, który pozwala zmienić wartość, ale **tylko w zakresie od `10.0` do `30.0` stopni**. Jeśli użytkownik spróbuje ustawić wartość spoza tego przedziału (np. `t.temperatura = 45`), program powinien zgłosić wyjątek `ValueError("Temperatura musi być w zakresie 10–30°C")`.
4. Dodaj dodatkową właściwość `@property` tylko do odczytu o nazwie `temperatura_fahrenheit`, która przelicza stopnie Celsjusza na Fahrenheita według wzoru:  
   $$F = C \cdot 1.8 + 32$$