import csv

def parse_minutes(raw_minutes):
    cleaned = raw_minutes.strip().upper()

    if cleaned == "DNP" or cleaned == "":
        return 0.0

    minutes, seconds = map(float, cleaned.split(":"))
    return minutes + seconds / 60

def parse_stat(raw_value):
    cleaned = raw_value.strip().upper()

    if cleaned == "" or cleaned == "DNP":
        return 0

    return int(cleaned)

def clean_row(row):
    return {
        "player_name": row[0].strip(),
        "team": row[1].strip(),
        "minutes": parse_minutes(row[2]),
        "fgm": parse_stat(row[3]),
        "fga": parse_stat(row[4]),
        "tpm": parse_stat(row[5]),
        "tpa": parse_stat(row[6]),
        "pts": parse_stat(row[7]),
        "reb": parse_stat(row[8]),
        "ast": parse_stat(row[9]),
    }

with open('sample_boxscore.csv', mode='r' , newline='' , encoding='utf-8' ) as file:
    reader = csv.reader(file)
    header = next(reader)

    for row in reader:
        cleaned = clean_row(row)
        # print(cleaned)
        print(f"{cleaned['player_name']}")

def read_cities(path):
    cities = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)
        for row in reader:
            cities.append(row[0])
        return cities

result = read_cities("cities.csv")
print(len(result))