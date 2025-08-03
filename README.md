PustakShala - A Simple Library Management System 📖
A beginner-friendly, command-line-based library management system built with Python. This project allows users to manage a collection of books, track lent items, and maintain a persistent record of the library's inventory through text files.

Features
Add Books: Add new books to the library's collection.

Lend Books: Mark a book as lent to a specific user, moving it from the available list to the lent list.

Return Books: Return a previously lent book back to the available collection.

View Available Books: Display a list of all books currently available for lending.

View Lent Books: Show a list of all books that are currently lent out and to whom.

Persistent Storage: All library data is automatically saved to .txt files, so your inventory is never lost.

How to Run
Prerequisites: Make sure you have Python 3 installed on your system.

Download: Clone or download the repository to your local machine.

Navigate to Directory: Open your terminal or command prompt and navigate to the project folder.

cd path/to/your/project-folder

Run the Script: Execute the main Python script.

python main.py

Follow On-Screen Instructions: The program will present a menu of options to choose from.

Files Created
This script will automatically create and manage the following files in the same directory:

BookList.txt: Stores the list of all books currently available in the library.

LentList.txt: Stores the record of all books that have been lent out, along with the user who borrowed them.

Technology Used
Python