import os
import csv
import json
from pathlib import Path

# Försök använda Modules.wait_for_keypress() om modulen finns, annars fallback
try:
    import Modules
    def wait_for_keypress():
        try:
            Modules.wait_for_keypress()
        except Exception:
            input("Tryck Enter för att fortsätta...")
except Exception:
    def wait_for_keypress():
        input("Tryck Enter för att fortsätta...")

# Förutsätter att Class_file.CustomDictOne finns och har set_movies/get_movies
try:
    import Class_file
    movies_container = Class_file.CustomDictOne()
except Exception:
    movies_container = None

# Konfiguration
CSV_PATH = Path("movies_labb2.csv")
JSON_PATH = Path("json_file.json")
clear = lambda: os.system('cls' if os.name == 'nt' else 'clear')

# ---------- Hjälpfunktioner ----------
def ensure_csv_exists():
    """Skapar CSV med headers om den inte finns eller är tom."""
    if not CSV_PATH.exists() or CSV_PATH.stat().st_size == 0:
        CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
        with CSV_PATH.open('w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f, delimiter=';')
            writer.writerow(['titel', 'genre', 'beskrivning'])

def read_csv_to_list():
    """Läser CSV och returnerar lista av dicts med normaliserade nycklar."""
    ensure_csv_exists()
    movies = []
    with CSV_PATH.open('r', encoding='utf-8') as f:
        reader = csv.DictReader(f, delimiter=';')
        for row in reader:
            normalized = {
                'titel': (row.get('titel') or row.get('Titel') or '').strip(),
                'genre': (row.get('genre') or row.get('Genre') or '').strip(),
                'beskrivning': (row.get('beskrivning') or row.get('Beskrivning') or '').strip()
            }
            if any(normalized.values()):
                movies.append(normalized)
    return movies

def write_list_to_json(movies_list):
    """Sparar listan till JSON och uppdaterar movies_container om möjligt."""
    with JSON_PATH.open('w', encoding='utf-8') as jf:
        json.dump(movies_list, jf, ensure_ascii=False, indent=4)
    if movies_container is not None:
        try:
            movies_container.set_movies(movies_list)
        except Exception:
            pass

def write_list_to_csv(movies_list):
    """Sparar listan till CSV (överskriver)."""
    with CSV_PATH.open('w', newline='', encoding='utf-8') as f:
        fieldnames = ['titel', 'genre', 'beskrivning']
        writer = csv.DictWriter(f, fieldnames=fieldnames, delimiter=';')
        writer.writeheader()
        for m in movies_list:
            writer.writerow({
                'titel': m.get('titel', ''),
                'genre': m.get('genre', ''),
                'beskrivning': m.get('beskrivning', '')
            })

# ---------- Publika funktioner ----------
def save_movies_to_json():
    """
    Läser CSV, uppdaterar movies_container och sparar till json_file.json.
    Används för att initiera/uppdatera JSON från CSV.
    """
    try:
        movies = read_csv_to_list()
        write_list_to_json(movies)
        clear()
    except Exception as e:
        print("Ett oväntat fel uppstod vid läsning/skrivning:", str(e))
        wait_for_keypress()
        clear()

def Save_Movies_to_CSV():
    """
    Sparar innehållet i movies_container till CSV.
    Kallar wait_for_keypress() för att ge användaren feedback.
    """
    try:
        if movies_container is None:
            print("Fel: movies_container saknas (Class_file kunde inte importeras).")
            wait_for_keypress()
            clear()
            return

        movies = movies_container.get_movies()
        if not isinstance(movies, list):
            print("Fel: movies_container.get_movies() returnerar inte en lista.")
            wait_for_keypress()
            clear()
            return

        write_list_to_csv(movies)
        print("Sparat till CSV: Succé")
        wait_for_keypress()
        clear()
    except FileNotFoundError:
        print("Fel: CSV-fil hittades inte.")
        wait_for_keypress()
        clear()
    except Exception as e:
        print("Ett oväntat fel uppstod vid sparande till CSV:", str(e))
        wait_for_keypress()
        clear()

# ---------- Valfri initiering ----------
# Om du vill att modulen automatiskt ska läsa CSV och skapa JSON vid import,
# avkommentera raden nedan. Var försiktig med automatisk körning vid import.
# save_movies_to_json()

# ---------- Testkörning när filen körs direkt ----------
if __name__ == "__main__":
    clear()
    print("JsonAndCSV körs direkt — initierar save_movies_to_json()...")
    try:
        save_movies_to_json()
        print("save_movies_to_json() körd klart.")
    except Exception as e:
        print("Ett fel uppstod vid körning:", e)
    input("Tryck Enter för att avsluta...")