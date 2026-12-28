import csv

with open("data/tickets.csv") as f:
    reader = csv.DictReader(f)
    count = 0
    closecount = 0
    for row in reader:
        
        if row["status"] == "open":
            count += 1
        if row["status"] == "closed":
            closecount += 1
    print(count)
    print(closecount)
        