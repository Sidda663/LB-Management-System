import mysql.connector
from mysql.connector import Error

def connect_db():
    """Establishes connection to the MySQL database."""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='root',
            password='Siddu',
            database='library_db'
        )
        return connection
    except Error as e:
        print(f"Error: {e}")
        return None

def add_book():
    """Takes input and adds a new book to the database."""
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")
    try:
        quantity = int(input("Enter Quantity: "))
    except ValueError:
        print("Invalid quantity! Please enter a number.")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        query = "INSERT INTO books (title, author, quantity) VALUES (%s, %s, %s)"
        cursor.execute(query, (title, author, quantity))
        conn.commit()
        print(f"\nBook '{title}' added successfully!")
        conn.close()

def view_books():
    """Displays all available books in the library."""
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM books")
        books = cursor.fetchall()
        
        if not books:
            print("\nNo books found in the library.")
        else:
            print("\n" + "="*50)
            print(f"{'ID':<5} {'Title':<20} {'Author':<15} {'Qty':<5}")
            print("-" * 50)
            for b in books:
                print(f"{b[0]:<5} {b[1]:<20} {b[2]:<15} {b[3]:<5}")
            print("="*50)
        conn.close()

def issue_book():
    """Issues a book to a user if available."""
    try:
        book_id = int(input("Enter Book ID to issue: "))
        user_name = input("Enter User Name: ")
    except ValueError:
        print("Invalid Book ID! Please enter a number.")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT title, quantity FROM books WHERE id = %s", (book_id,))
        book = cursor.fetchone()
        
        if book:
            title, qty = book
            if qty > 0:
                cursor.execute("INSERT INTO issued_books (book_id, user_name) VALUES (%s, %s)", (book_id, user_name))
                cursor.execute("UPDATE books SET quantity = quantity - 1 WHERE id = %s", (book_id,))
                conn.commit()
                print(f"\nBook '{title}' issued to {user_name} successfully!")
            else:
                print("\nBook Not Available (Out of Stock)")
        else:
            print("\nBook ID not found.")
        conn.close()

def return_book():
    """Handles the return of a book and increases quantity."""
    try:
        book_id = int(input("Enter Book ID being returned: "))
    except ValueError:
        print("Invalid Book ID! Please enter a number.")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT title FROM books WHERE id = %s", (book_id,))
        book = cursor.fetchone()
        
        if book:
            cursor.execute("UPDATE books SET quantity = quantity + 1 WHERE id = %s", (book_id,))
            conn.commit()
            print(f"\nBook '{book[0]}' returned successfully! Quantity updated.")
        else:
            print("\nBook ID not found.")
        conn.close()

def delete_book():
    """Deletes a book from the database by ID."""
    try:
        book_id = int(input("Enter Book ID to delete: "))
    except ValueError:
        print("Invalid Book ID! Please enter a number.")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        
        cursor.execute("SELECT title FROM books WHERE id = %s", (book_id,))
        book = cursor.fetchone()
        
        if book:
            cursor.execute("DELETE FROM books WHERE id = %s", (book_id,))
            conn.commit()
            print(f"\nBook '{book[0]}' deleted successfully!")
        else:
            print("\nBook ID not found.")
        conn.close()

def main():
    """Main program loop with menu options."""
    while True:
        print("\n--- Library Management System ---")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Delete Book")
        print("6. Exit")
        
        choice = input("Enter your choice (1-6): ")
        
        if choice == '1':
            add_book()
        elif choice == '2':
            view_books()
        elif choice == '3':
            issue_book()
        elif choice == '4':
            return_book()
        elif choice == '5':
            delete_book()
        elif choice == '6':
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1-6.")

if __name__ == "__main__":
    main()
