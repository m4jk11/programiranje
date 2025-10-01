#rijecnik (dictionary)
kosarica = {}

print(f"Prazna košarica: {kosarica}")
print(f"tip: {type(kosarica)}")

kosarica["jabuka"] = 15
kosarica["kreke"] = 23
kosarica["mandarine"] = 3

print(f"napunjena košarica: {kosarica}")

kosarica["jabuka"]=kosarica["jabuka"]+5
print(f"ažurirana košarica: {kosarica}")

broj_mandarina = kosarica["mandarine"]
print(f"Broj mandarina: {broj_mandarina}")

try: 
    broj_kruska =kosarica["kruska"]
    print(f"broj kruska: {broj_kruska}")
except Exception as e:
    print(f"Greška: {e}")
