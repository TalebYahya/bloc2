num1= float(input("Premier nombre :"))
num2= float(input("Deuxieme nombre :"))
if num1==0 or num2==0 :
    print(f"Produit nul")
elif (num1>0 and num2>0) or (num1<0 and num2<0) :
    print(f" Produit positif")
else :
    print(f"Produit négatif")