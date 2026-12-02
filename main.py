

import csv

def read_csv(path):
    data = []

    with open(path, 'r', encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data.append({
                "date": row["date"],
                "station": row["station"],
                "humidity": int(row["humidity"])
            })

    return data


def main():
    path = input("Inserisci il percorso del file CSV: ")

    try:
        data = read_csv(path)

        print("\nFile letto correttamente!")
        print(f"Numero di misurazioni: {len(data)}")

        print("\nDati letti:")
        for row in data:
            print(row)

    except FileNotFoundError:
        print("Errore: file CSV non trovato.")

    except (KeyError, ValueError):
        print("Errore: formato del CSV non valido.")


if __name__ == "__main__":
    main()


