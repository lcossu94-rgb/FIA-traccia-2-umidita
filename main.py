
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


print(read_csv("data/test_small.csv"))
