contact_book = {}

while True:
    print("1.  Add a Contact")
    print("2.  View contacts")
    print("3.  Quit")

    choice = input("Enter an option: ")

    if choice == "1":
        name = input("Enter your name: ")
        phone = int(input("Enter your phone number: "))
        contact_book[name] = phone
        print("Contact added")
    elif choice == "2":
        for name, phone in contact_book.items():
            print(f"{name}: {phone}")
    elif choice == "3":
        print(type(contact_book))
        break
    else:
        print("Invalid Option")