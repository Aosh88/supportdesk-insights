import csv

with open("data/tickets.csv") as f:
    reader = csv.DictReader(f)

    count = 0
    closecount = 0
    othercount = 0
    high_count = 0
    medium_count = 0
    low_count = 0
    odd_count = 0
    for row in reader:
        
        if  row["status"].lower()== "open":
            count += 1
        elif row["status"].lower() == "closed":
            closecount += 1
        else:
            othercount += 1
        
        if row["priority"].lower() == "high":
            high_count += 1
        elif row["priority"].lower() == "medium":
            medium_count += 1
        elif row["priority"].lower() == "low":
            low_count += 1
        else:
            odd_count += 1


    
    print("open Tickets:",count)
    print("closed Tickets:",closecount)
    print("other Tickets:",othercount) 
    print("high Priority Tickets:",high_count)
    print("medium Priority Tickets:",medium_count)
    print("low Priority Tickets:",low_count)
    print("odd Priority Tickets:",odd_count)



    
           