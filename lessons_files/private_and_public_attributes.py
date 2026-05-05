import re

class SimpleAccount():
    def __init__(self, name :str, email :str):
        self.name = name #public attr
        self.__email = email #private attr
        self._type = "simple" #protected attr

    def hello(self) -> str:
        return f"Account ({self._type}) of {self.name} with email: '{self.__email}'"

simple_acc = SimpleAccount("User", "user@domain.net")

print(simple_acc.name)
try:
    print(simple_acc.__email)
except AttributeError as e:
    print(f"Error {e}")

print(simple_acc._type)
print(simple_acc.hello())
print("-" * 20)

simple_acc.name = "Simple2"
simple_acc.email = "noname@domain.net"
simple_acc._type = "no_type"
print(simple_acc.name)
print(simple_acc._type)
print(simple_acc.hello())
print("-" * 20)

class SecretAccount(SimpleAccount):
    secret_code_min_len = 3

    @classmethod
    def check_secret_code(cls, value):
        if not isinstance(value, str) or len(value) < cls.secret_code_min_len:
            raise ValueError(f"Secret code must be string and longer than {cls.secret_code_min_len}")

    def __init__(self, name, email, secret_code = ''):
        super().__init__(name, email)
        self._type = "secret"
        self.__code = secret_code

    # Setter
    def set_secret_code(self, secret_code :str):
        self.check_secret_code(secret_code)
        self.__code = secret_code

    # Getter
    def get_secret_code(self):
        return self.__code

    # Private method
    def __secret_info(self):  # private method
        return f"Agent has code name: {self.__code}"

    # Public method
    def report(self):  # private method
        return f"Report for user {self.name}: '{self.__secret_info()}'"

admin = SecretAccount("Admin", "admin@nodomain.net")
print(admin.hello())
try:
    print(admin.__secret_info())
except AttributeError as e:
    print(f"Error {e}")
print(admin.report())

admin.name = "SuperAdmin"
try:
    admin.set_secret_code("yt")
except ValueError as e:
    print(f"Error {e}")
print(admin.report())
admin.set_secret_code("admin_007")

print(admin.hello())
print(admin.report())
print("-" * 20)

# Use Python name mangling syntax
print(admin._SecretAccount__code)
admin._SecretAccount__code = "super_admin"
print(admin.hello())
print(admin.report())
print("-" * 20)

class BaseAccount():
    min_name_length :int = 2
    email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    @classmethod
    def is_valid_email(cls, email):
        return re.match(cls.email_pattern, email) is not None

    def __init__(self, name :str, email :str):
        self.__name = name      # private attribute
        self.__email = email    # private attribute
        self.__description = "" # private attribute

    # Getter for name
    def get_name(self) -> str:
        return self.__name

    # Setter for name with validation
    def set_name(self, name :str):
        if isinstance(name, str) and len(name) > self.min_name_length:
            self.__name = name
        else:
            raise ValueError(f"Name must be a string longer than {self.min_name_length} characters")

    # Getter for email
    def get_email(self) -> str:
        return self.__email

    # Setter for email with validation
    def set_email(self, email :str) -> None:
        if self.is_valid_email(email):
            self.__email = email
        else:
            raise ValueError(f"Email must contain '@', domain name and be valid!")

base_account = BaseAccount("No", "no-domain.net")
# Use getters
print(f"Name: {base_account.get_name()}, Email: {base_account.get_email()}")
# Change attributes via setters
base_account.set_name("MyName")
base_account.set_email("student@yandex.ru")
print(f"Name: {base_account.get_name()}, Email: {base_account.get_email()}")

# Check validation rules
try:
    base_account.set_name("Me")
except ValueError as e:
    print(f"Error: {e}")

try:
    base_account.set_email("email.com")
except ValueError as e:
    print(f"Error: {e}")

class WaterTemperature:
    # °C = K - 273.15
    zero_celsius :float = 273.15
    # °F = (K × 9/5) - 459,67
    zero_fahrenheit :float = 459.67

    def __init__(self):
        self.__kelvin = 0

    @staticmethod
    def check_zero_kelvins_value(value :float):
        if value < 0:
            raise ValueError("The temperature in kelvin cannot be less than 0")

    # Getter
    @property
    def kelvin(self):
        return self.__kelvin

    # Setter
    @kelvin.setter
    def kelvin(self, value :float):
        self.__kelvin = value

    # Getter
    @property
    def celsius(self):
        return self.__kelvin - self.zero_celsius

    # Setter
    @celsius.setter
    def celsius(self, value :float):
        __kelvin = value + self.zero_celsius
        self.check_zero_kelvins_value(__kelvin)
        self.__kelvin = __kelvin

    # Calculate property from __kelvin attribute
    @property
    def fahrenheit(self):
        return self.__kelvin * 9 / 5 - self.zero_fahrenheit

    @fahrenheit.setter
    def fahrenheit(self, value :float):
        __kelvin = (value + self.zero_fahrenheit ) * 5 / 9
        self.check_zero_kelvins_value(__kelvin)
        self.__kelvin = __kelvin

print("=" * 20)
w_temp = WaterTemperature()
w_temp.celsius = 0
print(w_temp.celsius)
print(w_temp.fahrenheit)
print(w_temp.kelvin)
print("-" * 20)

w_temp.fahrenheit = 212
print(w_temp.celsius)
print(w_temp.fahrenheit)
print(w_temp.kelvin)
print("-" * 20)