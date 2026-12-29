prix = float(input("prix : "))
heure = int(input("heure : "))
if heure < 0 or heure >23 : 
    print("erreur l'heure est invalide")
elif prix < 0 : 
    print("erreur le prix est invalide")
elif heure >= 20 or heure < 6 :
    prix = prix *1.5
    print(f"C'est la nuit, le prix du taxi est {prix:.2f} DH ")
else :
    print(f"le prix du taxi est {prix:.2f}")