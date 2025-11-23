import csv
import os

# --- Configuration ---
CONTACTS_FILE = 'contacts.csv'

# List to hold all contact dictionaries
contacts = []

# --- Helper Functions ---

def load_contacts():
    global contacts
    if not os.path.exists(CONTACTS_FILE):
        print("No existing contacts file found. Starting with an empty list.")
        contacts = []
        return

    try:
        with open(CONTACTS_FILE, mode='r', newline='') as file:
            reader = csv.DictReader(file)
            contacts = list(reader)
            print(f"Loaded {len(contacts)} contacts.")
    except Exception as e:
        print(f"Error loading contacts: {e}")
        contacts = []

def save_contacts():
    if not contacts:
        print("Contacts list is empty. Nothing to save.")
        return

    fieldnames = ['Name', 'Phone', 'Email']
    try:
        with open(CONTACTS_FILE, mode='w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(contacts)
        print("Contacts saved successfully.")
    except Exception as e:
        print(f"Error saving contacts: {e}")

# --- CRUD Operations ---

# 1. CREATE (Add a new contact)
def add_contact():
    print("\n--- Add New Contact ---")
    name = input("Enter Name: ").strip()
    phone = input("Enter Phone Number: ").strip()
    email = input("Enter Email Address: ").strip()

    if name:
        new_contact = {
            'Name': name,
            'Phone': phone,
            'Email': email
        }
        contacts.append(new_contact)
        print(f"Contact '{name}' added successfully.")
        save_contacts()
    else:
        print("Name cannot be empty. Contact not added.")

# 2. READ (View all contacts)
def view_contacts():
    print("\n--- Contact List ---")
    if not contacts:
        print("Your contacts list is empty.")
        return

    # Determine max width for columns
    name_width = max(len(c['Name']) for c in contacts) if contacts else 4
    phone_width = max(len(c['Phone']) for c in contacts) if contacts else 5
    email_width = max(len(c['Email']) for c in contacts) if contacts else 5

    # Ensure header is at least as wide as content
    name_width = max(name_width, len('Name')) + 2
    phone_width = max(phone_width, len('Phone')) + 2
    email_width = max(email_width, len('Email')) + 2

    # Print Header
    header = (
        f"| {'#':<3} "
        f"| {'Name':<{name_width-2}} "
        f"| {'Phone':<{phone_width-2}} "
        f"| {'Email':<{email_width-2}} |"
    )
    separator = '-' * len(header)
    print(separator)
    print(header)
    print(separator)

    # Print Contacts
    for i, contact in enumerate(contacts):
        row = (
            f"| {i+1:<3} "
            f"| {contact['Name']:<{name_width-2}} "
            f"| {contact['Phone']:<{phone_width-2}} "
            f"| {contact['Email']:<{email_width-2}} |"
        )
        print(row)
    print(separator)

# Helper function to get contact index by number
def get_contact_index(prompt="Enter the number of the contact:"):
    view_contacts()
    if not contacts:
        return -1
    
    while True:
        try:
            contact_num = int(input(prompt))
            index = contact_num - 1
            if 0 <= index < len(contacts):
                return index
            else:
                print("Invalid contact number. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")
        
# 3. UPDATE (Edit an existing contact)
def update_contact():
    print("\n--- Update Contact ---")
    
    index = get_contact_index("Enter the number of the contact to update: ")
    if index == -1:
        return

    contact = contacts[index]
    print(f"Current details for contact #{index+1} ({contact['Name']}):")
    print(f"  [1] Name: {contact['Name']}")
    print(f"  [2] Phone: {contact['Phone']}")
    print(f"  [3] Email: {contact['Email']}")
    print("Press Enter to keep current value.")

    new_name = input(f"New Name ({contact['Name']}): ").strip()
    new_phone = input(f"New Phone ({contact['Phone']}): ").strip()
    new_email = input(f"New Email ({contact['Email']}): ").strip()

    if new_name:
        contact['Name'] = new_name
    if new_phone:
        contact['Phone'] = new_phone
    if new_email:
        contact['Email'] = new_email

    print(f"Contact #{index+1} updated successfully.")
    save_contacts()

# 4. DELETE (Remove a contact)
def delete_contact():
    print("\n--- Delete Contact ---")
    
    index = get_contact_index("Enter the number of the contact to delete: ")
    if index == -1:
        return

    deleted_contact = contacts.pop(index)
    print(f"Contact for '{deleted_contact['Name']}' deleted successfully.")
    save_contacts()

# --- Main Program Loop ---

def display_menu():
    print("\n==================================")
    print("Personal Contacts Manager")
    print("==================================")
    print("[1] Add New Contact (CREATE)")
    print("[2] View All Contacts (READ)")
    print("[3] Update Contact (UPDATE)")
    print("[4] Delete Contact (DELETE)")
    print("[5] Exit")
    print("----------------------------------")

def main():
    load_contacts() 

    while True:
        display_menu()
        choice = input("Enter your choice (1-5): ").strip()

        if choice == '1':
            add_contact()
        elif choice == '2':
            view_contacts()
        elif choice == '3':
            update_contact()
        elif choice == '4':
            delete_contact()
        elif choice == '5':
           
            print("\nExiting the Contacts Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 5.")

# Run the main program
if __name__ == "__main__":
    main()