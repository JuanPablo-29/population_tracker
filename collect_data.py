from datetime import datetime
import csv

before = 0

def collect_data(total: int):
    global before
    dif = total - before
    before = total
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    data = [timestamp, dif]
    
    with open('population.csv', 'a', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(data)
    print(f"Appended {dif} people successfully!")