from collections import UserDict


# Base class for record fields
class Field:

    # Initialize field value
    def __init__(self, value):

        self.value = value

    # Return string representation of field
    def __str__(self):

        return str(self.value)


# Class for storing contact name
class Name(Field):

    # Inherits everything from Field
    pass


# Class for storing phone number with validation
class Phone(Field):

    # Initialize and validate phone number
    def __init__(self, value):

        # Check if phone contains exactly 10 digits
        if len(value) != 10 or not value.isdigit():

            raise ValueError("Phone number must contain 10 digits")

        # Call parent constructor
        super().__init__(value)


# Class for storing one contact record
class Record:

    # Initialize record with name and empty phones list
    def __init__(self, name):

        self.name = Name(name)
        self.phones = []

    # Add new phone number to contact
    def add_phone(self, phone):

        # Create Phone object
        phone = Phone(phone)

        # Add phone object to phones list
        self.phones.append(phone)

    # Find phone object by number
    def find_phone(self, phone):

        # Iterate through all phones
        for p in self.phones:

            # Compare phone values
            if p.value == phone:

                return p

    # Remove phone from contact
    def remove_phone(self, phone):

        # Find phone object
        found_phone = self.find_phone(phone)

        # Remove phone if found
        if found_phone:

            self.phones.remove(found_phone)

    # Edit existing phone number
    def edit_phone(self, old_phone, new_phone):

        # Find old phone
        found_phone = self.find_phone(old_phone)

        # Validate new phone number
        new_phone = Phone(new_phone)

        # Update phone value if old phone exists
        if found_phone:

            found_phone.value = new_phone.value

    # Return formatted contact information
    def __str__(self):

        return (
            f"Contact name: {self.name.value}, "
            f"phones: {'; '.join(p.value for p in self.phones)}"
        )


# Class for storing and managing contact records
class AddressBook(UserDict):

    # Add record to address book
    def add_record(self, record):

        # Use contact name as dictionary key
        self.data[record.name.value] = record

    # Find record by contact name
    def find(self, name):

        return self.data.get(name)

    # Delete record by contact name
    def delete(self, name):

        # Check if contact exists
        if name in self.data:

            del self.data[name]