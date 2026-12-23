# UML diagram for the User class
"""
=============================
            User
=============================
- name: str
- email: str
- age: int
=============================
+ __init__(name, email, age)
+ greet()
+ show_profile()
+ have_birthday()
=============================
"""


class User:
    """Represent a user and store client profile data."""

    def __init__(self, name, email, age):
        """Initialize the user's name, email, and age attributes."""
        self.name = name
        self.email = email
        self.age = age

    def greet(self):
        """Print a greeting message from the user."""
        print(f"Привет! Меня зовут {self.name}")

    def show_profile(self):
        """Print the user's profile information."""
        print(f"Имя: {self.name}")
        print(f"Email: {self.email}")
        print(f"Возраст: {self.age}")

    def have_birthday(self):
        """Increment the user's age by one and print a birthday message."""
        self.age += 1
        print(f"У {self.name} день рождения! Теперь возраст: {self.age}")


# Create and test a User instance
user1 = User("Анна", "anna@example.com", 25)

user1.greet()
user1.show_profile()
user1.have_birthday()