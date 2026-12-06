

<div align="center">
<sub> <img src="https://github.com/ayssarmah/Projet-Festo/blob/main/Images/logo_IUT_Annecy_RVB.png" width="300"> </sub> 

## Projet Festo 

**Automatisation d'un bras de transfert et d'un poste de distribution / convoyeur Festo**

Pilotage par automates Siemens

![TIA Portal](https://img.shields.io/badge/TIA%20Portal-V17-009999?style=for-the-badge&logo=siemens&logoColor=white)
![Siemens](https://img.shields.io/badge/ET%20200S%20CPU%20%2B%20S7--1200-Siemens-009999?style=for-the-badge)
![Profinet](https://img.shields.io/badge/R%C3%A9seau-PROFINET-0066B3?style=for-the-badge)
![BUT GEII](https://img.shields.io/badge/BUT%20GEII-IUT%20Annecy-E30613?style=for-the-badge)

<img src="Images/Festo.jpeg" alt="Maquette Festo" width="650">

</div>



## 📑 Sommaire

- [Présentation](#-présentation)
- [Architecture matérielle](#-architecture-matérielle)
- [Documentation (wiki)](#-documentation-wiki)
- [Organisation du dépôt](#-organisation-du-dépôt)
- [Ouvrir le projet](#-ouvrir-le-projet)
- [Auteurs](#-auteurs)



## 🎯 Présentation

La partie opérative associe deux stations Festo :

- un **poste de distribution** : un magasin de pièces avec un éjecteur pneumatique, suivi d'un **convoyeur** équipé d'un bloqueur ;
- un **bras de transfert** : un manipulateur pneumatique (gauche / droite, haut / bas) avec une pince, qui déplace les pièces.

La partie opérative est commandée par un **ET 200S CPU**. Un **S7-1200** gère le pupitre opérateur (boutons-poussoirs et voyants) et le panel **KTP700 Basic**. Le pilotage et la supervision se font depuis un **Panel PC** sous **WinCC RunTime**.


## 🧰 Architecture matérielle

| | Équipement | Rôle |
|:-:|---|---|
| <img src="Images/ET200S%20illustration%20.png" width="250"> | **Siemens ET 200S CPU** | Automate de la partie opérative : lit les capteurs, commande les distributeurs et le convoyeur |
| <img src="Images/S7-1200%20illustration.png" width="250"> | **Siemens S7-1200** | Automate de supervision : lit les boutons du pupitre et commande les voyants |
| <img src="Images/KTP700%20Basic%20illustration%20.png" width="250"> | **KTP700 Basic** | Pupitre tactile constructeur |
| <img src="Images/Panel%20PC%20illustration.png" width="250"> | **Panel PC (WinCC RunTime)** | Poste de pilotage et de supervision |
| <img src="Images/Festo%20illustration%20.png" width="250"> | **Maquette Festo** | Partie opérative : magasin, éjecteur, convoyeur, bras de transfert |
| <img src="Images/Interface%20de%20supervision%20illustration.png" width="250"> | **Interface de supervision** | Partie supervision : Contrôler et transmettre les informations avec les boutons |


---

## 📚 Documentation (wiki)

Le détail de chaque étape se trouve dans le **[wiki du projet](https://github.com/ayssarmah/Projet-Festo/wiki)** :

| Page |
|---|
| 🔧 [Configuration initiale et tests des actionneurs](https://github.com/ayssarmah/Projet-Festo/wiki/Configuration-initiale-et-tests-des-actionneurs) |
| 🌐 [Configuration réseau](https://github.com/ayssarmah/Projet-Festo/wiki/Configuration-r%C3%A9seau) | 
| 🛠️ [Maintenance](https://github.com/ayssarmah/Projet-Festo/wiki/Maintenance) |

---


## 🗂️ Organisation du dépôt

```text
Projet-Festo/
├── Documents/
│ 
├── Images/                           # 
│   
├── TIA-Portal/
│   └── Projet SAe Festo.ap17         # Projet TIA Portal 
└── README.md
```


## 🚀 Ouvrir le projet

1. Cloner le dépôt :
   ```bash
   git clone https://github.com/ayssarmah/Projet-Festo.git
   ```
2. Ouvrir `TIA-Portal/Projet SAe Festo.ap17` avec **TIA Portal V17** (ou une version plus récente).

---

## 👥 Auteurs

| | | |
|---|---|---|
| **Ayssar Mahjoub** | [LinkedIn](https://fr.linkedin.com/in/ayssar-mahjoub) | [Github](https://github.com/ayssarmah) |
| **Baptiste Saulet Moës** | [LinkedIn](https://www.linkedin.com/in/baptiste-saulet-mo%C3%ABs-b90a08435/) | [Github](https://github.com/baptiste010) |

<div align="center">
<sub>Projet réalisé dans le cadre du <b>BUT Génie Électrique et Informatique Industrielle (GEII)</b>, parcours Automatisme et Informatique Industrielle (AII)</sub>
</div>
<div align="center">
<sub> IUT d'Annecy, Université Savoie Mont Blanc · 2026-2027 </sub>
</div>
