import json
from utils.generateId import generateId
import os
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

if not os.path.exists('books.json') : 
    with open("books.json", "w") as file:
        json.dump(books, file, indent=4)


# 1. Add Book
# 2. Borrow Book
# 3. Return Book
# 4. View Available Books
# 5. Library Statistics
# 6. Exit


exit = True
user_arr = []
borrowed_books = []
while(exit) :
    with open("books.json", "r") as file:
        books = json.load(file)
    available_books = 0
    isbook_found = False
    option = input("Enter option btw 1-6 : ")

    if not 0< int(option) <7:
        print("enter a valid option btw 1-6")
        continue

    
    if option == "1" :
        user_booktitle = input("Enter a book name : ")
        for key,val in books.items():
            
            if user_booktitle.lower() == val["title"].lower():
                print("book cant be added , it already exists")
                continue


        book_author = input("Enter your book author")
        new_id = generateId(books)
        books[new_id] = {
            "title" : user_booktitle,
            "author" : book_author,
            "available" : True
        }

        with open("books.json", "w") as file:
            json.dump(books, file, indent=4)
    elif option == "2" :
        
        if len(borrowed_books) >= 3 : 
            print("U cant borrow any more books")
            continue


        book_id = input("enter book id :")

        for key,val in books.items():
            if book_id == key : isbook_found = True



        if not isbook_found:
            print("Book not found")
            continue

        if not books[book_id]["available"] : 
            print("book not available")
            continue


        borrowed_books.append(book_id)
        books[book_id]["available"] = False
        with open("books.json", "w") as file:
            json.dump(books, file, indent=4)
        

    elif option == "3" :

        book_id = input("enter a book Id")

        
        for key,val in books.items():
             if book_id == key : isbook_found = True
    
        if not isbook_found:
            print("Book not found")
            continue

            
        print(f"id:{book_id}\ntitle:{books[book_id]["title"]}\nauthor:{books[book_id]["author"]}")
        

    elif option == "4":
        isavailable = False
        
        for key,val in books.items():

            if books[key]["available"] : 
                isavailable = True
                print(f"id : {key}\ntitle = {books[key]["title"]}\nauthor : {books[key]["author"]}")


        if not isavailable :
            print("no book available")


    elif option == "5":

        for key,val in books.items():
            if books[key]["available"] :
                available_books += 1

        total_books = len(list(books))
        print(f"Total books:{len(list(books))}\nAvailable books:{available_books}\nBorrowed:{total_books - available_books}")

    elif option == "6" :
        exit = False
        
