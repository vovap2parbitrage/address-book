from manager import Manager
from models import Person

def main():
    address_book = Manager()
    address_book.load_data()
    
    while True:
        print("0. Exit")
        print("1. To browse the address-book")
        print("2. Add person to the address-book")
        print("3. Edit existing person information")
        print("4. Delete person from the address-book")
        print("5. Search for the person by the name")

        action = int(input("Choose the action: "))
        if action == 0:
            break
        elif action == 1:
            address_book.print_the_addressbook()
        elif action == 2:
            name = input("Enter the person's name: ")
            number = input("Enter the person's number: ")
            email = input("Enter the person's email: ")
            person = Person(name, number, email)
            address_book.add_person(person)
        elif action == 3:
            persons_name = input("Enter the person's name: ")
            name = input("Enter the new person's name: ")
            number = input("Enter the new person's number: ")
            email = input("Enter the new person's email: ")
            address_book.update_person(persons_name, name, number, email)
        elif action == 4:
            name = input("Enter the person's name: ")
            if name in address_book.get_book():
                address_book.delete_by_name(name)
            else:
                print("[Error]There are no specified person")
        elif action == 5:
            name = input("Enter the person's name: ")
            if name in address_book.get_book():
                person = address_book.get_person(name)
                print(f"Name: {person.name}. Number: {person.number}. Email: {person.email}")
            else:
                print("[Error]There are no specified person")

if __name__ == "__main__":
    main()