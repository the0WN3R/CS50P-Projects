#find out score
score = int(input("Score: "))

#create terms for A+
if score>100:
    print("Score: A+")

#create terms for A
elif 90<=score:
    print("Score: A")

#create terms for B
elif 80<=score:
    print("Score: B")

#create terms for C
elif 70 <= score:
    print("Score: C")

#create terms for D
elif 61 <= score:
    print("Score: D")

#create terms for F
else:
    print("Score: F")