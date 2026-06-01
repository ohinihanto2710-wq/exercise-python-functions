def statistiques(lst):
    return sum(lst), min(lst), max(lst)

s, mini, maxi = statistiques([4, 1, 8, 3, 7])
print(f"Somme : {s}, Min : {mini}, Max : {maxi}")