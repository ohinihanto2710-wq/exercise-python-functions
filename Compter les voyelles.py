chaine = input("Entrez un mot : ")
voyelles = "aeiouyAEIOUY"
compte = 0
for c in chaine:
    if c in voyelles:
        compte += 1
print("Nombre de voyelles :", compte)