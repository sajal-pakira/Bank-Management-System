import random
import string
from pathlib import Path
import json


class Bank:

    database = 'data.json'

    def __init__(self):
        self.data = self._load()

    def _load(self):
        path = Path(self.database)
        if path.exists():
            try:
                return json.loads(path.read_text())
            except:
                return []
        return []

    def _save(self):
        Path(self.database).write_text(json.dumps(self.data, indent=4))

    def _generateAccountNo(self):
        chars = random.choices(string.ascii_letters + string.digits, k=7)
        return "".join(chars)

    def find_user(self, acc, pin):
        for user in self.data:
            if user["accountNo."] == acc and user["pin"] == int(pin):
                return user
        return None

    def create(self, name, age, email, pin):
        if age < 18 or len(str(pin)) != 4:
            return None, "Invalid age or PIN"

        user = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "accountNo.": self._generateAccountNo(),
            "balance": 0
        }

        self.data.append(user)
        self._save()
        return user, "Account created"

    def deposit(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        if amount <= 0 or amount > 10000:
            return "Invalid amount"

        user["balance"] += amount
        self._save()
        return "Deposit successful"

    def withdraw(self, acc, pin, amount):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        if user["balance"] < amount:
            return f"Balance: {user['balance']}"

        user["balance"] -= amount
        self._save()
        return "Withdraw successful"

    def update(self, acc, pin, name, email, new_pin):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        if name:
            user["name"] = name
        if email:
            user["email"] = email
        if new_pin:
            user["pin"] = int(new_pin)

        self._save()
        return "Updated"

    def delete(self, acc, pin):
        user = self.find_user(acc, pin)
        if not user:
            return "User not found"

        self.data.remove(user)
        self._save()
        return "Deleted"
