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
@dataclass
class Account():
    user_name :str
    role :str = "user"

acc1 = Account("Student", "student")
acc2 = Account("Admin", "admin")

print(acc1)
print(acc2)
print(acc2.user_name)
print(acc2.role)
print(repr(acc1))
print(repr(acc2))