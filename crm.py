import json
import os
import re

# File to store data
DATA_FILE = "contacts.json"

class ContactManager:
    def __init__(self):
        self.contacts = self.load_data()

    def load_data(self):
        """Loads contacts from JSON file."""
        if os.path.exists(DATA_FILE):
            try:
                with open(DATA_FILE, "r") as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError):
                return []
        return []

    def save_data(self):
        """Saves current contacts to JSON file."""
        with open(DATA_FILE, "w") as f:
            json.dump(self.contacts, f, indent=4)

    def validate_email(self, email):
        return re.match(r"[^@]+@[^@]+\.[^@]+", email)

    def validate_phone(self, phone):
        return phone.isdigit() and len(phone) >= 10

    def add_contact(self):
        print("\n--- Add New Contact ---")
        name = input("Full Name: ").strip()
        phone = input("Phone Number: ").strip()
        email = input("Email Address: ").strip()
        city = input("City: ").strip()
        company = input("Company: ").strip()

        if not name or not self.validate_email(email) or not self.validate_phone(phone):
            print("❌ Invalid input. Please ensure name is not empty, email is valid, and phone is numeric.")
            return

        contact_id = len(self.contacts) + 1
        new_contact = {
            "id": contact_id,
            "name": name,
            "phone": phone,
            "email": email,
            "city": city,
            "company": company
        }
        self.contacts.append(new_contact)
        self.save_data()
        print(f"✅ Contact '{name}' added successfully!")

    def view_contacts(self, contact_list=None):
        data = contact_list if contact_list is not None else self.contacts
        if not data:
            print("\n📭 No contacts found.")
            return

        print(f"\n{'ID':<5} | {'Name':<20} | {'Phone':<15} | {'Email':<25} | {'City':<15} | {'Company':<15}")
        print("-" * 100)
        for c in data:
            print(f"{c['id']:<5} | {c['name']:<20} | {c['phone']:<15} | {c['email']:<25} | {c['city']:<15} | {c['company']:<15}")

    def search_contacts(self):
        query = input("\nSearch by Name, Phone, or Email: ").lower()
        results = [c for c in self.contacts if query in c['name'].lower() or query in c['phone'] or query in c['email'].lower()]
        self.view_contacts(results)

    def filter_contacts(self):
        print("\n1. Filter by City\n2. Filter by Company")
        choice = input("Select choice: ")
        if choice == '1':
            city = input("Enter City: ").lower()
            results = [c for c in self.contacts if c['city'].lower() == city]
        elif choice == '2':
            company = input("Enter Company: ").lower()
            results = [c for c in self.contacts if c['company'].lower() == company]
        else:
            return
        self.view_contacts(results)

    def delete_contact(self):
        try:
            target_id = int(input("\nEnter Contact ID to delete: "))
            original_count = len(self.contacts)
            self.contacts = [c for c in self.contacts if c['id'] != target_id]
            if len(self.contacts) < original_count:
                self.save_data()
                print("🗑️ Contact deleted.")
            else:
                print("❌ ID not found.")
        except ValueError:
            print("❌ Invalid ID format.")

def main_menu():
    manager = ContactManager()
    while True:
        print("\n--- 📱 CONTACT MANAGEMENT SYSTEM ---")
        print("1. Add Contact")
        print("2. View All Contacts")
        print("3. Search Contacts")
        print("4. Filter Contacts")
        print("5. Delete Contact")
        print("6. Exit")
        
        choice = input("\nSelect an option (1-6): ")
        
        if choice == '1': manager.add_contact()
        elif choice == '2': manager.view_contacts()
        elif choice == '3': manager.search_contacts()
        elif choice == '4': manager.filter_contacts()
        elif choice == '5': manager.delete_contact()
        elif choice == '6': 
            print("Goodbye! 👋")
            break
        else:
            print("❌ Invalid selection. Try again.")

if __name__ == "__main__":
    main_menu()
    