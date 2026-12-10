import csv
from collections import defaultdict

totals = defaultdict(float)
counts = defaultdict(int)
largest = {"invoice_id": None, "vendor": None, "Amount":0}


with open("invoices.csv", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        try:
            amount = float(row["amount"])
        except ValueError:
            print(f"Skipping bad row: {row['invoice_id']}")
            continue
        vendor = row["vendor"]
        totals[vendor] += amount
        counts[vendor] += 1
        if(amount > largest["Amount"]):
            largest = {"invoice_id": row["invoice_id"], "vendor": vendor, "Amount": amount} 



for vendor, total in sorted(totals.items(), key=lambda item: item[1], reverse=True):
    print(f"{vendor}: {total:,.2f}")

print(f"TOTAL: {sum(totals.values()):,.2f}")
print(f"Largest: {largest['invoice_id']} from {largest['vendor']} = {largest['Amount']:,.2f}")

# csv.DictReader reads the file like an Excel table, 
# where each row becomes a dictionary keyed by column name. 
# It's the same idea as a Data Table in A360.
# defaultdict(float) is a dictionary where any new vendor 
# automatically starts at 0.0.
# The for row in reader loop is your "Loop each row" action.
# sorted(..., reverse=True) sorts by total, highest first, 
# and the f"..." string formats the numbers with commas 
# and 2 decimals.