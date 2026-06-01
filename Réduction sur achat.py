M = int(input("Entrez votre montant: "))

if M >= 200:
    print("Vous avez droit à une remise de 20%")
    M_final = M - (M * 0.2)
elif M >= 100:
    print("Vous avez droit à une remise de 10%")
    M_final = M - (M * 0.1)
elif M >= 50:
    print("Vous avez droit à une remise de 5%")
    M_final = M - (M * 0.05)
else:
    print("Vous n'avez pas droit à une remise")
    M_final = M

print("Le montant final est:", M_final, "FCFA")