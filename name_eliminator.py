import random

names = ["Luke", "Emilio", "Jonah", "Noah", "Seth", "Jacob", "Nate", "Sam C", "James"]
print("This is an elimination simulator")
print("Try to be the last one standing")
while len(names)>1:
    choice = input("Press enter to continue and type exit to exit. ")
    if choice == "exit":
        break
    else:
        elimination = random.choice(names)
        names.remove(elimination)
        print(elimination, "is eliminated")

if choice == "exit":
    print("You exited to early to have a victor.")
else:
    print("The winner is ", names[0])