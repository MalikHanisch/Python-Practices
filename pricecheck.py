base_price = 12.5


def pricecheck():
    print("")
    print("Base price is 12.50")
    print("")
    a = False
    discount_percent = 0
    while (not a) :
        print("")
        age = int(input("Please type your Age:  "))
        print("")
        if (age < 1 or age > 99):
            print("")
            print("Please input valid age")
            print("")
            continue
        
        else:
            if (age < 12 or age > 65):
                discount_percent = 40
                print("")
                print("You are eligeble for 40% off")
                print("")
            elif (input("Please type 'yes' or 'no' whether you are a student: ") == "yes"):
                discount_percent = 20
                print("")
                print("You are eligeble for 20% off")
                print("")
            a = True
    print("")
    print("Your Total price is ", round((base_price * (1 -0.01 * discount_percent)), 2), " euros")
    print("")

pricecheck()