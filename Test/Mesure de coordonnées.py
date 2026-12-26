import cv2

# 1. Charge l'image (tu peux aussi remplacer par le flux RTSP si tu préfères)
chemin_image = '/home/ayssar/Bureau/Vision PCAyssar/calibration.png'
image = cv2.imread(chemin_image)

if image is None:
    print("Erreur : impossible de charger l'image !")
    exit()

# 2. Ouvre une fenêtre redimensionnable pour tracer le rectangle
nom_fenetre = "Trace le rectangle puis appuie sur ENTREE (ECHAP pour annuler)"
cv2.namedWindow(nom_fenetre, cv2.WINDOW_NORMAL)
cv2.resizeWindow(nom_fenetre, 1000, 600)

# Sélection du rectangle (x, y, largeur, hauteur)
x, y, w, h = cv2.selectROI(nom_fenetre, image, fromCenter=False, showCrosshair=True)
cv2.destroyAllWindows()

# 3. Calcul et affichage des coordonnées (X1, Y1, X2, Y2)
if w > 0 and h > 0:
    X1, Y1 = x, y
    X2, Y2 = x + w, y + h
    print("\n--- Coordonnées du rectangle ---")
    print(f"Format (X1, Y1, X2, Y2) : ({X1}, {Y1}, {X2}, {Y2})")
    print(f"Largeur (w) : {w} px | Hauteur (h) : {h} px")
else:
    print("Sélection annulée.")