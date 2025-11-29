def get_shelfs_book(book_num):
    for bookshelf_num in range(book_num):
        shelf_numb = input("На какою полку добавить книгу: ")
        book_name = input("Название книги: ")
        author = input("Автор книги: ")
        book_format = "Shelf {} {'book_name' : '{}', 'authors' : '{}'}\n".format(shelf_numb, book_name, author)
        with open("Library.txt", "a", encoding="UTF-8") as file:
            file.write(book_format)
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