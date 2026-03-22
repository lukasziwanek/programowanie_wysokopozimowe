# Zajęcia 1, biblioteka

#Liosty

ksiazki = [
    {"tytul": "Pan Tadeusz", "autor": "Adam Mickiewicz", "liczba_sztuk": 3},
    {"tytul": "Lalka", "autor": "Boleslaw Prus", "liczba_sztuk": 2},
    {"tytul": "Quo Vadis", "autor": "Henryk Sienkiewicz", "liczba_sztuk": 4},
    {"tytul": "Dziady", "autor": "Adam Mickiewicz", "liczba_sztuk": 1},
    {"tytul": "Zemsta", "autor": "Aleksander Fredro", "liczba_sztuk": 2}
]

uzytkownicy = [
    {"login": "ania", "haslo": "ania123", "rola": "czytelnik", "wypozyczenia": []},
    {"login": "jan", "haslo": "jan123", "rola": "czytelnik", "wypozyczenia": []},
    {"login": "ola", "haslo": "ola123", "rola": "czytelnik", "wypozyczenia": []}
]


#Logowanie uzytkowników
def logowanie():
    proby = 0

    while proby < 3:
        print("\n--- Logowanie ---")
        login = input("Podaj login: ")
        haslo = input("Podaj hasło: ")

        for uzytkownik in uzytkownicy:
            if uzytkownik["login"] == login and uzytkownik["haslo"] == haslo:
                print("Witaj w bibliotece")
                return uzytkownik

        proby += 1
        print("Nieprawidłowy login lub hasło.")
        print("Pozostało prób:", 3 - proby)

    print("Przekroczono liczbę prób logowania. Program zostanie zamkniety.")
    return None


#Menu
def wyswietl_menu():
    print("\n--- MENU GŁÓWNE ---")
    print("1. Przeglądaj katalog")
    print("2. Wypożycz książkę")
    print("3. Moje wypożyczenia")
    print("4. Wyloguj")


#Wyswietlanie książek
def przegladaj_katalog():
    print("\n--- KATALOG KSIĄŻEK ---")
    for ksiazka in ksiazki:
        print("Tytuł:", ksiazka["tytul"])
        print("Autor:", ksiazka["autor"])
        print("Dostępne sztuki:", ksiazka["liczba_sztuk"])
        print("-" * 30)


#Wypożyczanie książek
def wypozycz_ksiazke(zalogowany_uzytkownik):
    print("\n--- WYPOŻYCZANIE KSIĄŻKI ---")
    tytul = input("Podaj tytuł książki: ")

    for ksiazka in ksiazki:
        if ksiazka["tytul"].lower() == tytul.lower():
            if ksiazka["liczba_sztuk"] > 0:
                ksiazka["liczba_sztuk"] -= 1
                zalogowany_uzytkownik["wypozyczenia"].append(ksiazka["tytul"])
                print("Książka została wypożyczona.")
            else:
                print("Brak dostępnych sztuk tej książki.")
            return

    print("Nie znaleziono książki o podanym tytule.")


#Pokazywanie wypożyczonych książek
def moje_wypozyczenia(zalogowany_uzytkownik):
    print("\n--- MOJE WYPOŻYCZENIA ---")

    if len(zalogowany_uzytkownik["wypozyczenia"]) == 0:
        print("Nie masz obecnie wypożyczonych książek.")
    else:
        for nr, tytul in enumerate(zalogowany_uzytkownik["wypozyczenia"], start=1):
            print(str(nr) + ".", tytul)


#Uruchomienie funkcji
def main():
    zalogowany_uzytkownik = logowanie()

    if zalogowany_uzytkownik is None:
        return

    while True:
        wyswietl_menu()
        wybor = input("Wybierz opcję: ")

        if wybor == "1":
            przegladaj_katalog()
        elif wybor == "2":
            wypozycz_ksiazke(zalogowany_uzytkownik)
        elif wybor == "3":
            moje_wypozyczenia(zalogowany_uzytkownik)
        elif wybor == "4":
            print("Wylogowano z systemu.")
            break
        else:
            print("Nieprawidłowa opcja. Spróbuj ponownie.")


main()