n = int(input("Entrez un entier : "))
factorielle = 1
for i in range(1, n + 1):
    factorielle *= i
print(f"{n}! = {factorielle}")