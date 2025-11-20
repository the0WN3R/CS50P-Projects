entry = input("What's on your mind today? ")

with open("journal.txt", "a") as journal_file:
    journal_file.write(entry + "\n")

print("Your journal entry has been saved.")