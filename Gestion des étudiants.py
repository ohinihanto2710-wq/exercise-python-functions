etudiants = {"Alice": 14, "Bob": 17, "Clara": 12, "David": 19}

# Afficher tous les étudiants
for nom, note in etudiants.items():
    print(f"{nom} : {note}")

# Moyenne
moyenne = sum(etudiants.values()) / len(etudiants)
print(f"Moyenne : {moyenne:.2f}")

# Meilleur étudiant
meilleur = max(etudiants, key=etudiants.get)
print(f"Meilleur étudiant : {meilleur} ({etudiants[meilleur]})")