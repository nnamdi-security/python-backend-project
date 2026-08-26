from library.data_storage import load_books, save_books
from library.books import get_all_books, get_one_book, add_new_book

def book_request(request_method):
    parts = request_method.split()

    if parts[0] == "GET" and parts[1] == "books":

        return 200, get_all_books()

    if parts[0] == "GET" and parts[1] == "book":
        book_id = int(parts[2])

        book = get_one_book(book_id)

        if book is None:
            return 404, "There is no such book in the liberary for now."

        return 200, book

    if parts[0] == "POST" and parts[1] == "book":
        title = input("title: ")
        author = input("author: ")
        status = input("status: ")

        new_book = add_new_book(title, author, status)

        return 201, new_book

    return 400, "I cannot read this slip"


request_method = input("Window: ")

code, message = book_request(request_method)

print(code)
print(message)