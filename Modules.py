import json
import csv

JSON_FILE = "movies.json"
CSV_FILE = "movies.csv"


def load_movies():
    """Läser in filmer från JSON-filen."""
    try:
        with open(JSON_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_movies(movies):
    """Sparar filmer till JSON-filen."""
    with open(JSON_FILE, "w", encoding="utf-8") as f:
        json.dump(movies, f, ensure_ascii=False, indent=4)


def add_movie():
    """Lägger till en film."""
    movies = load_movies()
    title = input("Ange titel: ")
    year = input("Ange år: ")
    genre = input("Ange genre: ")

    movies.append({"title": title, "year": year, "genre": genre})
    save_movies(movies)
    print("Film tillagd.")


def remove_movie():
    """Tar bort en film baserat på titel."""
    movies = load_movies()
    title = input("Ange titel på filmen som ska tas bort: ")

    new_list = [m for m in movies if m["title"].lower() != title.lower()]

    if len(new_list) == len(movies):
        print("Ingen film hittades med den titeln.")
    else:
        save_movies(new_list)
        print("Film borttagen.")


def list_movies():
    """Visar alla filmer."""
    movies = load_movies()
    if not movies:
        print("Inga filmer sparade.")
        return

    for i, m in enumerate(movies, start=1):
        print(f"{i}. {m['title']} ({m['year']}) - {m['genre']}")


def save_movies_to_csv():
    """Sparar filmer till CSV-fil."""
    movies = load_movies()
    if not movies:
        print("Inga filmer att spara.")
        return

    with open(CSV_FILE, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["title", "year", "genre"])
        for m in movies:
            writer.writerow([m["title"], m["year"], m["genre"]])

    print(f"Filmer sparade till {CSV_FILE}.")