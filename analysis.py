def classify_humidity(humidity):
    if humidity < 40:
        return "low"
    elif humidity <= 70:
        return "medium"
    else:
        return "high"



def calculate_statistics(data):

    stations = {}

    for row in data:

        station = row["station"]
        humidity = row["humidity"]

        if station not in stations:
            stations[station] = {
                "low": 0,
                "medium": 0,
                "high": 0
            }

        category = classify_humidity(humidity)

        stations[station][category] += 1

        results = []

    for station in stations:

        n_low = stations[station]["low"]
        n_medium = stations[station]["medium"]
        n_high = stations[station]["high"]

        total = n_low + n_medium + n_high

        pct_low = (n_low / total) * 100
        pct_medium = (n_medium / total) * 100
        pct_high = (n_high / total) * 100

        results.append({
            "station": station,
            "n_low": n_low,
            "n_medium": n_medium,
            "n_high": n_high,
            "pct_low": pct_low,
            "pct_medium": pct_medium,
            "pct_high": pct_high
        })

    return results













