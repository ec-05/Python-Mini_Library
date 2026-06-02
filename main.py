library = {}

def menu():
    print("1-Add Book")
    print("2-Delete Book")
    print("3-Search Book")
    print("4-List Books")
    print("5-Exit")
    return

def add_book():
    book_name = input("Book Name: ").upper()
    author = input("Author: ").upper()
    publisher = input("Publisher: ")
    year = int(input("Publication Year: "))

    library[book_name] = {"author": author, "publisher": publisher, "year": year}
    print({book_name}, "has been successfully added to the library.")
    return

def delete_book():
    book_name = input("Book Name: ").upper()
    if book_name in library:
        del library[book_name]
        print({book_name}, "is being deleted from the library.")
    else:
        print("This book does not exist in the library and could not be deleted.")

def search_book():
    search_query = input("Book Name: ").upper()

    if search_query in library:
        print("You can find it in the library.")
    else:
        print("This book is not available in the library.")


while True:
    print("\n")
    menu()
    choice = int(input("Select which operation you want to perform: "))
    if choice == 1:
        add_book()
    elif choice == 2:
        delete_book()
    elif choice == 3:
        search_book()
    elif choice == 4:
        if library:
            for book_info in library.items():
                print(book_info)
        else:
            print("The library is currently empty.")
    elif choice == 5:
        print("Exiting the program...")