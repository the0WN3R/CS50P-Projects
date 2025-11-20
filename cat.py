#meow all the times
def cats():
    number = get_number()
    meow(number)

#determines the number of times to meow
def get_number():
    while True:
        n = int(input("How many times do you want to meow? "))
        if n > 0:
            return n
        else:
            continue

#meow a certain number of times
def meow(x):
    for _ in range(x):
        print("meow")

cats()