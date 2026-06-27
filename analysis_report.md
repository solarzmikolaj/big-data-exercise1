# Raport z Analizy Krajów Świata (REST Countries)

Raport zawiera wyniki zautomatyzowanego pobierania danych o wszystkich państwach świata z bazy danych REST Countries (zaimportowanej ze stabilnego źródła GitLab), ich zapisu w bazie danych SQLite oraz analizy statystycznej wykonanej za pomocą zapytań SQL.

---

## 🖥️ Konsolowy Zapis Działania Programu

Poniżej znajduje się pełny log z konsoli po uruchomieniu głównego skryptu `py App/countries_analysis.py`:

```text
======================================================================
  CZĘŚĆ 1 — POZYSKANIE DANYCH Z API REST COUNTRIES
======================================================================
Pobrano dane z API i sparsowano do DataFrame pomyślnie!

Pierwsze 5 wierszy (head()):
---------------------------------------------------------------------------
           nazwa     stolica    region        subregion  populacja  powierzchnia waluta
0          Aruba  Oranjestad  Americas        Caribbean     107566         180.0    AWG
1    Afghanistan       Kabul      Asia    Southern Asia   43844000      652230.0    AFN
2         Angola      Luanda    Africa    Middle Africa   36170961     1246700.0    AOA
3       Anguilla  The Valley  Americas        Caribbean      16010          91.0    XCD
4  Åland Islands   Mariehamn    Europe  Northern Europe      30654        1580.0    EUR

Wymiary ramki (shape): (250, 7)
   -> 250 wierszy (krajów), 7 kolumn

Typy kolumn (dtypes):
--------------------------------------------------
nazwa               str
stolica             str
region              str
subregion           str
populacja         int64
powierzchnia    float64
waluta              str

======================================================================
  CZĘŚĆ 2 — ZAPIS DO BAZY SQLITE
======================================================================
Zapisano tabelę 'kraje' w bazie danych: C:\Users\Amelka i Zuzia\Desktop\BigData\big-data-countries\kraje_swiata.db

======================================================================
  CZĘŚĆ 3 — ANALIZA SQL (pd.read_sql_query)
======================================================================

1. Jaka jest łączna populacja świata?
--------------------------------------------------
Łączna populacja świata: 8 019 495 460 osób

2. Które 10 krajów ma największą populację?
--------------------------------------------------
        nazwa     populacja
        India 1 417 492 000
        China 1 408 280 000
United States   340 110 988
    Indonesia   284 438 782
     Pakistan   241 499 431
      Nigeria   223 800 000
       Brazil   213 421 037
   Bangladesh   169 828 911
       Russia   146 028 325
       Mexico   130 575 786

3. Ile krajów jest w każdym regionie i jaka jest ich średnia populacja?
--------------------------------------------------
   region  liczba_krajow srednia_populacja
   Africa             59     24 787 532.39
 Americas             56     18 617 496.13
   Europe             53     13 993 545.70
     Asia             50     94 494 639.32
  Oceania             27      1 779 988.07
Antarctic              5            340.00

4. Które kraje mają powierzchnię większą niż Polska (~312 679 km²)?
--------------------------------------------------
Znaleziono 71 krajów o powierzchni większej niż Polska. Pierwsze 15 (od największego):
............................................................
        nazwa powierzchnia
       Russia 17 098 246.0
   Antarctica 14 000 000.0
       Canada  9 984 670.0
        China  9 706 961.0
United States  9 525 067.0
       Brazil  8 515 767.0
    Australia  7 692 024.0
        India  3 287 263.0
    Argentina  2 780 400.0
   Kazakhstan  2 724 900.0
      Algeria  2 381 741.0
     DR Congo  2 344 858.0
    Greenland  2 166 086.0
 Saudi Arabia  2 149 690.0
       Mexico  1 964 375.0
... oraz 56 kolejnych krajów.

5. Który kraj ma najwyższą gęstość zaludnienia?
--------------------------------------------------
Kraj: Macau
  * Populacja:            685 900
  * Powierzchnia:         30.0 km²
  * Gęstość zaludnienia:  22 863.33 osób/km²

======================================================================
  CZĘŚĆ 4 — WIZUALIZACJA DANYCH
======================================================================
Zapisano wykres słupkowy w: C:\Users\Amelka i Zuzia\Desktop\BigData\big-data-countries\Plots\regional_population.png

Pipeline analizy krajów świata zakończony sukcesem!
```

---

## 📈 Część 4 — Wizualizacja Populacji Regionów

Poniższy wykres słupkowy przedstawia łączną populację mieszkańców w podziale na 6 regionów geograficznych (zgodnie z danymi zapisanymi w bazie):

![Wykres populacji w regionach](Plots/regional_population.png)

---

## 💡 Podsumowanie Wyników Analizy SQL

1. **Ludność świata:** Łączna zarejestrowana populacja świata wynosi **8 019 495 460 osób** (nieznacznie powyżej 8 miliardów).
2. **Najbardziej zaludnione państwa:** Dwa najludniejsze kraje to **Indie** (1,417 mld osób) oraz **Chiny** (1,408 mld osób). Stanowią one łącznie ponad 35% populacji świata. Trzecie miejsce zajmują Stany Zjednoczone z populacją ok. 340 mln.
3. **Charakterystyka regionów:** 
   * Najwięcej sklasyfikowanych jednostek/krajów ma **Afryka** (59), a zaraz za nią **Ameryka** (56) i **Europa** (53).
   * **Azja** wyróżnia się ekstremalną średnią populacją na poziomie **94,49 mln osób na kraj**, podczas gdy Oceania ma średnio zaledwie 1,78 mln osób na kraj.
4. **Porównanie z Polską:** Aż **71 krajów/terytoriów** na świecie charakteryzuje się powierzchnią większą niż Polska (ponad 312 679 km²). Największa pod tym względem jest Rosja (17,1 mln km²).
5. **Gęstość zaludnienia:** Krajem o najwyższej gęstości zaludnienia jest **Makau (Macau)**, w którym na powierzchni zaledwie 30 km² mieszka 685 900 osób. Daje to ogromną gęstość gęstość zaludnienia rzędu **22 863,33 osób/km²**.
