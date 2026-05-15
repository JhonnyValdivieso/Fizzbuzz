i = 1

while (i <= 1000):
    
    if (i % 3 == 0) & (i % 5 == 0):
        print("Fizzbuzz")
        
    elif (i % 3 == 0):
        print("Fizz")

    elif (i % 5 == 0):
            print("Buzz")

    else:
         print(i)
    
    i = i + 1