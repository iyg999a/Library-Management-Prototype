class Library:
    def __init__(self):
        self.books = []
        self.Lent_Books ={}
        self.added_Books = 0
        self.total_books = 0
        self.BookList = open('BookList.txt', 'a+')
        self.LentList = open('LentList.txt', 'a+')
        self.LoadBooks()

    def LoadBooks(self):
        self.BookList.seek(0)
        for book in self.BookList:
            self.books.append(book.strip())
        self.total_books = len(self.books)

    def addBooks(self, book):
        self.books.append(book)
        self.added_Books += 1
        self.BookList.write(book+'\n')
        self.BookList.flush()

    def showAdded(self):
        print(f"{self.added_Books} books have been added")
        for item in self.books:
            print(item)

    def LentBooks(self,LentBook,User):
        if LentBook in self.books:
            self.Lent_Books[LentBook] = User
            self.books.remove(LentBook)
            self.LentList.write(f"{LentBook} has been lent to {User}\n")
            self.LentList.flush()
            self.BookList.seek(0)
            self.BookList.truncate(0)
            for book in self.books:
                self.BookList.write(book+"\n")
            self.BookList.flush()
        else:
            print(f"{LentBook} Not Found!!")

    def showInfo(self):
        print(f"The Books are:")
        for book in self.books:
            print(book)

    def closeFile(self):
        self.BookList.close()
        self.LentList.close()

    def showLent(self):
        self.LentList.seek(0)
        for line in self.LentList:
            print(line, end="")


def AddBooks(library):
    books_inc =[]
    x = input("How many books you want to enter?\n")
    for book in range(0,int(x)):
        book = input("Enter book name:")
        books_inc.append(book)
    for book in books_inc:
        library.addBooks(book)
        library.showAdded()


def LendBook(library):
    Book = input("Enter the Book You want to Borrow:")
    User = input("Enter your name:")
    library.LentBooks(Book,User)


def main():
    Library1 = Library()
    while True:
        try:
            print("Hello, Welcome to PustakShala")
            print("Choose an option from the below(1-5)")
            print("1.Add books to Library\n2.Lend Book(s)\n3.Show all Books\n4.Show Lent List\n5.Exit")
            task = int(input())
            if task == 1:
                AddBooks(Library1)
            elif task == 2:
                LendBook(Library1)
            elif task ==3:
                Library1.showInfo()
            elif task ==4:
                Library1.showLent()
            else:
                Library1.closeFile()
                break
        except ValueError:
            print("Enter Valid Option")


if __name__ == "__main__":
    main()