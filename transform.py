import csv

with open('sample_boxscore.csv', mode='r' , newline='' , encoding='utf-8' ) as file:
    reader = csv.reader(file)

    header = next(reader)

    for row in reader:
        print(row)