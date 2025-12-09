import numpy as np

print("--- Lab 9: ---")

# ==========================================================

print("\n[Tâche 2.1] Création de tableaux 1D et 2D")

tableau_1d = np.array([1, 2, 3, 4, 5])
print("Tableau 1D :", tableau_1d)

tableau_2d = np.array([[1, 2, 3],
                       [4, 5, 6]])
print("Tableau 2D :\n", tableau_2d)

# ==========================================================

print("\n[Tâche 2.2] Générateurs de tableaux")

zeros = np.zeros((2, 3))
print("Zeros (2x3) :\n", zeros)

ones = np.ones((3, 2))
print("Ones (3x2) :\n", ones)

progression = np.arange(0, 10, 2)
print("np.arange (0 à 10, pas 2) :", progression)

linspace = np.linspace(0, 1, 5)
print("np.linspace (5 valeurs entre 0 et 1) :", linspace)

print("Test de vectorisation (tableau_1d + 5) :", tableau_1d + 5)


# ==========================================================

print("\n[Tâche 3.1] Inspection des métadonnées")

tableaux_a_inspecter = {
    "tableau_1d": tableau_1d, 
    "tableau_2d": tableau_2d
}

for nom, tableau in tableaux_a_inspecter.items():
    print(f"\n--- Inspection de {nom} ---")
    print("dtype :", tableau.dtype)
    print("ndim  :", tableau.ndim)
    print("shape :", tableau.shape)
    print("size  :", tableau.size)
    
print("\n[Tâche 3.2] Observations sur le type")
print(f"dtype par défaut de np.zeros : {zeros.dtype}")
print(f"dtype de np.array([1, 2, 3.0]) (promotion) : {np.array([1, 2, 3.0]).dtype}")
print(f"Le type Python est toujours : {type(tableau_1d)}")


# ==========================================================

print("\n[Tâche 4.1 & 4.2] Reshape")

vecteur = np.arange(1, 10) 
print("Vecteur initial (Taille 9) :", vecteur)

matrice = vecteur.reshape((3, 3))
print("Matrice 3x3 :\n", matrice)
print("Shape 3x3 :", matrice.shape)
print("Size 3x3 :", matrice.size)


matrice_auto = vecteur.reshape((3, -1))
print("Matrice avec dimension auto (-1) :\n", matrice_auto)
print("Shape auto (-1) :", matrice_auto.shape)

# ==========================================================

print("\n[Tâche 5] Exploration supplémentaire")

array_float32 = np.array([1, 2, 3], dtype=np.float32)
print(f"Création avec dtype=float32 : {array_float32.dtype}")
array_int32 = array_float32.astype(np.int32)
print(f"Modification vers dtype=int32 : {array_int32.dtype}")

print("\nMatrice identité (np.eye(4)) :\n", np.eye(4))
print("Tableau constant (np.full((2, 2), 7)) :\n", np.full((2, 2), 7))
print("\nOpérations vectorisées (Test) :")
print("Matrice 3x3 * 10 :\n", matrice * 10)
print("np.sqrt(vecteur) :", np.sqrt(vecteur))


