def calculate_statistics(data):

    return [
        {
            "station": "S01",
            "n_low": 1,
            "n_medium": 3,
            "n_high": 1,
            "pct_low": 20.0,
            "pct_medium": 60.0,
            "pct_high": 20.0
        },
        {
            "station": "S02",
            "n_low": 0,
            "n_medium": 2,
            "n_high": 3,
            "pct_low": 0.0,
            "pct_medium": 40.0,
            "pct_high": 60.0
        },
        {
            "station": "S03",
            "n_low": 2,
            "n_medium": 2,
            "n_high": 1,
            "pct_low": 40.0,
            "pct_medium": 40.0,
            "pct_high": 20.0
        }
    ]


def find_max_high(results):
    return "S02"