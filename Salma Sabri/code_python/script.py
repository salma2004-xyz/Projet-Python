from pulp import *

# Création du problème
probleme = LpProblem("Optimisation_Aeroport", LpMaximize)

# Variables de décision
x1 = LpVariable("Decollages", lowBound=0)
x2 = LpVariable("Atterrissages", lowBound=0)

# Fonction objectif
probleme += 4 * x1 + 6 * x2

# Contraintes
probleme += x1 + 3 * x2 <= 12
probleme += x1 <= 8
probleme += x2 <= 7

# Résolution
probleme.solve()

# Affichage des résultats
print("Statut :", LpStatus[probleme.status])

print("Nombre optimal de décollages =", value(x1))
print("Nombre optimal d’atterrissages =", value(x2))

print("Valeur maximale =", value(probleme.objective))