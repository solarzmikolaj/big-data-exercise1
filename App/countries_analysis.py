import sys
import io
import os
import warnings
import data_fetcher
import db_manager
import visualization

# Force stdout/stderr to use UTF-8 to prevent encoding crashes on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

warnings.filterwarnings("ignore")

# Resolve absolute paths relative to project root
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.dirname(CURRENT_DIR)
DB_PATH = os.path.join(PROJECT_ROOT, "kraje_swiata.db")
PLOT_PATH = os.path.join(PROJECT_ROOT, "Plots", "regional_population.png")

def main():
    print("\n" + "=" * 70)
    print("  CZĘŚĆ 1 — POZYSKANIE DANYCH Z API REST COUNTRIES")
    print("=" * 70)
    
    try:
        df = data_fetcher.fetch_countries_data()
        print("Pobrano dane z API i sparsowano do DataFrame pomyślnie!\n")
    except Exception as e:
        print(f"Błąd podczas pobierania danych z API: {e}")
        return
        
    print("Pierwsze 5 wierszy (head()):")
    print("-" * 75)
    print(df.head().to_string())
    
    print(f"\nWymiary ramki (shape): {df.shape}")
    print(f"   -> {df.shape[0]} wierszy (krajów), {df.shape[1]} kolumn\n")
    
    print("Typy kolumn (dtypes):")
    print("-" * 50)
    print(df.dtypes.to_string())
    
    print("\n" + "=" * 70)
    print("  CZĘŚĆ 2 — ZAPIS DO BAZY SQLITE")
    print("=" * 70)
    db_manager.save_to_sqlite(df, DB_PATH)
    print(f"Zapisano tabelę 'kraje' w bazie danych: {DB_PATH}")
    
    print("\n" + "=" * 70)
    print("  CZĘŚĆ 3 — ANALIZA SQL (pd.read_sql_query)")
    print("=" * 70)
    sql_results = db_manager.run_analysis_queries(DB_PATH)
    
    # Q1: Łączna populacja świata
    print("\n1. Jaka jest łączna populacja świata?")
    print("-" * 50)
    world_pop = sql_results["world_population"].iloc[0, 0]
    print(f"Łączna populacja świata: {world_pop:,.0f} osób".replace(",", " "))
    
    # Q2: Top 10 krajów z największą populacją
    print("\n2. Które 10 krajów ma największą populację?")
    print("-" * 50)
    top_10 = sql_results["top_10_populous"].copy()
    top_10["populacja"] = top_10["populacja"].apply(lambda x: f"{x:,.0f}".replace(",", " "))
    print(top_10.to_string(index=False))
    
    # Q3: Regiony (liczba krajów i średnia populacja)
    print("\n3. Ile krajów jest w każdym regionie i jaka jest ich średnia populacja?")
    print("-" * 50)
    region_stats = sql_results["region_stats"].copy()
    region_stats["srednia_populacja"] = region_stats["srednia_populacja"].apply(lambda x: f"{x:,.2f}".replace(",", " "))
    print(region_stats.to_string(index=False))
    
    # Q4: Powierzchnia większa niż Polska
    print("\n4. Które kraje mają powierzchnię większą niż Polska (~312 679 km²)?")
    print("-" * 50)
    larger_poland = sql_results["larger_than_poland"]
    print(f"Znaleziono {len(larger_poland)} krajów o powierzchni większej niż Polska. Pierwsze 15 (od największego):")
    print("." * 60)
    larger_poland_print = larger_poland.head(15).copy()
    larger_poland_print["powierzchnia"] = larger_poland_print["powierzchnia"].apply(lambda x: f"{x:,.1f}".replace(",", " "))
    print(larger_poland_print.to_string(index=False))
    if len(larger_poland) > 15:
        print(f"... oraz {len(larger_poland) - 15} kolejnych krajów.")
        
    # Q5: Najwyższa gęstość zaludnienia
    print("\n5. Który kraj ma najwyższą gęstość zaludnienia?")
    print("-" * 50)
    highest_density = sql_results["highest_density"]
    if len(highest_density) > 0:
        density_row = highest_density.iloc[0]
        print(f"Kraj: {density_row['nazwa']}")
        print(f"  * Populacja:            {density_row['populacja']:,.0f}".replace(",", " "))
        print(f"  * Powierzchnia:         {density_row['powierzchnia']:,.1f} km²".replace(",", " "))
        print(f"  * Gęstość zaludnienia:  {density_row['gestosc_zaludnienia']:,.2f} osób/km²".replace(",", " "))
    else:
        print("Brak danych do wyznaczenia gęstości zaludnienia.")
    
    print("\n" + "=" * 70)
    print("  CZĘŚĆ 4 — WIZUALIZACJA DANYCH")
    print("=" * 70)
    visualization.plot_regional_population(df, PLOT_PATH)
    print(f"Zapisano wykres słupkowy w: {PLOT_PATH}")
    print("\nPipeline analizy krajów świata zakończony sukcesem!")

if __name__ == '__main__':
    main()
