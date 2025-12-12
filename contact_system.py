import mysql.connector

# ----------------- MySQL Connection ------------------
def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",   # your MySQL password (usually empty in XAMPP)
        database="contact_db"
    )

# ----------------- Add Contact ------------------
def add_contact():
    name = input("Enter Name: ")
    phone = input("Enter Phone Number: ")
    email = input("Enter Email: ")

    conn = get_connection()
    cur = conn.cursor()

    query = "INSERT INTO contacts (name, phone, email) VALUES (%s, %s, %s)"
    cur.execute(query, (name, phone, email))
    conn.commit()

    print("\nContact Added Successfully!\n")
    conn.close()

# ----------------- Update Contact Phone ------------------
def update_phone():
    name = input("Enter the Name to Update Phone: ")
    new_phone = input("Enter New Phone Number: ")

    conn = get_connection()
    cur = conn.cursor()

    query = "UPDATE contacts SET phone = %s WHERE name = %s"
    cur.execute(query, (new_phone, name))
    conn.commit()

    print("\nPhone Number Updated!\n")
    conn.close()

# ----------------- Delete Contact ------------------
def delete_contact():
    name = input("Enter Name to Delete: ")

    conn = get_connection()
    cur = conn.cursor()

    query = "DELETE FROM contacts WHERE name = %s"
    cur.execute(query, (name,))
    conn.commit()

    print("\nContact Deleted!\n")
    conn.close()

# ----------------- Search Contact by Name ------------------
def search_contact():
    name = input("Enter Name to Search: ")

    conn = get_connection()
    cur = conn.cursor()

    query = "SELECT * FROM contacts WHERE name = %s"
    cur.execute(query, (name,))
    result = cur.fetchone()

    if result:
        print("\n--- Contact Found ---")
        print("ID:", result[0])
        print("Name:", result[1])
        print("Phone:", result[2])
        print("Email:", result[3])
    else:
        print("\nNo contact found!")
    
    print()
    conn.close()

# ----------------- Show All Contacts ------------------
def show_all():
    conn = get_connection()
    cur = conn.cursor()

    query = "SELECT * FROM contacts"
    cur.execute(query)
    results = cur.fetchall()

    print("\n--- All Contacts ---")
    for row in results:
        print(f"ID: {row[0]} | Name: {row[1]} | Phone: {row[2]} | Email: {row[3]}")
    print()

    conn.close()

# ----------------- Menu System ------------------
def menu():
    while True:
        print("\n===== Contact Management System =====")
        print("1. Add Contact")
        print("2. Update Phone Number")
        print("3. Delete Contact")
        print("4. Search by Name")
        print("5. Show All Contacts")
        print("6. Exit")

        choice = input("Enter choice (1-6): ")

        if choice == "1":
            add_contact()
        elif choice == "2":
            update_phone()
        elif choice == "3":
            delete_contact()
        elif choice == "4":
            search_contact()
        elif choice == "5":
            show_all()
        elif choice == "6":
            print("Exiting Program...")
            break
        else:
            print("Invalid Choice! Try Again.")

# ---------------- Run the App -----------------------
menu()
