#contact book
book = {}
menu = ('''
===== Contact Menu =====
1. Add a contact
2. View all contacts
3. Search contact
4. Update contact
5. Delete contact
6. Exit
''')
print(menu)
while True:
    choice = input("Choose an option from the menu(1-6): ")
    if choice == '1':
        name = input("Enter contact name: ")
        contact = input("Enter contact number: ")
        book[name] = contact
        print("Contact added successfully!")
    if choice == '2':
        if not book:
            print("No contacts found.")
        else:
            print("All contacts:")
            for name, contact in book.items():
                print(f"Name: {name}, Contact: {contact}")
    if choice == '3':
            search_name = input("Enter contact name to search: ")
            if search_name in book:
                 print(f"Contact found: Name: {search_name}, Contact: {book[search_name]}")
            else:
                print("Contact not found.")
    if choice == '4':
        update_name = input("Do you want to update the contact name or number? (name/number): ")
        if update_name == 'name':
            old_name = input("Enter the old contact name: ")
            if old_name in book:
                new_name = input("Enter the new contact name: ")
                book[new_name] = book.pop(old_name)
                print("Contact name updated successfully!")
                print(f"Updated contact: Name: {new_name}, Contact: {book[new_name]}")
            else:
                print("Contact not found.")
        elif update_name == 'number':
            contact_name = input("Enter the contact name: ")
            if contact_name in book:
                new_contact = input("Enter the new contact number: ")
                book[contact_name] = new_contact
                print("Contact number updated successfully!")
                print(f"Updated contact: Name: {contact_name}, Contact: {book[contact_name]}")
            else:
                print("Contact not found.")
    if choice == '5':
        delete_name = input("Enter contact name to delete: ")
        if delete_name in book:
            del book[delete_name]
            print("Contact deleted successfully!")
            print(f"Deleted contact: Name: {delete_name}, Contact: {book[delete_name]}")
        else:
           print("Contact not found.")
    if choice == '6':
        print("Exiting the program. Thank you!")
        exit()
        break                         
    if choice not in ['1', '2', '3', '4', '5', '6']:
        print("Invalid choice. Please try again.")
        
    
