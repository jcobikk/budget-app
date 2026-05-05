import sqlite3

#funkcja laczaca sie z baza danych
def init_db():
    connect = sqlite3.connect("budget.db")
    c = connect.cursor()

    c.execute("""
            CREATE TABLE IF NOT EXISTS transactions (
              id INTEGER PRIMARY KEY AUTOINCREMENT, 
              title TEXT,
              amount REAL,
              type TEXT
              )
            """)

#funckja dodajaca transkacje do bazy danych
def add_transaction(title,amount,type_):
    connect = sqlite3.connect("budget.db")
    c = connect.cursor()

    c.execute(
        "INSERT INTO transactions (title, amount, type) VALUES (?,?,?)",
        (title, amount, type_)
    )

    connect.commit()
    connect.close()

#funkcja pokazujaca historie
def show_history():
    connect = sqlite3.connect("budget.db")
    c = connect.cursor()

    c.execute("SELECT * FROM transactions")
    rows = c.fetchall()

    connect.close()

    print("\n==== HISTORIA ====")
    for row in rows:
        print(row)

#funkcja pokazujaca balans konta
def show_balance():
    connect = sqlite3.connect("budget.db")
    c = connect.cursor()

    c.execute("SELECT amount, type FROM transactions")

    rows = c.fetchall()

    connect.close()

    balance = 0

    for amount, type_ in rows:
        if type_ == "income":
            balance += amount
        else:
            balance -= amount

    print(f"\nSALDO: {balance} zl")

#funkcja pokazujaca menu 
def show_menu(): 
    print("\n====Budżet domowy====")
    print("1. Dodaj przychód")
    print("2. Dodaj wydatek")
    print("3. Pokaż saldo")
    print("4. Pokaż historię transakcji")
    print("5. Wyjście")

#funkcja main
def main(): 
    while True:
        show_menu()
        choice = input("Wybierz opcję: ")

        if choice == "1":
            title = input("Nazwa przychodu: ")
            amount = float(input("Kwota: "))
            add_transaction(title, amount, "income")
            print("Dodano przychód :)")
        elif choice == "2":
            title = input("Nazwa wydatku: ")
            amount = float(input("Kwota: "))
            add_transaction(title, amount, "expense")
            print("Dodano wydatek.")
        elif choice == "3":
            show_balance()
        elif choice == "4":
            show_history()
        elif choice == "5":
            break
        else:
            print("Nieprawidlowa opcja!")
    
if __name__ == "__main__": #odpala plik tylko z main.py
    init_db()
    main()