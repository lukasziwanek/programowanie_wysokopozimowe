# Prosty system biblioteki napisany obiektowo
# Część 3 - dodane elementy programowania funkcyjnego


class Book:

    def __init__(self, title, author, copies):
        self.title = title
        self.author = author
        self.total_copies = copies
        self._copies = copies

    @property
    def available(self):
        return self._copies > 0

    @property
    def copies(self):
        return self._copies

    def borrow(self):
        if not self.available:
            raise ValueError("Brak egzemplarzy tej książki")
        self._copies -= 1

    def return_copy(self):
        if self._copies < self.total_copies:
            self._copies += 1

    def borrowed_count(self):
        # ile sztuk jest aktualnie wypożyczonych
        return self.total_copies - self._copies

    def __str__(self):
        return f"{self.title} - {self.author} ({self._copies}/{self.total_copies})"


class User:

    def __init__(self, login, password, role):
        self.login = login
        self._password = password
        self.role = role

    def authenticate(self, password):
        return self._password == password

    def menu(self):
        raise NotImplementedError()


class Reader(User):

    def __init__(self, login, password):
        super().__init__(login, password, "reader")
        self.borrowed = []
        self.extension_requests = []
        self.reservations = []

    def menu(self):
        print("\n--- MENU CZYTELNIKA ---")
        print("1 - pokaż książki")
        print("2 - wypożycz książkę")
        print("3 - moje książki")
        print("4 - przedłuż książkę")
        print("5 - szukaj książki")
        print("6 - pokaż dostępne książki")
        print("7 - sortuj książki")
        print("8 - zarezerwuj książkę")
        print("0 - wyloguj")


class Librarian(User):

    def __init__(self, login, password):
        super().__init__(login, password, "librarian")

    def menu(self):
        print("\n--- MENU BIBLIOTEKARZA ---")
        print("1 - pokaż książki")
        print("2 - kto co wypożyczył")
        print("3 - prośby o przedłużenie")
        print("4 - szukaj książki")
        print("5 - pokaż dostępne książki")
        print("6 - sortuj książki")
        print("7 - statystyki")
        print("0 - wyloguj")


class Library:

    def __init__(self):
        self.books = []
        self.users = []
        self.extension_requests = []
        self.reservations = []

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, user):
        self.users.append(user)

    def login(self, login, password):
        for user in self.users:
            if user.login == login and user.authenticate(password):
                return user
        return None

    def show_books(self):
        print("\nLista książek:")
        for i, book in enumerate(self.books):
            print(i + 1, "-", book)

    # funkcja wyższego rzędu - przyjmuje inną funkcję jako argument
    def show_filtered_books(self, predicate):
        books = list(filter(predicate, self.books))

        if len(books) == 0:
            print("Nic nie znaleziono")
            return

        print("\nWyniki:")
        for i, book in enumerate(books):
            print(i + 1, "-", book)

    def search_books(self):
        phrase = input("Podaj frazę z tytułu albo autora: ").lower()

        # filter + lambda
        self.show_filtered_books(
            lambda book: phrase in book.title.lower() or phrase in book.author.lower()
        )

    def show_available_books(self):
        # list comprehension
        available_books = [book for book in self.books if book.copies > 0]

        if len(available_books) == 0:
            print("Brak dostępnych książek")
            return

        print("\nDostępne książki:")
        for i, book in enumerate(available_books):
            print(i + 1, "-", book)

    def show_sorted_books(self):
        print("\nSortowanie:")
        print("1 - po tytule")
        print("2 - po autorze")
        print("3 - po liczbie dostępnych sztuk")

        choice = input("Wybierz: ")

        if choice == "1":
            # sorted + lambda
            sorted_books = sorted(self.books, key=lambda book: book.title)
        elif choice == "2":
            # sorted + lambda
            sorted_books = sorted(self.books, key=lambda book: book.author)
        elif choice == "3":
            # sorted + lambda
            sorted_books = sorted(self.books, key=lambda book: book.copies, reverse=True)
        else:
            print("Zła opcja")
            return

        print("\nPosortowane książki:")
        for i, book in enumerate(sorted_books):
            print(i + 1, "-", book)

    def borrow_book(self, reader):
        self.show_books()

        try:
            number = int(input("Wybierz numer książki: ")) - 1

            if number < 0 or number >= len(self.books):
                print("Nie ma takiej książki")
                return

            book = self.books[number]

            book.borrow()
            reader.borrowed.append(book)

            print("Wypożyczono książkę")

        except Exception as e:
            print("Błąd:", e)

    def reserve_book(self, reader):
        self.show_books()

        try:
            number = int(input("Wybierz numer książki do rezerwacji: ")) - 1

            if number < 0 or number >= len(self.books):
                print("Nie ma takiej książki")
                return

            book = self.books[number]

            if book.available:
                print("Ta książka jest dostępna, więc nie trzeba jej rezerwować")
                return

            reservation = {
                "reader": reader,
                "book": book
            }

            reader.reservations.append(reservation)
            self.reservations.append(reservation)

            print("Zarezerwowano książkę")

        except:
            print("Błąd danych")

    def has_reservation(self, book):
        # filter + lambda, sprawdzamy czy ktoś zarezerwował daną książkę
        found = list(filter(lambda r: r["book"] == book, self.reservations))
        return len(found) > 0

    def show_reader_books(self, reader):
        print("\nTwoje książki:")

        if len(reader.borrowed) == 0:
            print("Nie masz nic wypożyczonego")
            return

        for i, book in enumerate(reader.borrowed):
            print(i + 1, "-", book.title)

    def add_extension_request(self, reader):
        self.show_reader_books(reader)

        if len(reader.borrowed) == 0:
            return

        try:
            number = int(input("Którą książkę przedłużyć: ")) - 1

            if number < 0 or number >= len(reader.borrowed):
                print("Nie ma takiej książki")
                return

            book = reader.borrowed[number]

            request = {
                "reader": reader,
                "book": book
            }

            reader.extension_requests.append(request)
            self.extension_requests.append(request)

            print("Wysłano prośbę")

        except:
            print("Błąd danych")

    def show_all_borrowed_books(self):
        print("\nKto co ma:")

        found = False

        for user in self.users:
            if isinstance(user, Reader):
                for book in user.borrowed:
                    print(user.login, "-", book.title)
                    found = True

        if not found:
            print("Brak wypożyczeń")

    def handle_extension_requests(self):
        print("\nProśby:")

        if len(self.extension_requests) == 0:
            print("Brak próśb")
            return

        for i, r in enumerate(self.extension_requests):
            book = r["book"]

            if self.has_reservation(book):
                info = "JEST REZERWACJA"
            else:
                info = "brak rezerwacji"

            print(i + 1, "-", r["reader"].login, "->", book.title, "-", info)

        try:
            number = int(input("Wybierz prośbę: ")) - 1

            if number < 0 or number >= len(self.extension_requests):
                print("Nie ma takiej prośby")
                return

            decyzja = input("Akceptować? (t/n): ")

            r = self.extension_requests[number]
            reader = r["reader"]

            if decyzja == "t":
                print("Zaakceptowano")
            else:
                print("Odrzucono")

            reader.extension_requests.remove(r)
            self.extension_requests.remove(r)

        except:
            print("Błąd")

    def show_stats(self):
        print("\n--- STATYSTYKI ---")

        # comprehension - lista czytelników
        readers = [user for user in self.users if isinstance(user, Reader)]

        # map - liczba wypożyczeń u wszystkich czytelników
        active_borrowings = sum(map(lambda reader: len(reader.borrowed), readers))

        # max + lambda - najpopularniejsza książka
        most_popular = max(self.books, key=lambda book: book.borrowed_count())

        # sorted + lambda - czytelnicy po liczbie książek
        sorted_readers = sorted(readers, key=lambda reader: len(reader.borrowed), reverse=True)

        # dict comprehension - login -> liczba książek
        reader_stats = {reader.login: len(reader.borrowed) for reader in sorted_readers}

        print("Najpopularniejsza książka:", most_popular.title)
        print("Liczba aktywnych wypożyczeń:", active_borrowings)

        print("Czytelnicy wg liczby wypożyczonych książek:")
        for login, count in reader_stats.items():
            print(login, "-", count)


def create_library():
    lib = Library()

    lib.add_book(Book("Pan Tadeusz", "Mickiewicz", 3))
    lib.add_book(Book("Lalka", "Prus", 2))
    lib.add_book(Book("Ferdydurke", "Gombrowicz", 1))

    lib.add_user(Reader("anna", "123"))
    lib.add_user(Reader("jan", "123"))
    lib.add_user(Librarian("admin", "admin"))

    return lib


def reader_panel(lib, user):
    while True:
        user.menu()
        c = input("Opcja: ")

        if c == "1":
            lib.show_books()
        elif c == "2":
            lib.borrow_book(user)
        elif c == "3":
            lib.show_reader_books(user)
        elif c == "4":
            lib.add_extension_request(user)
        elif c == "5":
            lib.search_books()
        elif c == "6":
            lib.show_available_books()
        elif c == "7":
            lib.show_sorted_books()
        elif c == "8":
            lib.reserve_book(user)
        elif c == "0":
            break
        else:
            print("Nie ma takiej opcji")


def librarian_panel(lib, user):
    while True:
        user.menu()
        c = input("Opcja: ")

        if c == "1":
            lib.show_books()
        elif c == "2":
            lib.show_all_borrowed_books()
        elif c == "3":
            lib.handle_extension_requests()
        elif c == "4":
            lib.search_books()
        elif c == "5":
            lib.show_available_books()
        elif c == "6":
            lib.show_sorted_books()
        elif c == "7":
            lib.show_stats()
        elif c == "0":
            break
        else:
            print("Nie ma takiej opcji")


def main():
    lib = create_library()

    while True:
        print("\n=== SYSTEM BIBLIOTEKI ===")
        print("1 - login")
        print("0 - koniec")

        c = input("Wybierz: ")

        if c == "1":
            login = input("Login: ")
            password = input("Hasło: ")

            user = lib.login(login, password)

            if user is None:
                print("Złe dane")
            else:
                print("Zalogowano jako:", user.login)

                if isinstance(user, Reader):
                    reader_panel(lib, user)
                else:
                    librarian_panel(lib, user)

        elif c == "0":
            print("Koniec programu")
            break
        else:
            print("Zła opcja")


main()