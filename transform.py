import csv

def parse_minutes(raw_minutes):
    cleaned = raw_minutes.strip().upper()

    if cleaned == "DNP" or cleaned == "":
        return 0.0

    minutes, seconds = map(float, cleaned.split(":"))
    return minutes + seconds / 60

with open('sample_boxscore.csv', mode='r' , newline='' , encoding='utf-8' ) as file:
    reader = csv.reader(file)
    header = next(reader)

    for row in reader:
        minutes_played = parse_minutes(row[2])
        print(row[0], minutes_played)