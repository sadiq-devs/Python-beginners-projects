contact_book = {}

def add_contact():
    name = input("Enter your name: ")
    phone = int(input("Enter your phone: "))
    contact_book[name] = phone
    print(f"contact {name} Added!")

def view_contact():
    for name, phone in contact_book.items():
        print(f"{name}: {phone}")

def search_contact():
    name = input("Enter name to search: ")
    if name in contact_book:
            print(f"{name}: {contact_book[name]}")
    else:
         print("Contact not found")

def main():
    while True:
        print("1.  Add a Contact")
        print("2.  View contacts")
        print("3.  Search")
        print("4.  Quit")

        choice = input("Enter an option: ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            view_contact()
        elif choice == "3":
             search_contact()
        elif choice == "4":
             break
        else:
            print("Invalid Option")

if __name__ == "__main__":
     main()