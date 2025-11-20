#ask user's name
name = input("What's your name? ").strip().title()

#use match to figure out what house the person is in
match name:
    case "Harry" | "Hermione" | "Ron":
        print("Gryffindor")
   
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")