import abc

class SimpleClass():
    class_counter: int = 0

    def __init__(self, name):
        self.name = name
        self.instance_counter: int = 0

    def ping_instance_counter(self) -> None:
        self.instance_counter += 1

    def get_instance_counter(self) -> int:
        return self.instance_counter

    def ping_class_counter_in_instance(self) -> None:
        self.class_counter += 1

    def get_class_counter_in_instance(self) -> int:
        return self.class_counter

    @classmethod
    def ping_class_counter(cls) -> None:
        cls.class_counter += 1

    @classmethod
    def get_class_counter(cls) -> int:
        return cls.class_counter

class AbstractUser(abc.ABC):
    all_user_counter: int = 0
    role: str

    def __init__(self, name):
        self.name = name
        AbstractUser.all_user_counter += 1

    def get_role(self) -> str:
        if self.role is None:
            raise ValueError("Class attribute 'role' not found")
        return self.role

    @classmethod
    def ping_user(cls) -> None:
        cls.all_user_counter +=1

    @classmethod
    def get_all_user_counter(cls) -> int:
        return cls.all_user_counter

class Guest(AbstractUser):
    role: str = "guest"

class User(AbstractUser):
    user_count: int = 0
    role: str = "user"

class Admin(User):
    admin_count: int =0
    role: str = "admin"

    def __init__(self, name):
        super().__init__(name)
        self.__class__.admin_count += 1


def show_user_info(user: AbstractUser):
    print(f"User with role {user.get_role()}")
    print(f"All users: {user.all_user_counter}")

def show_users_classes_work():
    all_users = []
    admins = []
    for i in range(1, 4):
        admin = Admin("Admin-" + str(i))
        admins.append(admin)
        all_users.append(admin)
        show_user_info(admin)


    guest = Guest("Guest-1")
    user1 = User("User-1")
    user2 = User("User-2")
    all_users.append(guest)
    all_users.append(user1)
    all_users.append(user2)

    print("-" * 10)
    print(f"All users: {AbstractUser.all_user_counter}")
    print(f"Admins count: {Admin.admin_count}")

show_users_classes_work()


def show_counters(obj) -> None:
    print(
        f"Instance instance_counter: {obj.get_instance_counter()}",
        f", class_counter: {SimpleClass.get_class_counter()}",
        f", class_counter vs instance: {obj.get_class_counter_in_instance()}"
    )

def show_simple_class_work() -> None:
    for i in range(1,4):
        instance = SimpleClass("Simple-" + str(i))
        show_counters(instance)

        instance.ping_instance_counter()
        show_counters(instance)

        SimpleClass.ping_class_counter()
        show_counters(instance)

        instance.ping_class_counter()
        show_counters(instance)

        instance.ping_class_counter_in_instance()
        show_counters(instance)
        print("-" * 10)

#show_simple_class_work()