import csv

with open("data/tickets.csv") as f:
    reader = csv.DictReader(f)
    count = 0
    closecount = 0
    othercount = 0
    for row in reader:
        
        if  row["status"].lower()== "open":
            count += 1
        elif row["status"].lower() == "closed":
            closecount += 1
        else:
            othercount += 1


    
    print("open Tickets:",count)
    print("closed Tickets:",closecount)
    print("other Tickets:",othercount) 
        