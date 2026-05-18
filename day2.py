user_data = []

while True:
    print("\n1. Register User")
    print("2. Search User")
    print("3. Show All Users")
    print("4. Exit")

    choice=int(input("Enter your choice: "))

   # Add user
    if choice == 1:
        id = int(input("Enter user id: "))
        name = input("Enter user name: ")
        email = input("Enter user email: ")
        address = input("Enter user address: ")

        qualifications = []   

        n = int(input("How many qualifications: "))

        for i in range(n):
            q = {}
            q["class"] = input("Enter qualification (10th/12th/etc): ")
            q["year_passed"] = int(input("Enter passing year: "))
            qualifications.append(q)

        user_data.append({
            "id": id,
            "name": name,
            "email": email,
            "address": address,
            "qualification": qualifications
        })

        print("User registered successfully!")

# Search user
    elif choice==2:
        search_id=int(input("Enter user id: "))
        found=False

        for user in user_data:
            if user["id"]==search_id:
                print("User found:", user)
                found=True
                break

        if not found:
            print("User not found!")

    # Show all users
    elif choice==3:
        print("User Records:")
        for user in user_data:
            print(user)


    elif choice==4:
        print("Exiting...")
        break

    else:
        print("Invalid choice!")