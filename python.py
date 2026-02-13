# Contact Management System

contacts = {}

while True:
    print("\n=========== Contact List Menu ===========")
    print("1. Create Contact")
    print("2. View Contact")
    print("3. Update Contact")
    print("4. Delete Contact")
    print("5. Search Contact")
    print("6. Count Contacts")
    print("7. Exit")

    choice = input("Enter Your Choice: ")

    # 1️⃣ add new contact Contact
    if choice == "1":
        name = input("Enter Name: ")

        if name in contacts:
            print("Contact already exists!")
        else:
            age = input("Enter Age: ")
            email = input("Enter Email: ")
            mobile = input("Enter Mobile: ")

            contacts[name] = {
                "age": int(age),
                "email": email,
                "mobile": mobile
            }

            print(f"Contact '{name}' created successfully!")

    # 2️⃣ View Contact
    elif choice == "2":
        name = input("Enter Name to View: ")

        if name in contacts:
            print("\n----- Contact Details -----")
            print("Name   :", name)
            print("Age    :", contacts[name]["age"])
            print("Email  :", contacts[name]["email"])
            print("Mobile :", contacts[name]["mobile"])
        else:
            print("Contact not found!")

    # 3️⃣ Update Contact
    elif choice == "3":
        name = input("Enter Name to Update: ")

        if name in contacts:
            age = input("Enter New Age: ")
            email = input("Enter New Email: ")
            mobile = input("Enter New Mobile: ")

            contacts[name] = {
                "age": int(age),
                "email": email,
                "mobile": mobile
            }

            print(f"Contact '{name}' updated successfully!")
        else:
            print("Contact not found!")

    # 4️⃣ Delete Contact
    elif choice == "4":
        name = input("Enter Name to Delete: ")

        if name in contacts:
            del contacts[name]
            print(f"Contact '{name}' deleted successfully!")
        else:
            print("Contact not found!")

    # 5️⃣ Search Contact
    elif choice == "5":
        search_name = input("Enter Name to Search: ").lower()
        found = False

        for name in contacts:
            if search_name in name.lower():
                print("\n----- Matching Contact Found -----")
                print("Name   :", name)
                print("Age    :", contacts[name]["age"])
                print("Email  :", contacts[name]["email"])
                print("Mobile :", contacts[name]["mobile"])
                found = True

        if not found:
            print("No matching contact found!")

    # 6️⃣ Count Contacts
    elif choice == "6":
        print(f"Total Contacts: {len(contacts)}")

    # 7️⃣ Exit
    elif choice == "7":
        print("Closing Program... Goodbye!")
        break

    else:
        print("Invalid Choice! Please try again.")
