#define the main function
def parity():
    
    #figure out x
    x = int(input("What's the number? "))
    
    #determine if x is even and print result
    if parity_even(x):
        print("It's even.")
    
    #determine what to print if it's not even
    else:
        print("It's odd.")

#define the function to determine if x is even
def parity_even(n):
    return (n) % 2 == 0
    
#run program
parity()
