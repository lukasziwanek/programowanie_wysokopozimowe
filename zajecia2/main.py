# Prosty system biblioteki napisany obiektowo


class Book:

    def __init__(self, title, author, copies):
        # podstawowe dane książki
        self.title = title
        self.author = author
        self.total_copies = copies

        # liczba dostępnych egzemplarzy (ukryta)
        self._copies = copies

    @property
    def available(self):
        # sprawdzamy czy jest chociaż jedna dostępna książka
        return self._copies > 0

    def borrow(self):
        # wypożyczenie książki
        if not self.available:
            raise ValueError("Brak egzemplarzy tej książki")
        self._copies -= 1

    def return_copy(self):
        # zwrot książki
        if self._copies < self.total_copies:
            self._copies += 1

    def __str__(self):
        # żeby ładnie się wyświetlało
        return f"{self.title} - {self.author} ({self._copies}/{self.total_copies})"


class User:

    def __init__(self, login, password, role):
        self.login = login
        self._password = password   # ukryte hasło
        self.role = role

    def authenticate(self, password):
        # sprawdzanie hasła
        return self._password == password

    def menu(self):
        # każda klasa ma swoje menu
        raise NotImplementedError()


class Reader(User):

    def __init__(self, login, password):
        super().__init__(login, password, "reader")

        # lista wypożyczonych książek
        self.borrowed = []

        # lista próśb o przedłużenie
        self.extension_requests = []

    def menu(self):
        print("\n--- MENU CZYTELNIKA ---")
        print("1 - pokaż książki")
        print("2 - wypożycz książkę")
        print("3 - moje książki")
        print("4 - przedłuż książkę")
        print("0 - wyloguj")


class Librarian(User):

    def __init__(self, login, password):
        super().__init__(login, password, "librarian")

    def menu(self):
        print("\n--- MENU BIBLIOTEKARZA ---")
        print("1 - pokaż książki")
        print("2 - kto co wypożyczył")
        print("3 - prośby o przedłużenie")
        print("0 - wyloguj")


class Library:

    def __init__(self):
        # lista książek i użytkowników
        self.books = []
        self.users = []

        # globalna lista próśb
        self.extension_requests = []

    def add_book(self, book):
        self.books.append(book)

    def add_user(self, user):
        self.users.append(user)

    def login(self, login, password):
        # proste logowanie
        for user in self.users:
            if user.login == login and user.authenticate(password):
                return user
        return None

    def show_books(self):
        print("\nLista książek:")
        for i, book in enumerate(self.books):
            print(i + 1, "-", book)

    def borrow_book(self, reader):
        # wypożyczanie książki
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

    def show_reader_books(self, reader):
        print("\nTwoje książki:")

        if len(reader.borrowed) == 0:
            print("Nie masz nic wypożyczonego")
            return

        for i, book in enumerate(reader.borrowed):
            print(i + 1, "-", book.title)

    def add_extension_request(self, reader):
        # wysyłanie prośby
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

            # dodajemy do list
            reader.extension_requests.append(request)
            self.extension_requests.append(request)

            print("Wysłano prośbę")

        except:
            print("Błąd danych")

    def show_all_borrowed_books(self):
        # lista wszystkich wypożyczeń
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
        # obsługa próśb przez bibliotekarza
        print("\nProśby:")

        if len(self.extension_requests) == 0:
            print("Brak próśb")
            return

        for i, r in enumerate(self.extension_requests):
            print(i + 1, "-", r["reader"].login, "->", r["book"].title)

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

            # usuwamy po decyzji
            reader.extension_requests.remove(r)
            self.extension_requests.remove(r)

        except:
            print("Błąd")


# tworzymy dane startowe (na sztywno)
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