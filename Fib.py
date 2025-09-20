def fibonacci_series(nterms):
    
    n1, n2 = 0, 1
    count = 0

    if nterms <= 0:
        print("Please enter a positive integer.")
    elif nterms == 1:
        print("Fibonacci sequence up to", nterms, "term:")
        print(n1)
    else:
        print("Fibonacci sequence:")
        while count < nterms:
            print(n1)
            nth = n1 + n2
            n1 = n2
            n2 = nth
            count += 1

try:
    num_terms = int(input("How many Fibonacci numbers would you like to generate? "))
    fibonacci_series(num_terms)
except ValueError:
    print("Invalid input. Please enter an integer.")