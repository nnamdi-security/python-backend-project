from library.data_storage import load_books, save_books
from library.books import get_all_books, get_one_book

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

    return 400, "I cannot read this slip"


request_method = input("Window: ")

code, message = book_request(request_method)

print(code)
print(message)