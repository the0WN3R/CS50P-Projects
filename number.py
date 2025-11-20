def main():
    x = get_number("What's x? ")
    print(f"x is {x}")

def get_number(prompt):
    while True:
        try:
            return(int(input(prompt)))
        except ValueError:
            print("x is not an integer")

main()