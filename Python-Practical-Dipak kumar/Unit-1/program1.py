while True:
    print("\n----- MENU -----")
    print("1. Prime Factors & Prime Check")
    print("2. Armstrong & Palindrome")
    print("3. GCD & LCM")
    print("4. Numeric Pyramid")
    print("5. Future Option")
    print("6. Exit")

    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input! Enter a number.")
        continue

    if choice == 1:
        n = int(input("Enter a number: "))

        if n <= 1:
            print("Not a prime number")
        else:
            temp = n
            print("Prime factors:", end=" ")
            for i in range(2, n + 1):
                while n % i == 0:
                    print(i, end=" ")
                    n = n // i

            n = temp
            if n > 1:
                is_prime = True
                for i in range(2, n):
                    if n % i == 0:
                        is_prime = False
                        break

                if is_prime:
                    print("\nPrime number")
                else:
                    print("\nNot a prime number")

    elif choice == 2:
        n = int(input("Enter a number: "))

        # Armstrong check
        temp = n
        digits = len(str(n))
        total = 0

        while temp > 0:
            digit = temp % 10
            total += digit ** digits
            temp = temp // 10

        if total == n:
            print("Armstrong number")
        else:
            print("Not Armstrong")

        # Palindrome check
        temp = n
        rev = 0

        while temp > 0:
            digit = temp % 10
            rev = rev * 10 + digit
            temp = temp // 10

        if rev == n:
            print("Palindrome number")
        else:
            print("Not Palindrome")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = a, b

        while b != 0:
            a, b = b, a % b

        gcd = a
        lcm = abs(x * y) // abs(gcd) if gcd != 0 else 0

        print("GCD =", abs(gcd))
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass

    elif choice == 6:
        print("Program Exited!")
        break

    else:
        print("Invalid choice!")
        continue
