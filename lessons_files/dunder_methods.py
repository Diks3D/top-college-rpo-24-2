from dataclasses import dataclass


class DbConnection():
    __instance = None

    def __new__(cls, *args, **kwargs):
        if cls.__instance is None:
            cls.__instance = super().__new__(cls)

        return cls.__instance

    def __init__(self, conn_string):
        self.__conn_string = conn_string

    def connect(self):
        print(f"Connect to DB: {self.__conn_string}")

    def disconnect(self):
        print(f"Disconnect from DB: {self.__conn_string}")

    def commit(self):
        print(f"Commit: Save info into DB: {self.__conn_string}")

    def rollback(self):
        print(f"Rollback: Reset operations from DB: {self.__conn_string}")

    # def __del__(self):
    #     print(f"Disconnect DB: {self.__conn_string}") #Never use it!

db1 = DbConnection("sqlite://test.sql")
db2 = DbConnection("sqlite://test2.sql")
print("db1 is db2",  db1 is db2)
print("=" * 30)

class User():
    _role = "user"

    def __init__(self, name):
        self.__name = name

    @property
    def name(self):
        return self.__name

    def __str__(self):
        return f"User {self.__name} and role {self._role}"

    def __repr__(self):
        return f"User('{self.__name}')"

user = User("Student")
print(user)
print(user.name)
print(f"Привет, {user}!")
print(repr(user))
print([user])
print("-" * 20)

user_clone = eval(repr(user)) #Danger function
print(id(user))
print(id(user_clone))
print(user is user_clone)
print(user_clone.name)
print("=" * 30)

class DBTransaction:
    def __init__(self, db_connection :DbConnection):
        self.db = db_connection

    def __enter__(self):
        print(">> Начинаем транзакцию...")
        self.db.connect()
        return self.db

    def __exit__(self, exc_type, exc_val, traceback):
        if exc_type is not None: #Any error!
            print(f">> Error: {exc_type.__name__}: {exc_val}. DO ROLLBACK!")
            self.db.rollback()

            return True
        else:
            print(">> No errors in transaction -> DO COMMIT!")
            self.db.commit()

        self.db.disconnect()

    # def __del__(self):
    #     print("-- Close DB connection self.db.close() --") # Not use it!
    #     self.db.disconnect()

print(">> Successful scenario:")
with DBTransaction(db1) as db:
    db.score = 100

print("")
print(">> Error scenario ---")
with DBTransaction(db2) as db:
    db.score = 200
    x = 1 / 0  # Except ZeroDivisionError

print(">> Script not finished!")
print("=" * 30)

class Playlist:
    def __init__(self, name: str, tracks: list):
        self.name = name
        self.tracks = tracks

    def __len__(self):
        return len(self.tracks)

my_music = Playlist("Road Trip", ["Track 1", "Track 2", "Track 3"])
print(dir(my_music))
print(len(my_music))

#https://docs.python.org/3/library/dataclasses.html
@dataclass(eq=True)
class Account():
    user_name :str
    role :str = "user"

    # def __eq__(self, other): # if @dataclass(eq=False)
    #     return self.user_name == other.user_name and self.role == other.role

acc1 = Account("Student", "student")
acc2 = Account("Admin", "admin")
acc3 = Account(user_name='Admin', role='admin')

print(acc1)
print(acc2)
print(acc2.user_name)
print(acc2.role)
print(repr(acc1))
print(repr(acc2))
print(repr(acc3))

print("acc1 == acc2", acc1 == acc2)
print("acc2 == acc3", acc2 == acc3)

class Point():

    def __init__(self, x, y):
        self._x:int = x
        self._y:int = y

    def __add__(self, other):
        if isinstance(other, Point):
            return Point(self._x + other._x, self._y + other._y) # return mew object!
        elif isinstance(other, int):
            return Point(self._x + other, self._y + other)

        return NotImplemented

    def __iadd__(self, other):
        if isinstance(other, Point):
            self._x += other._x
            self._y += other._y
            return self # return this instance

        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Point):
            return self._x == other._x and self._y == other._y

        return NotImplemented

    def __ne__(self, other):
        if isinstance(other, Point):
            return self._x != other._x and self._y != other._y

        return NotImplemented

    def __mul__(self, scalar):
        if isinstance(scalar, int):
            self._x *= scalar
            self._y *= scalar
            return self

        return NotImplemented

    def __neg__(self):
        return Point(-self._x, -self._y)

    def __pos__(self):
        return self

    def __abs__(self):
        return (self._x ** 2 + self._y ** 2) ** 0.5

    def __repr__(self):
        return f"Point('{self._x}', '{self._y}')"

pt1 = Point(2,2)
pt2 = Point(3,4)
pt3 = Point(3,4)

print(pt1)
print(pt2)
print(pt3)
print(repr(pt1))
print(repr(pt2))

pt4 = pt2 + pt2 # method __add__
print("pt2 + pt2", pt4)
print("pt1 is pt3", pt1 is pt4)
print("pt2 is pt3", pt2 is pt4)

pt1 += pt2 # method __iadd__
print("pt1 after pt1 += pt2", pt1)
print("pt1 + 3", pt1 + 3) # method __iadd__

print("pt1 == pt2", pt1 == pt2)  # method __eq__
print("pt2 == pt3", pt2 == pt3)

print("pt1 != pt2", pt1 != pt2) # method __ne__
print("pt2 != pt3", pt2 != pt3)

print("pt1", pt1)
print("pt1 * 3", pt1 * 3)

print("+pt1", +pt1) # method __pos__
print("-pt1", -pt1) # method __neg__

print("abs(pt2)", abs(pt2)) # method __abs__

import functools

@functools.total_ordering
class Version():

    def __init__(self, major, minor, patch):
        self._major: int = major
        self._minor: int = minor
        self._patch: int = patch

    @classmethod
    def from_string(cls, version_str: str):
        return Version(*map(int, version_str.split(".")))

    def __str__(self):
        return f"{self._major}.{self._minor}.{self._patch}"

    def __lt__(self, other):
        if isinstance(other, Version):
            return (self._major, self._minor, self._patch) < (other._major, other._minor, other._patch)

        return NotImplemented

    def __eq__(self, other):
        if isinstance(other, Version):
            return (self._major == other._major
                    and self._minor == other._minor
                    and self._patch == other._patch)

        return NotImplemented

    def __repr__(self):
        return f"Version('{self._major}', '{self._minor}', '{self._patch}')"

v1 = Version(1, 2, 3)
v2 = Version(1, 5, 5)
v3 = Version(1, 2, 3)

print("v1 == v2", v1 == v2) # False, method __eq__
print("v1 == v3", v1 == v3) # True, method __eq__
print("v1 != v2", v1 != v2) # True, method not __eq__
print("v1 != v3", v1 != v3) # False, method not __eq__
print("v1 < v2", v1 < v2) # True, method __lt__
print("v1 < v3", v1 < v3) # False, method __lt__
print("v1 <= v2", v1 <= v2) # True, method __lt__ and __eq__
print("v1 <= v2", v1 <= v3) # True, method __lt__ and __eq__
print("v1 > v2", v1 > v2) # False, method not __lt__
print("v1 >= v3", v1 >= v3) # True, method not __lt__ and __eq__

v4_string = str(v3)
print(v4_string)
print(repr(Version.from_string(v4_string)))