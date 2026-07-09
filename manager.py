from models import Person

import pickle

class Manager:
    def __init__(self):
        self._m_book = {}
    
    def add_person(self, person):
        self._m_book[person.name] = person
        self.save_data()
    
    def delete_by_name(self, name):
        if name in self._m_book:
            del self._m_book[name]
            print(f"{name} was deleted successfully")
            self.save_data()
        else:
            print(f"There are no {name}. Nothing to delete")

    def get_person(self, name):
        return self._m_book.get(name)
    
    def get_book(self):
        return self._m_book
    
    def update_person(self, old_name, new_name, new_number, new_email):
        if old_name in self._m_book:
            self.delete_by_name(old_name)
            updated_person = Person(new_name, new_number, new_email)
            self.add_person(updated_person)
        else:
            print("[Error]There are no specified person!")
    
    def print_the_addressbook(self):
        for name, person in self._m_book.items():
            print(f"Name: {name}. Phone number: {person.number}. Email: {person.email}")
    
    def save_data(self):
        with open("address_book.data", "wb") as f:
            pickle.dump(self._m_book, f)
    
    def load_data(self):
        try:
            with open("address_book.data", "rb") as f:
                self._m_book = pickle.load(f)
        except FileNotFoundError:
            print("No saved data found")
        except EOFError:
            print("The file is empty")