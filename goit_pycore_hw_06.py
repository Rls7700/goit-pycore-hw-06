from __future__ import annotations

from collections import UserDict

class Field:
    """Базовий клас для полів запису."""

    def __init__(self, value: str):
        self.value = value

    def __str__(self) -> str:
        return str(self.value)
    
    
class Name(Field):
    """Клас для зберігання імені контакту."""
    pass


class Phone(Field):
    """Клас для зберігання номеру телефону. Валідація формату 10 цифр."""

    def __init__(self, value: str):
        self._validate(value)
        super().__init__(value)

    @staticmethod
    def _validate(value: str) -> None:
        if not(isinstance(value, str) and value.isdigit() and len(value) == 10):
            raise ValueError ("Номер телефону має складатися з 10 цифр.")
        

class Record:
    """Клас для зберігання інформації про контакт з іменем та смписком телефонів."""

    def __init__(self, name: str):
        self.name = Name(name)
        self.phones: list[Phone] = []

    def add_phone(self, phone: str) -> None:
        """Додавання нового телефонного номеру."""
        self.phones.append(Phone(phone))

    def remove_phone(self, phone: str) -> None:
        """Видалення телефонного номеру."""
        phone_obj = self.find_phone(phone)
        if phone_obj is None:
            raise ValueError ("Телефон не знайдено.")
        self.phones.remove(phone_obj)

    def edit_phone(self, old_phone: str, new_phone: str) -> None:
        """Замінює старий номер телефону на новий."""
        phone_obj = self.find_phone(old_phone)
        if phone_obj is None:
            raise ValueError("Старий номер теелфону не знайдено.")
        phone_obj.value = Phone(new_phone).value 

    def find_phone(self, phone: str) -> Phone | None:
        """Шукає обєкт телефону за його значенням."""
        for phone_obj in self.phones:
            if phone_obj.value == phone:
                return phone_obj
        return None
    
    def __str__(self) -> str:
        phones_str = "; " .join(p.value for p in self.phones)
        return f"Імя контакту: {self.name.value}, phones: {phones_str}"
    

class AddressBook(UserDict):
    """Класс для зберігання записів та керування ними."""

    def add_record(self, record: Record) -> None:
        """Додає запис до адресної книги."""
        self.data[record.name.value] = record

    def find(self, name: str) -> Record | None:
        """Знаходить запис за імям."""
        return self.data.get(name)
    
    def delete(self, name: str) -> None:
        """Видаляє запис за імям."""
        if name not in self.data:
            raise KeyError("Контакт не знайдено.")
        del self.data[name]

    
if __name__ == "__main__":
    # Створення нової адресної книги
    book = AddressBook()

    # Створення запису для John
    john_record = Record("John")
    john_record.add_phone("1234567890")
    john_record.add_phone("5555555555")

    # Додавання запису John до адресної книги
    book.add_record(john_record)

    # Створення та додавання нового запису для Jane
    jane_record = Record("Jane")
    jane_record.add_phone("9876543210")
    book.add_record(jane_record)

    # Створення запису для Test
    # test_record = Record("Test")
    # test_record.add_phone("00112233")
    # book.add_record(test_record)

    # Виведення всіх записів 
    for _, record in book.data.items():
        print(record)

    # Знаходження та редагування телефону для John
    john = book.find("John")
    if john:
        john.edit_phone("1234567890", "1112223333")
        print(john)

        # Пошук конкртеного телефону в записі John
        found_phone = john.find_phone("5555555555")
        print(f"{john.name}: {found_phone}") #5555555555

    # Видалення запису Jane
    book.delete("Jane")