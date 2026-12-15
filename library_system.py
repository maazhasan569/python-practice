import json
books = {
    101: {
        "title": "Python Basics",
        "author": "John Smith",
        "available": True
    },
    102: {
        "title": "Learning JavaScript",
        "author": "David Miller",
        "available": True
    },
    103: {
        "title": "The Art of Programming",
        "author": "Robert Wilson",
        "available": True
    },
    104: {
        "title": "Clean Code",
        "author": "Robert Martin",
        "available": True
    },
    105: {
        "title": "Deep Learning",
        "author": "Ian Goodfellow",
        "available": True
    },
    106: {
        "title": "Automate the Boring Stuff",
        "author": "Al Sweigart",
        "available": True
    }
}

# 1. Add Book
# 2. Borrow Book
# 3. Return Book
# 4. View Available Books
# 5. Library Statistics
# 6. Exit

def generateId():
    currentIds = len(list(book.items())) + 100
    return currentIds + 1

exit = True
user_arr = []
while(exit) :
    available_books = 0
    option = input("Enter option btw 1-6")

    if 0< int(option) <7:
        print("enter a valid option btw 1-6")
        continue

    
    if option == "1" :
        user_booktitle = input("Enter a book name")
        for book in books:
            if user_booktitle.lower() == books["title"].lower():
                print("book cant be added , it already exists")


        book_author = input("Enter your book author")
        new_id = generateId()
        books[new_id] = {
            "title" : user_booktitle,
            "author" : book_author,
            "available" : True
        }

    elif option == "2" :
        isbook_found = False
        if len(user_arr) > 3 : 
            print("U cant borrow any more books")
            continue

        book_id = input("enter book id")

        for key,val in books.items():
            if book_id == key : isbook_found = True



        if not isbook_found:
            print("Book not found")
            continue

        if not books[book_id]["available"] : 
            print("book not available")
            continue


        book[book_id]["available"] = True

    elif option == "3" :

        book_id = input("enter a book Id")

        for key,val in books.items():
             if book_id == key : isbook_found = True
    
        if not isbook_found:
            print("Book not found")
            continue


        book[book_id]["available"] = True

        

    elif option == "4":
        isavailable = False

        for key,val in book.items():

            if book[key]["available"] : 
                count += 1
                isavailable = True
                print(f"id : {book[key]}\ntitle = {book[key]["title"]}\nauthor : {book[key]["title"]}")


        if not isavailable :
            print("no book available")


    elif option == "5":

        total_books = len(list(book))
        print(f"Total books{len(list(book))}\nAvailable books:{available_books}\nBorrowed:{total_books-available_books}" )
