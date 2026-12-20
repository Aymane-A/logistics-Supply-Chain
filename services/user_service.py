
from models.users import User


class UserService:

    def __init__(self):
        self.users = {}

    def add_user(self, user: User):
        if user.email in self.users:
            raise ValueError("User already exists")

        self.users[user.email] = user

    def get_user(self, email: str):
        email = email.lower()

        if email not in self.users:
            raise ValueError("User not found")

        return self.users[email]

    def get_all_users(self):
        return list(self.users.values())

    def deactivate_user(self, email: str):
        user = self.get_user(email)
        user.is_active = False

    def activate_user(self, email: str):
        user = self.get_user(email)
        user.is_active = True

    def get_active_users(self):
        result = []

        for user in self.users.values():
            if user.is_active:
                result.append(user)

        return result
