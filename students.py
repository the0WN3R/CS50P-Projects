import csv

name = input("What's your name? ").strip()
home = input("Where do you live? ").strip()

with open("students.csv", "a") as file:
    writer = csv.DictWriter(file, lineterminator="\n", fieldnames=["name", "home"])
    writer.writerow({"name": name, "home": home})