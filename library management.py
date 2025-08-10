import mysql.connector

mydb=mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    port=3306,
    database="library"
)

mycursor = mydb.cursor()
# mycursor.execute("create database library")
# mycursor.execute(" CREATE TABLE IF NOT EXISTS books (book_id INT PRIMARY KEY,title VARCHAR(100),author VARCHAR(100),genre VARCHAR(50),quantity INT) ")


def add_book():
    print("Add a New Book")
    book_id = int(input("Enter book ID: "))
    title = input("Enter book title: ")
    author = input("Enter author name: ")
    genre = input("Enter genre: ")
    qty = int(input("Enter quantity: "))

    try:
        mycursor.execute("INSERT INTO books (book_id, title, author, genre, quantity) VALUES (%s, %s, %s, %s, %s)",(book_id, title, author, genre, qty))
        mydb.commit()
        print("Book added to the library.")
    except mysql.connector.Error as e:
        print("Error while adding book:", e)


def view_books():
    mycursor.execute("SELECT * FROM books")
    rows = mycursor.fetchall()
    print("List of Books:")
    for row in rows:
        print("ID:", row[0], "| Title:", row[1], "| Author:", row[2], "| Genre:", row[3], "| Qty:", row[4])
    if not rows:
        print("No books available.")


def issue_book():
    book_id = int(input("Enter book ID to issue: "))
    mycursor.execute("SELECT quantity FROM books WHERE book_id = %s", (book_id,))
    res = mycursor.fetchone()
    if res:
        if res[0] > 0:
            mycursor.execute("UPDATE books SET quantity = quantity - 1 WHERE book_id = %s", (book_id,))
            mydb.commit()
            print("Book issued.")
        else:
            print("Book not available right now.")
    else:
        print("Book ID not found.")


def return_book():
    b_id = int(input("Enter book ID to return: "))
    mycursor.execute("SELECT * FROM books WHERE book_id = %s", (b_id,))
    if mycursor.fetchone():
        mycursor.execute("UPDATE books SET quantity = quantity + 1 WHERE book_id = %s", (b_id,))
        mydb.commit()
        print("Book returned successfully.")
    else:
        print("Book ID doesn't exist in the system.")


def remove_book():
    b_id = int(input("Enter book ID to delete: "))
    mycursor.execute("DELETE FROM books WHERE book_id = %s", (b_id,))
    mydb.commit()
    print("Book deleted if existed.")


def search_book():
    key = input("Enter title or author keyword: ")
    q = "SELECT * FROM books WHERE title LIKE %s OR author LIKE %s"
    mycursor.execute(q, ('%' + key + '%', '%' + key + '%'))
    result = mycursor.fetchall()
    if result:
        print("\nSearch Results:")
        for row in result:
            print("ID:", row[0], "| Title:", row[1], "| Author:", row[2], "| Genre:", row[3], "| Qty:", row[4])
    else:
        print("No matching books found.")


def main_menu():
    while True:
        print("\nLibrary Management")
        print("1. Add Book")
        print("2. View Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. Delete Book")
        print("6. Search Book")
        print("7. Exit")

        ch = input("Select an option (1-7): ")
        if ch == '1':
            add_book()
        elif ch == '2':
            view_books()
        elif ch == '3':
            issue_book()
        elif ch == '4':
            return_book()
        elif ch == '5':
            remove_book()
        elif ch == '6':
            search_book()
        elif ch == '7':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.")


main_menu()
