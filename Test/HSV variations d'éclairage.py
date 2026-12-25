import os
import numpy as np
import cv2
import matplotlib.pyplot as plt

IMAGES_TEST = {
    "Jaune":  "/home/ayssar/Bureau/Vision/Jaune.JPEG",
    "Rouge":  "/home/ayssar/Bureau/Vision/Rouge.JPEG",
    "Violet": "/home/ayssar/Bureau/Vision/Violet.JPEG",
    "Gris":   "/home/ayssar/Bureau/Vision/Metal.JPEG",
    "Noir":   "/home/ayssar/Bureau/Vision/Noir.JPEG",
    "Bleu":   "/home/ayssar/Bureau/Vision/Bleu.JPEG",
    "Vert":   "/home/ayssar/Bureau/Vision/Vert.JPEG",
}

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

COULEURS_COURBE = {
    "Jaune":  "#fdd835",
    "Rouge":  "#e53935",
    "Violet": "#8e24aa",
    "Gris":   "#757575",
    "Noir":   "#111111",
    "Bleu":   "#1e88e5",
    "Vert":   "#43a047",
}

SEUIL_AIRE = 8000
FACTEURS_LUMINOSITE = [0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6]


def trouver_chemin_valide(chemin):
    """Vérifie le chemin et teste une variante majuscule/minuscule sur Linux."""
    if os.path.exists(chemin):
        return chemin
    dossier, nom = os.path.split(chemin)
    for f in os.listdir(dossier):
        if f.lower() == nom.lower():
            return os.path.join(dossier, f)
    return chemin


def modifier_luminosite(image_bgr, facteur):
    """Modifie la luminosité (canal V) en restant dans l'intervalle [0, 255]."""
    hsv = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2HSV).astype(np.float32)
    hsv[:, :, 2] = np.clip(hsv[:, :, 2] * facteur, 0, 255)
    return cv2.cvtColor(hsv.astype(np.uint8), cv2.COLOR_HSV2BGR)


def score_couleur_cible(image_hsv, masque_piece, couleur_attendue):
    """Retourne le % de pixels détectés pour la couleur attendue + la couleur gagnante."""
    total_pixels = cv2.countNonZero(masque_piece)
    if total_pixels == 0:
        return 0, "inconnue"

    scores = {}
    for nom, plages in COULEURS.items():
        masque = np.zeros_like(masque_piece)
        for bas, haut in plages:
            masque = cv2.bitwise_or(
                masque, cv2.inRange(image_hsv, np.array(bas), np.array(haut))
            )
        masque = cv2.bitwise_and(masque, masque_piece)
        scores[nom] = (cv2.countNonZero(masque) / total_pixels) * 100

    predite = max(scores, key=scores.get)
    return scores.get(couleur_attendue, 0), predite


# --- Lancement du test ---
resultats_lum = {label: [] for label in IMAGES_TEST}
nb_ok = 0
nb_total = 0

for label, chemin in IMAGES_TEST.items():
    chemin_reel = trouver_chemin_valide(chemin)
    image_orig = cv2.imread(chemin_reel, -1)
    if image_orig is None:
        print(f"[ERREUR] Impossible de lire : {chemin_reel}")
        continue

    gray = cv2.cvtColor(image_orig, cv2.COLOR_BGR2GRAY)
    _, binaire = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    contours, _ = cv2.findContours(binaire, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    grands = [c for c in contours if cv2.contourArea(c) > SEUIL_AIRE]

    if not grands:
        print(f"[ATTENTION] Aucun contour > {SEUIL_AIRE} px² pour {label}")
        continue

    plus_grand = max(grands, key=cv2.contourArea)
    masque_piece = np.zeros_like(gray)
    cv2.drawContours(masque_piece, [plus_grand], -1, 255, -1)

    for f in FACTEURS_LUMINOSITE:
        img_mod = modifier_luminosite(image_orig, f)
        hsv_mod = cv2.cvtColor(img_mod, cv2.COLOR_BGR2HSV)
        score, predite = score_couleur_cible(hsv_mod, masque_piece, label.lower())
        resultats_lum[label].append(score)

        pct = int((f - 1.0) * 100)
        nb_total += 1
        if predite == label.lower():
            nb_ok += 1
            etat = "OK"
        else:
            etat = f"ERREUR -> {predite}"
        print(f"{label:7s} | Lum {pct:+4d}% (x{f:.1f}) | Score={score:5.1f}% | {etat}")

print(f"\nBilan global : {nb_ok}/{nb_total} OK ({(nb_ok / nb_total * 100):.1f}%)")

# --- Graphique ---
x_labels = [f"{int((f - 1.0) * 100):+d}%" for f in FACTEURS_LUMINOSITE]
x_pos = np.arange(len(FACTEURS_LUMINOSITE))

fig, ax = plt.subplots(figsize=(10, 5.5))

for label, scores in resultats_lum.items():
    if scores:
        ax.plot(
            x_pos, scores,
            marker="o",
            linewidth=2.4 if label == "Noir" else 2.2,
            linestyle="-",
            color=COULEURS_COURBE[label],
            label=label,
            zorder=5 if label == "Noir" else 3
        )

ax.axvline(x=3, color="#64748b", linestyle="--", linewidth=1, label="Luminosité d'origine (0%)")
ax.set_xticks(x_pos)
ax.set_xticklabels(x_labels)
ax.set_ylim(0, 105)
ax.set_xlabel("Variation de luminosité simulée (canal V)")
ax.set_ylabel("Pixels reconnus comme la bonne couleur (%)")
ax.set_title("Robustesse de la détection HSV face aux variations de luminosité")
ax.grid(True, linestyle=":", alpha=0.6)
ax.legend(title="Pièce testée", bbox_to_anchor=(1.02, 1), loc="upper left")

plt.tight_layout()
plt.savefig("/home/ayssar/Bureau/Vision/test_luminosite_hsv.png", dpi=150)
plt.show()