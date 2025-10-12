# Filtriranje i sortiranje

STOP_WORDS = ['i', 'u', 'na', 'je', 'se', 'su', 's', 'za', 'o', 'a', 'pa', 'te', 'li', 'da']

# Funkcija za učitavanje teksta iz datoteke
def ucitaj_tekst(filepath):
    try:
        with open(filepath,'r',encoding='utf-8') as file:
            sadrzaj = file.read()
        return sadrzaj
    except FileNotFoundError:
        print(f'Datoteka {filepath} nije pronađena.')
        return None

# Funkcija za pročiščavanje teksta
def ocisti_tekst(tekst):
    import string
    tekst = tekst.lower()
    for znak in string.punctuation:
        tekst = tekst.replace(znak, "")
    return tekst

# Funkcija za brojanje riječi
def broji_rijeci(lista_rijeci):
    brojac_rijeci = {}
    for rijec in lista_rijeci:
        if rijec in brojac_rijeci:
            brojac_rijeci[rijec] += 1
        else:
            brojac_rijeci[rijec] = 1
    return brojac_rijeci

# Funkcija za uklanjanje stop words
def ukloni_stop_words(rjecnik_frekvencija, stop_words_lista):
    novi = {}
    for rijec, broj in rjecnik_frekvencija.items():
        if rijec not in stop_words_lista:
            novi[rijec] = broj
    return novi

# Funkcija za sortiranje i ispis top 15 riječi
def sortiraj_i_ispisi(rjecnik_frekvencija):
    sortirana_lista = sorted(rjecnik_frekvencija.items(), key=lambda item: item[1], reverse=True)
    print("\n--- Top 15 najčešćih riječi ---")
    for i, (rijec, broj) in enumerate(sortirana_lista[:15], start=1):
        print(f"{i}. {rijec}: {broj}")
    print("-------------------------------")

# Glavni program
if __name__ == "__main__":
    filepath = "tekst.txt"
    print(f"Učitavam tekst iz datoteke: {filepath}")
    
    ucitani_tekst = ucitaj_tekst(filepath)
    
    if ucitani_tekst:
        print("Učitani tekst je:")
        print(ucitani_tekst[:200], "...")  # samo prvih 200 znakova za pregled
        
        ucitani_tekst = ocisti_tekst(ucitani_tekst)
        print("\nOčišćeni tekst:")
        print(ucitani_tekst[:200], "...")  # samo prvih 200 znakova
        
        lista_rijeci = ucitani_tekst.split()
        frekvencije = broji_rijeci(lista_rijeci)
        
        ocisceni = ukloni_stop_words(frekvencije, STOP_WORDS)
        sortiraj_i_ispisi(ocisceni)
    else:
        print("Greška pri učitavanju datoteke.")


