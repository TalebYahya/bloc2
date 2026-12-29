volume = float(input("volume en m³ : "))
if volume < 0 :
    print("Erreur, volume invalide!")
elif volume <=6:
    prix = volume *2
    print(f"= moins de 6, a payee {prix:.2f} DH")
elif volume <=20 :
    prix = 12+(volume -6)*5
    print(f"moins de 20 m³ , a payee {prix:.2f} DH")

else :
    prix = 82+(volume-20)*8
    print(f"plus de 20 , a payee :{prix:.2f} DH")
    