N = int(input("Entrez un nombre entier : "))

print("La table de multiplication de", N, "est :")
for i in range(1, 13):
    print(N, "x", i, "=", N * i)
    