def strong(n):
    n = abs(n)
    m = n
    total = 0

    while n > 0:
        last = n % 10
        fact= 1
        
        for i in range(1,last+1):
            fact *= i
        total = total + fact
        n //= 10
    print(total)
    if total == m:
        print("strong")

    else:
        print("not")

strong(int(input("enter input:-")))   
