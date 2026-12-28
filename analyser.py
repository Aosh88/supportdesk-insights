import csv

with open("data/tickets.csv") as f:
    reader = csv.DictReader(f)
    count = 0
    for row in reader:
        
        if row["status"] == "open":
            count += 1
    print(count)
        