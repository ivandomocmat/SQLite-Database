import sqlite3 
from datetime import date

databasekobling = sqlite3.connect("butikk.db")
c = databasekobling.cursor()
c.execute("PRAGMA foreign_key = ON")

c.execute("""
   CREATE TABLE IF NOT EXISTS inventar(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          navn TEXT NOT NULL,
          pris REAL NOT NULL,
          antall INTEGER NOT NULL
    )
""")

c.execute("""
          CREATE TABLE IF NOT EXISTS salg(
          id INTEGER PRIMARY KEY AUTOINCREMENT,
          vare_id INTEGER,
          antall INTEGER,
          dato TEXT,
          FOREIGN KEY (vare_id) REFERENCES inventar(id)
          )
      """)

def legg_til_vare():
    bok = input ("Skriv inn bok som skal bestilles:" )
    pris = float(input("pris:"))
    antall = int(input("antall:"))

    c.execute("INSERT INTO inventar (navn,pris,antall) VALUES (?,?,?)",(bok,pris,antall))
    c.execute("SELECT * FROM inventar")
    print(c.fetchall())
    databasekobling.commit()


def slett_vare():
    vare_id = input("Skriv inn vare som skal slettes:")
    c.execute("DELETE FROM inventar WHERE id = ?",(vare_id))
    databasekobling.commit()

def rediger_vare():
    vare_id= input("Skriv id til vare som skal endres:")
    resultat = c.execute("SELECT * FROM inventar WHERE id = ?"(vare_id))
    resultat = c.fetchone()
    
    inn = input(":")
    navn = resultat[1]
    pris = resultat[2]
    ant = resultat[3]
    while inn !="q":
        print(f"""
        Hva vil du redigere?
        1.Navn: {navn}
        2.Pris: {pris}
        3.Antall: {ant}
         """)
        inn = input(":")
        if inn == "1":
            navn = input("Skriv inn nytt navn:")
        elif inn =="2":
            pris = input("Skriv inn ny pris:")
        elif inn =="3":
            ant = input("Skriv inn nytt antall:")
        c.execute("UPDATE inventar")
        databasekobling.commit()

def salg():
    c.execute("SELECT * FROM inventar")
    resultat = c.fetchall()
    for vare in resultat:
        print(f"{vare[0]}.  {vare[1]} - {vare[2]}kr 2 - {vare[3]}stk")
    inn = input("Skriv inn id til vare som skal selges:")
    c.execute("SELECT * FROM inventar WHERE id = ?",(inn))
    rad = c.fetchone()
    vare_id =""
    if rad is None:
        print(f"Fant ingen vare med id {inn}")
    else:
        vare_id = inn
        antall_solgt = int(inn)
        inn = input("Skriv antall:")
        total_sum = rad[2] * antall_solgt 
        nytt_antall = rad[3] - antall_solgt
        c.execute("UPDATE inventar SET antall = ? WHERE id = ?", (nytt_antall, vare_id))
        databasekobling.commit()
        dato = str(date.today())
        c.execute(""" 
            INSERT INTO salg (vare_id,antall,dato) VALUES (?,?,?)
        """, (vare_id,antall_solgt, dato)) 
        databasekobling.commit()

        


inn = ""
while inn !="q":
    print("""
          MENY
          1.Legg til vare
          2.Slett vare
          3.Rediger vare
          4.Salg 
          """)
    inn = input(":")
    
    if inn =="1":
        legg_til_vare()
    elif inn =="2":
        slett_vare()
    elif inn =="3":
        rediger_vare()
    elif inn =="4":
        salg()
        


databasekobling.close()


