# -------------------------------------------------------------------------
#   INFO
# -------------------------------------------------------------------------
# Name:         Library Management System
# Purpose:      A program that handles objects in the shape of students and books
# Programmer:   Kektsune
# Date:         05/22/2026
# -------------------------------------------------------------------------

from tkinter import *

window = Tk()

# ------------------- VARIABLES ------------------- #

borrowBookGrid = None
bookAddGrid = None
bookRemoveGrid = None
memberAddGrid = None
memberRemoveGrid = None
bookGrid = None
returnBookGrid = None
memberGrid = None



# ------------------- CLASSES/OBJECTS ------------------- #

class Category: #Overarching category class shared by Book and Member

    row_num = 0

class Book(Category): 

    bookList = [] 

    def __init__(self, title, author, isbn, is_available=True): #Constructor for creating a book object
        self.title = title
        self.author = author
        self.isbn = isbn
        self.is_available = is_available

    @classmethod #Adds a new book to the library
    def add_book(cls, title, author, isbn): 
        new_book = Book(title, author, isbn, True) #With the passed in variables, make a new book
        cls.bookList.append(new_book)

    @classmethod #Removes a book from the system
    def remove_book(cls, title, author, isbn):
        for x in cls.bookList:
            if x.title == title and x.author == author and x.isbn == isbn:
                cls.bookList.remove(x)
                break

    @classmethod #Displays all books currently in the system
    def book_stats(cls):

        cls.row_num = 0

        if not cls.bookList:
            Label(bookGrid, text=f"There are no books to view at this time.").grid(row = 2, column = 0)            
            Button(bookGrid, text="Back", command=main_menu).grid(row=3, column=0)
            return

        for x in cls.bookList:
            cls.row_num += 1
            Label(bookGrid, text=f"This book's title is: {x.title} | This book's author is: {x.author} | This book's isbn is: {x.isbn} | Book availability: {x.is_available}").grid(row = cls.row_num, column = 0)
        Button(bookGrid, text="Back", command=main_menu).grid(row=cls.row_num + 1, column=0)

    @classmethod #Checks if the book is available to borrow
    def book_availability(cls, title, author, isbn):

        for x in cls.bookList:
            if x.title == title and x.author == author and x.isbn == isbn:

                if x.is_available == True:
                    x.is_available = False
                    Label(borrowBookGrid, text="Book has been borrowed!").grid(row=11, column=0)

                else: 
                    Label(borrowBookGrid, text="Book has ALREADY been borrowed!").grid(row=11, column=0)

                return


        Label(borrowBookGrid, text="Book doesn't exist").grid(row=11, column=0)

    @classmethod #Checks if the book is valid for returning
    def return_state(cls, title, author, isbn):

        for x in cls.bookList:
            if x.title == title and x.author == author and x.isbn==isbn:

                if x.is_available == False:
                    x.is_available = True
                    Label(returnBookGrid, text="Book has been returned!").grid(row=11, column=0)
                else:
                    Label(returnBookGrid, text="Book is already back in the library").grid(row=11, column=0)

                return
            
        Label(returnBookGrid, text="Book doesn't exist").grid(row=11, column=0)
                

class Member(Category):

    memberList = []

    def __init__(self, first_name, last_name, id): #Constructor for creating a member object
        self.first_name = first_name
        self.last_name = last_name
        self.id = id

    @classmethod #Adds a member to the system
    def add_member(cls, first_name, last_name, id):
        new_member = Member(first_name, last_name, id)
        cls.memberList.append(new_member)

    @classmethod #Removes a member from the system
    def remove_member(cls, first_name, last_name, id):
        for x in cls.memberList:
            if x.first_name == first_name and x.last_name == last_name and x.id == id:
                cls.memberList.remove(x)
                break

    @classmethod #A function that lists all members and their values/stats
    def member_stats(cls):

        cls.row_num = 0

        if not cls.memberList:
            Label(memberGrid, text="There are no members at this time.").grid(row=2, column=0)
            Button(memberGrid, text="Back", command=main_menu).grid(row=3, column=0)

        for x in cls.memberList:
            cls.row_num += 1
            Label(memberGrid, text=f"This member's name is {x.first_name} {x.last_name} | Their ID number is: {x.id}").grid(row=cls.row_num, column=0)
        
        if cls.row_num != 0:
            Button(memberGrid, text="Back", command=main_menu).grid(row=cls.row_num + 1, column=0)



# ------------------- FUNCTIONS ------------------- #

# Checks the list of books in the library
def book_check():
    global bookGrid

    systemGrid.grid_forget()

    bookGrid = Frame(window)
    bookGrid.grid(row=0, column=0)

    bookGridText = Label(bookGrid, text="List of Books Menu")
    bookGridText.grid(row=0, column=0)

    Label(bookGrid, text="----------------------------").grid(row=1, column=0)

    Book.book_stats()

# The menu for adding a book to the library, prompts the user for book info
def book_add_menu(): 
    global bookTitleEntry, bookAuthorEntry, bookISBNEntry, bookAddGrid

    systemGrid.grid_forget()

    bookAddGrid = Frame(window)
    bookAddGrid.grid(row=0, column=0)

    bookAddText = Label(bookAddGrid, text="Add Book Menu")
    bookAddText.grid(row=0, column=0)
    


    Label(bookAddGrid, text="----------------------------").grid(row=1, column=0)

    bookTitlePrompt = Label(bookAddGrid, text="Type the name of the book below:")
    bookTitlePrompt.grid(row=2, column=0)

    bookTitleEntry = Entry(bookAddGrid)
    bookTitleEntry.grid(row=3, column=0)



    bookAuthorPrompt = Label(bookAddGrid, text="Type the name of the author of the book below:")
    bookAuthorPrompt.grid(row=4, column=0)

    bookAuthorEntry = Entry(bookAddGrid)
    bookAuthorEntry.grid(row=5, column=0)



    bookISBNPrompt = Label(bookAddGrid, text="Type an ISBN for the book below:")
    bookISBNPrompt.grid(row=6, column=0)

    bookISBNEntry = Entry(bookAddGrid)
    bookISBNEntry.grid(row=7, column=0)

    Label(bookAddGrid, text="----------------------------").grid(row=8, column=0)

    bookDetailsSubmit = Button(bookAddGrid, text="Submit", command=book_add)
    bookDetailsSubmit.grid(row=9, column=0)

    bookAddBack = Button(bookAddGrid, text="Back", command=main_menu)
    bookAddBack.grid(row=10, column=0)

#On button press, submit the information added in the entry boxes, pass to add_book class method
def book_add():
    title = bookTitleEntry.get()
    author = bookAuthorEntry.get()
    isbn = bookISBNEntry.get()

    Book.add_book(title, author, isbn) 

    Label(bookAddGrid, text="Book has been added").grid(row=11, column=0)

    bookTitleEntry.delete(0,END)
    bookAuthorEntry.delete(0,END)
    bookISBNEntry.delete(0,END)

# The menu for adding a member, prompts user for member/person information
def member_add_menu(): 
    global memberFirstEntry, memberLastEntry, memberIDEntry, memberAddGrid

    systemGrid.grid_forget()

    memberAddGrid = Frame(window)
    memberAddGrid.grid(row=0, column=0)

    memberAddText = Label(memberAddGrid, text="Add Member Menu")
    memberAddText.grid(row=0, column=0)
    


    Label(memberAddGrid, text="----------------------------").grid(row=1, column=0)

    memberFirstPrompt = Label(memberAddGrid, text="Type the first name of the new member below:")
    memberFirstPrompt.grid(row=2, column=0)

    memberFirstEntry = Entry(memberAddGrid)
    memberFirstEntry.grid(row=3, column=0)



    memberLastPrompt = Label(memberAddGrid, text="Type the last name of the new member below:")
    memberLastPrompt.grid(row=4, column=0)

    memberLastEntry = Entry(memberAddGrid)
    memberLastEntry.grid(row=5, column=0)



    memberIDPrompt = Label(memberAddGrid, text="Type an ID for the new member below:")
    memberIDPrompt.grid(row=6, column=0)

    memberIDEntry = Entry(memberAddGrid)
    memberIDEntry.grid(row=7, column=0)

    Label(memberAddGrid, text="----------------------------").grid(row=8, column=0)

    memberDetailsSubmit = Button(memberAddGrid, text="Submit", command=member_add)
    memberDetailsSubmit.grid(row=9, column=0)

    memberAddBack = Button(memberAddGrid, text="Back", command=main_menu)
    memberAddBack.grid(row=10, column=0)

#On button click, add a member, passing in their information to the add_member class method
def member_add():
    first_name = memberFirstEntry.get()
    last_name = memberLastEntry.get()
    id = memberIDEntry.get()

    Member.add_member(first_name, last_name, id)

    Label(memberAddGrid, text="Member has been added").grid(row=11, column=0)

    memberFirstEntry.delete(0,END)
    memberLastEntry.delete(0,END)
    memberIDEntry.delete(0,END)

# The menu for removing a book, prompts user for book information
def remove_book_menu():
    global bookTitleRemovalEntry, bookAuthorRemovalEntry, bookISBNRemovalEntry, bookRemoveGrid

    systemGrid.grid_forget()

    bookRemoveGrid = Frame(window)
    bookRemoveGrid.grid(row=0, column=0)

    bookRemoveText = Label(bookRemoveGrid, text="Remove Book Menu")
    bookRemoveText.grid(row=0, column=0)

    Label(bookRemoveGrid, text="----------------------------").grid(row=1, column=0)

    bookTitleRemovalPrompt = Label(bookRemoveGrid, text="Enter the title of the book you want to remove: ")
    bookTitleRemovalPrompt.grid(row=2, column=0)

    bookTitleRemovalEntry = Entry(bookRemoveGrid)
    bookTitleRemovalEntry.grid(row=3, column=0)

    bookAuthorRemovalPrompt = Label(bookRemoveGrid, text="Enter the author of the book that you want to remove: ")
    bookAuthorRemovalPrompt.grid(row=4, column=0)

    bookAuthorRemovalEntry = Entry(bookRemoveGrid)
    bookAuthorRemovalEntry.grid(row=5, column=0)

    bookISBNRemovalPrompt = Label(bookRemoveGrid, text="Enter the ISBN of the book you want to remove: ")
    bookISBNRemovalPrompt.grid(row=6, column=0)

    bookISBNRemovalEntry = Entry(bookRemoveGrid)
    bookISBNRemovalEntry.grid(row=7, column=0)

    Label(bookRemoveGrid, text="----------------------------").grid(row=8, column=0)

    bookRemovalDetailSubmit = Button(bookRemoveGrid, text="Submit", command=book_removal)
    bookRemovalDetailSubmit.grid(row=9, column=0)

    bookRemoveBack = Button(bookRemoveGrid, text="Back", command=main_menu)
    bookRemoveBack.grid(row=10, column=0)

# On button click, removes the book with the matching information from the library entirely
def book_removal():
    title = bookTitleRemovalEntry.get()
    author = bookAuthorRemovalEntry.get()
    isbn = bookISBNRemovalEntry.get()

    Book.remove_book(title,author,isbn)

    Label(bookRemoveGrid, text="Book has been removed").grid(row=11, column=0)

    bookTitleRemovalEntry.delete(0,END)
    bookAuthorRemovalEntry.delete(0,END)
    bookISBNRemovalEntry.delete(0,END)

# The menu for removing a member, prompts the user for information on the member
def remove_member_menu():
    global memberFirstRemovalEntry, memberLastRemovalEntry, memberIDRemovalEntry, memberRemoveGrid

    systemGrid.grid_forget()

    memberRemoveGrid = Frame(window)
    memberRemoveGrid.grid(row=0, column=0)

    memberRemoveText = Label(memberRemoveGrid, text="Remove Member Menu")
    memberRemoveText.grid(row=0, column=0)

    Label(memberRemoveGrid, text="----------------------------").grid(row=1, column=0)

    memberFirstRemovalPrompt = Label(memberRemoveGrid, text="Enter the first name of the member you want to remove: ")
    memberFirstRemovalPrompt.grid(row=2, column=0)

    memberFirstRemovalEntry = Entry(memberRemoveGrid)
    memberFirstRemovalEntry.grid(row=3, column=0)

    memberLastRemovalPrompt = Label(memberRemoveGrid, text="Enter the last name of the member you want to remove: ")
    memberLastRemovalPrompt.grid(row=4, column=0)

    memberLastRemovalEntry = Entry(memberRemoveGrid)
    memberLastRemovalEntry.grid(row=5, column=0)

    memberIDRemovalPrompt = Label(memberRemoveGrid, text="Enter the ID of the member you want to remove: ")
    memberIDRemovalPrompt.grid(row=6, column=0)

    memberIDRemovalEntry = Entry(memberRemoveGrid)
    memberIDRemovalEntry.grid(row=7, column=0)

    Label(memberRemoveGrid, text="----------------------------").grid(row=8, column=0)

    memberRemovalDetailSubmit = Button(memberRemoveGrid, text="Submit", command=member_removal)
    memberRemovalDetailSubmit.grid(row=9, column=0)

    memberRemoveBack = Button(memberRemoveGrid, text="Back", command=main_menu)
    memberRemoveBack.grid(row=10, column=0)

# On button click, collects the information from the entry boxes and uses it to remove a member (passes in via remove_member)
def member_removal():
    first_name = memberFirstRemovalEntry.get()
    last_name = memberLastRemovalEntry.get()
    id = memberIDRemovalEntry.get()

    Member.remove_member(first_name, last_name, id)

    Label(memberRemoveGrid, text="Member has been removed").grid(row=11, column=0)

    memberFirstRemovalEntry.delete(0,END)
    memberLastRemovalEntry.delete(0,END)
    memberIDRemovalEntry.delete(0,END)

# Prompts the user for book information to borrow a book
def borrow_book():
    global borrowBookGrid, borrowTitleEntry, borrowAuthorEntry, borrowISBNEntry

    systemGrid.grid_forget()

    borrowBookGrid = Frame(window)
    borrowBookGrid.grid(row=0, column=0)

    borrowBookText = Label(borrowBookGrid, text="Borrow Book Menu")
    borrowBookText.grid(row=0, column=0)

    Label(borrowBookGrid, text="----------------------------").grid(row=1, column=0)

    borrowTitlePrompt = Label(borrowBookGrid, text="Enter the title of the book you wish to borrow: ")
    borrowTitlePrompt.grid(row=2, column=0)

    borrowTitleEntry = Entry(borrowBookGrid)
    borrowTitleEntry.grid(row=3, column=0)

    borrowAuthorPrompt = Label(borrowBookGrid, text="Enter the author of the book you want to borrow: ")
    borrowAuthorPrompt.grid(row=4, column=0)

    borrowAuthorEntry = Entry(borrowBookGrid)
    borrowAuthorEntry.grid(row=5, column=0)

    borrowISBNPrompt = Label(borrowBookGrid, text="Enter the ISBN of the book you want to borrow: ")
    borrowISBNPrompt.grid(row=6, column=0)

    borrowISBNEntry = Entry(borrowBookGrid)
    borrowISBNEntry.grid(row=7, column=0)

    Label(borrowBookGrid, text="----------------------------").grid(row=8, column=0)

    borrowSubmit = Button(borrowBookGrid, text="Submit", command=check_availability)
    borrowSubmit.grid(row=9, column=0)

    borrowBack = Button(borrowBookGrid, text="Back", command=main_menu)
    borrowBack.grid(row=10, column=0)

# Passes in input from entry widgets to check for availability in book_availability
def check_availability():
    title = borrowTitleEntry.get()
    author = borrowAuthorEntry.get()
    isbn = borrowISBNEntry.get()

    Book.book_availability(title, author, isbn)

    borrowTitleEntry.delete(0,END)
    borrowAuthorEntry.delete(0,END)
    borrowISBNEntry.delete(0,END)

# A menu that prompts the user for book information to return their book
def return_book():
    global returnBookGrid, returnTitleEntry, returnAuthorEntry, returnISBNEntry

    systemGrid.grid_forget()

    returnBookGrid = Frame(window)
    returnBookGrid.grid(row=0, column=0)

    returnBookText = Label(returnBookGrid, text="Return Book Menu")
    returnBookText.grid(row=0, column=0)

    Label(returnBookGrid, text="----------------------------").grid(row=1, column=0)

    returnTitlePrompt = Label(returnBookGrid, text="Enter the title of the book you wish to return: ")
    returnTitlePrompt.grid(row=2, column=0)

    returnTitleEntry = Entry(returnBookGrid)
    returnTitleEntry.grid(row=3, column=0)

    returnAuthorPrompt = Label(returnBookGrid, text="Enter the author of the book you want to return: ")
    returnAuthorPrompt.grid(row=4, column=0)

    returnAuthorEntry = Entry(returnBookGrid)
    returnAuthorEntry.grid(row=5, column=0)

    returnISBNPrompt = Label(returnBookGrid, text="Enter the ISBN of the book you want to return: ")
    returnISBNPrompt.grid(row=6, column=0)

    returnISBNEntry = Entry(returnBookGrid)
    returnISBNEntry.grid(row=7, column=0)

    Label(returnBookGrid, text="----------------------------").grid(row=8, column=0)

    returnSubmit = Button(returnBookGrid, text="Submit", command=check_state)
    returnSubmit.grid(row=9, column=0)

    returnBack = Button(returnBookGrid, text="Back", command=main_menu)
    returnBack.grid(row=10, column=0)

#Verifies that the book can be returned
def check_state():
    title = returnTitleEntry.get()
    author = returnAuthorEntry.get()
    isbn = returnISBNEntry.get()

    Book.return_state(title, author, isbn)

    returnTitleEntry.delete(0,END)
    returnAuthorEntry.delete(0,END)
    returnISBNEntry.delete(0,END)

# Checks all members that exist in the system
def member_list_menu():
    global memberGrid

    systemGrid.grid_forget()

    memberGrid = Frame(window)
    memberGrid.grid(row=0, column=0)

    memberGridText = Label(memberGrid, text="List of Members Menu")
    memberGridText.grid(row=0, column=0)

    Label(memberGrid, text="----------------------------").grid(row=1, column=0)

    Member.member_stats()

#Creates and Displays the Main menu
def main_menu():
    global systemGrid

    if borrowBookGrid != None:
        borrowBookGrid.grid_forget()

    if bookAddGrid != None:
        bookAddGrid.grid_forget()

    if bookRemoveGrid != None:
        bookRemoveGrid.grid_forget()

    if memberAddGrid != None:
        memberAddGrid.grid_forget()
    
    if memberRemoveGrid != None:
        memberRemoveGrid.grid_forget()

    if bookGrid != None:
        bookGrid.grid_forget()

    if returnBookGrid != None:
        returnBookGrid.grid_forget()

    if memberGrid != None:
        memberGrid.grid_forget()

    systemGrid = Frame(window)
    systemGrid.grid(row=0, column=0)

    title = Label(systemGrid, text="Library Management System")
    title.grid(row=0, column=0)

    Label(systemGrid, text="----------------------------").grid(row=1, column=0)

    bookStock = Button(systemGrid, text="1. Check Book Stats", command=book_check)
    bookStock.grid(row=2, column=0)

    bookAdd = Button(systemGrid, text="2. Add Book to Library", command=book_add_menu)
    bookAdd.grid(row=3, column=0)

    bookRemove = Button(systemGrid, text="3. Remove Book from Library", command=remove_book_menu)
    bookRemove.grid(row=4, column=0)

    borrowBook = Button(systemGrid, text="4. Borrow Book", command=borrow_book)
    borrowBook.grid(row=5, column=0)

    returnBook = Button(systemGrid, text="5. Return Book", command=return_book)
    returnBook.grid(row=6, column=0)

    addMemberButton = Button(systemGrid, text="6. Add Member", command=member_add_menu)
    addMemberButton.grid(row=7, column=0)

    removeMemberButton = Button(systemGrid, text="7. Remove Member", command=remove_member_menu)
    removeMemberButton.grid(row=8, column=0)

    checkMemberButton = Button(systemGrid, text="8. View All Members", command=member_list_menu)
    checkMemberButton.grid(row=9, column=0)

    Label(systemGrid, text="----------------------------").grid(row=10, column=0)

    exitButton = Button(systemGrid, text="Exit", command=window.destroy)
    exitButton.grid(row=11, column=0)

main_menu()

window.mainloop()
