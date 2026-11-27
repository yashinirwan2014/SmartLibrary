from database import add_book, add_member, search_books, issue_book, return_book

def main():
    while True:
        print("\nSMART LIBRARY")
        print("1 Add book | 2 Add member | 3 Search books")
        print("4 Issue book | 5 Return book | 0 Exit")
        choice = input("Choice: ").strip()
        try:
            if choice == "1":
                add_book(int(input("Book ID: ")), input("Title: "),
                         input("Author: "), int(input("Copies: ")))
                print("Book added.")
            elif choice == "2":
                add_member(int(input("Member ID: ")), input("Name: "))
                print("Member added.")
            elif choice == "3":
                results = search_books(input("Search title/author: "))
                if not results:
                    print("No matching books.")
                for book in results:
                    print(book)
            elif choice == "4":
                issue_book(int(input("Book ID: ")), int(input("Member ID: ")),
                           input("Issue date YYYY-MM-DD: "))
                print("Book issued.")
            elif choice == "5":
                return_book(int(input("Issue record ID: ")),
                            input("Return date YYYY-MM-DD: "))
                print("Book returned.")
            elif choice == "0":
                break
            else:
                print("Choose a listed option.")
        except (ValueError, TypeError) as error:
            print("Input error:", error)
        except Exception as error:
            print("Database operation failed:", error)

if __name__ == "__main__":
    main()