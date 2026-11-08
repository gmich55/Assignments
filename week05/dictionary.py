phonebook = {}

choice = ""
while choice != "0":
    print()
    print("(1) Add contact")
    print("(2) Find phone number")
    print("(3) Change phone number")
    print("(0) Exit")
    choice = input("Choose: ")

    if choice == "1":
        name = input("Name: ")
        number = input("Phone number: ")
        phonebook[name] = number
        print("Contact added")
    elif choice == "2":
        name = input("Name: ")
        if name in phonebook:
            print(name, "->", phonebook[name])
        else:
            print("This person is not in the phone book")
    elif choice == "3":
        name = input("Name: ")
        if name in phonebook:
            phonebook[name] = input("New phone number: ")
            print("Number changed")
        else:
            print("This person is not in the phone book")
    elif choice == "0":
        print("Goodbye")
    else:
        print("Wrong choice, try again")

prices = {
    "espresso": 2.0,
    "dopio": 2.4,
    "lungo": 3.0,
    "cappuccino": 3.2,
    "latte": 3.4,
    "flat white": 3.8,
    "americano": 2.8,
    "cold brew": 4.0
}

print()
drink = input("Which beverage do you want? ")
drink = drink.lower()

if drink in prices:
    print("The price is $" + str(prices[drink]))
else:
    print("Sorry, we don't have this beverage")
