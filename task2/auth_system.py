import json
import os
import hashlib
import re

# File to store user data
USER_DB = "users.json"

class AuthSystem:
    def __init__(self):
        self.users = self.load_users()

    def load_users(self):
        """Load users from JSON file."""
        if os.path.exists(USER_DB):
            try:
                with open(USER_DB, "r") as f:
                    return json.load(f)
            except:
                return {}
        return {}

    def save_users(self):
        """Save users to JSON file."""
        with open(USER_DB, "w") as f:
            json.dump(self.users, f, indent=4)

    def hash_password(self, password):
        """Create a secure SHA-256 hash of the password."""
        return hashlib.sha256(password.encode()).hexdigest()

    def validate_email(self, email):
        return re.match(r"[^@]+@[^@]+\.[^@]+", email)

    def is_strong_password(self, password):
        # Minimum 6 characters, at least one letter and one number
        return len(password) >= 6 and any(c.isdigit() for c in password)

    def register(self):
        print("\n--- 📝 User Registration ---")
        username = input("Enter Username: ").strip()
        
        if username in self.users:
            print("❌ Username already exists!")
            return

        email = input("Enter Email: ").strip()
        if not self.validate_email(email):
            print("❌ Invalid Email format!")
            return

        password = input("Enter Password (min 6 chars, include a number): ")
        if not self.is_strong_password(password):
            print("❌ Password too weak!")
            return

        # Securely hash the password
        hashed_pw = self.hash_password(password)

        self.users[username] = {
            "email": email,
            "password": hashed_pw
        }
        self.save_users()
        print(f"✅ User '{username}' registered successfully!")

    def login(self):
        print("\n--- 🔑 User Login ---")
        username = input("Username: ").strip()
        password = input("Password: ")

        if username in self.users:
            hashed_pw = self.hash_password(password)
            if self.users[username]["password"] == hashed_pw:
                print(f"🥳 Welcome back, {username}! Login successful.")
                return True
            else:
                print("❌ Incorrect password.")
        else:
            print("❌ Username not found.")
        return False

def main():
    auth = AuthSystem()
    while True:
        print("\n--- 🛡️ MULTI-USER AUTH SYSTEM ---")
        print("1. Register")
        print("2. Login")
        print("3. Exit")
        
        choice = input("\nSelect an option: ")
        
        if choice == '1':
            auth.register()
        elif choice == '2':
            auth.login()
        elif choice == '3':
            print("Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid choice.")

if __name__ == "__main__":
    main()
    
