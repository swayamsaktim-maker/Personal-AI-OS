print("="*50)
print("Library Management System")
print("="*50)
books = []

def add_book():
    book = {
        "book name": input("enter book name:"),
        "author": input("enter author name:"),
        "status": "available"

    }
    books.append(book)
    print("book added successfully")
    print("current book list:")
    display_books()


def remove_book():
    name = input("enter book name:")
    for book in books:
        if book['book name'] == name:
            books.remove(book)
    print("book removed successfully")
    print("current book list:")
    display_books()

def search_book():
    name = input("enter book name:")
    for book in books:
        if book['book name'] == name:
            print(book)

def display_books():
    print("-"*40)
    print(f"{'book name':<15}{'Author':<15}{'status':<15}")
    print("-"*40)

    for book in books:
        print(f"{book['book name']:<15}{book['author']:<15}{str(book['status']):<15}")

    print("-"*40)
       
def borrow_book():
    name = input("enter book name:")
    for book in books:
        if book['book name'] == name:
            book['status'] = "borrow"

            while True:
                borrow= input("borrow another books?(yes/no)").lower()
                if borrow == "yes":
                    name = input("enter book name:")
                    for book in books:
                        if book['book name'] == name:
                            book['status'] = "borrow"
                else:
                    break



def return_book():
    name = input('enter book name:')
    for book in books:
        if book['book name'] == name:
            book['status'] = "available"

while True:
    print("1.add book")
    print("2.remove book")
    print("3.search book")
    print("4.dispkay books")
    print("5.borrow book")
    print("6.return book")
    print("7.exit")

    choice = int(input("enter your choice:"))
    if choice == 1:
        add_book()

    elif choice == 2:
        remove_book()

    elif choice == 3:
        search_book()

    elif choice == 4:
        display_books()

    elif choice == 5:
        borrow_book()

    elif choice == 6:
        return_book()

    elif choice == 7:
        print("exit")
        break

    else:
        print("invalid choice")