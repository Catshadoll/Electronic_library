def get_shelfs_book(book_num):
    for num in range(book_num):
        shelf_numb = input("На какою полку добавить книгу: ")
        book_name = input("Название книги: ")
        author = input("Автор книги: ")
        book_format = {'book_name': book_name, 'author': author}
        shelf_format = "Shelf {} {}\n".format(shelf_numb, book_format)
        with open("Library.txt", "a", encoding="UTF-8") as file:
            file.write(shelf_format)
    return "Книги добавлены"


def read_file_library():
    with open("Library.txt", "r", encoding="UTF-8") as file:
        for line in file:
            clean_line = line.strip()
            print(clean_line)


def main():
    book_num = int(input("Сколько книг вам нужно добавить? "))
    print(get_shelfs_book(book_num))
    read_file_library()

if __name__ == "__main__":
    main()