while True:
    first = input("Enter the first number to add and subtract:")
    second = input("Enter the second number to add and subtract:")
    try:
        test1 = float(first)
        test2 = float(second)
        break
    except ValueError:
        print("Not a valid number, please try again")
    firstn = int(first)
    secondn = int(second)
    sum = firstn + secondn
    difference = firstn - secondn
    print("The sum of the numbers is",sum)
    print("The difference of the numbers is", difference)