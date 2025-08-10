<h1 align="center">📚 Library Management System 📖</h1>

<p align="center">
  A simple yet effective command-line Library Management System powered by Python and MySQL.<br>
  ✨ Add, view, issue, return, delete, and search books with ease.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Language-Python-blue?style=for-the-badge&logo=python">
  <img src="https://img.shields.io/badge/Database-MySQL-orange?style=for-the-badge&logo=mysql">
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge&logo=checkmarx">
</p>

---

## 📖 Table of Contents
- [📌 Overview](#-overview)
- [🧰 Tech Stack](#-tech-stack)
- [🚀 Features](#-features)
- [📦 Installation & Setup](#-installation--setup)
- [🧪 Usage Guide](#-usage-guide)
- [💾 Data Persistence](#-data-persistence)
- [📸 Screenshots](#-screenshots)

---

## 📌 Overview
This **Library Management System** is a menu-driven Python application that interacts with a **MySQL** database.  
It allows library admins to:  
- 📗 Add new books with complete details  
- 📋 View the list of available books  
- 📤 Issue a book (quantity decreases automatically)  
- 📥 Return a book (quantity increases automatically)  
- 🗑 Delete a book from records  
- 🔍 Search for books by title or author  

All data is stored persistently in a **MySQL** database.

---

## 🧰 Tech Stack

| Component | Technology |
|-----------|------------|
| Language  | Python 3.x 🐍 |
| Database  | MySQL 🐬 |
| Libraries | `mysql-connector-python` |

---

## 🚀 Features
- ➕ **Add Book** — Store book ID, title, author, genre, and quantity  
- 📋 **View Books** — Display all books with details  
- 📤 **Issue Book** — Reduce quantity when issued  
- 📥 **Return Book** — Increase quantity when returned  
- 🗑 **Delete Book** — Remove a book record from the database  
- 🔍 **Search Book** — Find books by title or author keywords  
- 🖥 **Interactive Menu** — Easy navigation for users  

---

## 📦 Installation & Setup

### 🔧 MySQL Setup
1. Start MySQL server.  
2. Create the database and table:  
   ~~~sql
   CREATE DATABASE library;
   USE library;

   CREATE TABLE books (
     book_id INT PRIMARY KEY,
     title VARCHAR(100),
     author VARCHAR(100),
     genre VARCHAR(50),
     quantity INT
   );
   ~~~

### 🐍 Python Setup
1. Clone the repository:  
   ~~~bash
   git clone https://github.com/your-username/library-management-system.git
   cd library-management-system
   ~~~
2. Install the required library:  
   ~~~bash
   pip install mysql-connector-python
   ~~~
3. Update the database connection in the script if needed:  
   ```python
   mydb = mysql.connector.connect(
       host="localhost",
       user="root",
       password="root",
       port=3306,
       database="library"
   )
   ```
4. Run the application:  
   ~~~bash
   python main.py
   ~~~

---

## 🧪 Usage Guide
When you run the script, you’ll see:  
```
Library Management
1. Add Book
2. View Books
3. Issue Book
4. Return Book
5. Delete Book
6. Search Book
7. Exit
```
- **Option 1** → Add a new book record  
- **Option 2** → View all available books  
- **Option 3** → Issue a book (quantity decreases)  
- **Option 4** → Return a book (quantity increases)  
- **Option 5** → Delete a book from the database  
- **Option 6** → Search for a book by title or author keyword  
- **Option 7** → Exit the program  

---

## 💾 Data Persistence
The system uses **parameterized MySQL queries** to avoid SQL injection.  
Example for adding a book:  
```python
mycursor.execute(
    "INSERT INTO books (book_id, title, author, genre, quantity) VALUES (%s, %s, %s, %s, %s)",
    (book_id, title, author, genre, qty)
)
mydb.commit()
```
All changes are committed immediately to the database so data is never lost.

---

## 📸 Screenshots
*Add a book*

<img width="454" height="363" alt="Screenshot 2025-08-10 101821" src="https://github.com/user-attachments/assets/898aa126-b2f2-4f0f-97d0-de7d1f42b854" />
 

*View a book* 

<img width="754" height="393" alt="Screenshot 2025-08-10 101836" src="https://github.com/user-attachments/assets/78ea6b4e-9e15-4100-af63-a30eb14fe769" />


*Issue a book* 

<img width="459" height="272" alt="Screenshot 2025-08-10 101847" src="https://github.com/user-attachments/assets/27415a79-ef31-4cd5-b371-45c4f557cc94" />

*Search a book* 

<img width="745" height="307" alt="Screenshot 2025-08-10 101855" src="https://github.com/user-attachments/assets/82410359-f270-41bd-8078-631361616688" />



---


