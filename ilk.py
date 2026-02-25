liste=["elma","armut","muz","çilek","karpuz"]

liste.append("üzüm")
print(liste)

liste.insert(2,"ejder")
liste.extend(["ejder","ananas"])
print(liste)

liste.remove("ananas")
silinen=liste.pop()

del liste[0]
liste.clear()

print(liste,"silinen eleman:",silinen)