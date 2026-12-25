import numpy as np
import cv2

choix = input("Couleur? ").lower()

if choix == "jaune":
    chemin = "/Jaune.JPEG"
elif choix == "rouge":
    chemin = "/Rouge.JPEG"
elif choix == "violet":
    chemin = "/Violet.JPEG"
elif choix == "gris":
    chemin = "/Metal.JPEG"
elif choix == "noir":
    chemin = "/Noir.JPEG"
elif choix == "bleu":
    chemin = "Bleu.JPEG"
elif choix == "vert":
    chemin = "Vert.JPEG"
else:
    print("Choix invalide !")
    exit()

image = cv2.imread(chemin, -1)

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

Seuil, ImageBinaire = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)

#analyse des contours
contours, hierarchie = cv2.findContours(ImageBinaire, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)


print ("Le seuil :",Seuil)

SEUIL_AIRE = 8000
grands = []
for c in contours:
    if cv2.contourArea(c) > SEUIL_AIRE:
        grands.append(c)

# Créer une image noire pour dessiner les contours
black_image = np.zeros_like(image)

# Dessiner tous les contours
cv2.drawContours(black_image, grands, -1, (0, 255, 0), 2)  # -1 signifie dessiner tous les contours



plus_grand = max(grands, key=cv2.contourArea)
x, y, w, h = cv2.boundingRect(plus_grand)

cv2.line(image, (x, y),         (x + w, y),     (255, 0, 0), 5)  # haut
cv2.line(image, (x + w, y),     (x + w, y + h), (255, 0, 0), 5)  # droite
cv2.line(image, (x + w, y + h), (x, y + h),     (255, 0, 0), 5)  # bas
cv2.line(image, (x, y + h),     (x, y),         (255, 0, 0), 5)  # gauche

print (x, y, w, h)  #On imprime les coordonées obtenue avec la fonction boundingRect

COULEURS = {
    "rouge":  [((0, 70, 51), (10, 255, 255)), ((170, 70, 51), (180, 255, 255))],
    "orange": [((11, 70, 51), (22, 255, 255))],
    "jaune":  [((23, 70, 51), (33, 255, 255))],
    "vert":   [((34, 70, 51), (85, 255, 255))],
    "bleu":   [((90, 70, 51), (130, 255, 255))],
    "violet": [((131, 70, 51), (169, 255, 255))],
    "noir":   [((0, 0, 0),    (180, 255, 50))],
    "gris":   [((0, 0, 51),   (180, 69, 200))],
    "blanc":  [((0, 0, 201),  (180, 69, 255))],
}


def trouver_couleur(image_hsv, masque_piece):  
    meilleur_nom, meilleur_nb = "inconnue", 0
    for nom, plages in COULEURS.items():
        masque = np.zeros_like(masque_piece)
        for bas, haut in plages:
            masque = cv2.bitwise_or(masque, cv2.inRange(image_hsv, np.array(bas), np.array(haut)))
        masque = cv2.bitwise_and(masque, masque_piece)    
        nb = cv2.countNonZero(masque)
        if nb > meilleur_nb:
            meilleur_nom, meilleur_nb = nom, nb
    return meilleur_nom


image_hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV) 

for c in grands:
    masque_piece = np.zeros_like(gray) 
    cv2.drawContours(masque_piece, [c], -1, 255, -1)       
    couleur = trouver_couleur(image_hsv, masque_piece)



cv2.namedWindow('Image', cv2.WINDOW_NORMAL)

cv2.resizeWindow('Image', 500, 400)

cv2.imshow('Image', image)

cv2.destroyAllWindows()

