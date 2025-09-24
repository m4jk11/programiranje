#Funkcija za ucitavanje teksta iz datoteke
def ucitaj_tekst(filepath):
    try:
        # Kod za otvaranje datoteke ide ovdje
        with open (filepath, "r", encoding="utf-8") as file:
            sadržaj = file.read()
        return sadržaj
    except FileNotFoundError:
        print(f"Greška: Datoteka na putanji {filepath} nije pronađena.")
        return None #Vratiti ćemo ništa ako datoteka ne postoji

# Funkcija za prociscavanje teksta
def ocisti_tekst(tekst):
    # Kod za prociscavanje ide ovdije
    tekst = tekst.lower()


if __name__ == "__main__":

    filepath = "tekst.txt"
    print(f"učitavam tekst iz datoteke: {filepath}")
    ucitani_tekst = ucitaj_tekst(filepath)
    if ucitani_tekst:
        print("učitani tekst je:")
        print(ucitani_tekst)
    else:
        print("greška pri učitavanju datoteke")
    ucitani_tekst = ucitaj_tekst(filepath)
    if ucitani_tekst:
        print("ocisceni tekst je:")
        print(ucitani_tekst)
    else:
        print("greska pri ociscavanju teksta.")
