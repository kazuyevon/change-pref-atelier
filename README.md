# Connecte Filter Atelier

Script Python pour basculer automatiquement entre les préférences "Petit format" et "Grand format" choisi au préalable sur l'API Imprimerie Européenne.

## Problématique Métier

Changer des préférences d'affichage d'atelier consistait à cocher un ensemble de cases puis à sauvegarder. Basculer entre des ateliers dits "grand format" et "petit format" n'était pas efficace car on devait recommencer cette configuration manuelle à chaque fois.

Ce projet automatise cette tâche en basculant les préférences d'imprimantes favorites sur l'API Imprimerie Européenne. Le script détecte la configuration actuelle et active l'autre format.

**Note** : Cette fonctionnalité était une demande faite aux développeurs du back office mais n'a jamais été implémentée. Ce script permet de contourner ce manque.

## Prérequis

- Python 3.6 ou supérieur
- Un compte utilisateur sur l'API Imprimerie Européenne
- Une clé API valide

## Installation

1. Clonez ce dépôt ou téléchargez les fichiers

2. Installez les dépendances :
```bash
pip install -r requirements.txt
```

## Configuration

1. Créez un fichier `config.data` à la racine du projet avec le format suivant :

```
# Identifiants API Imprimerie Européenne
login=votre_nom_utilisateur
password=votre_mot_de_passe
your_api_key=votre_cle_api
```

**Important** : Ne commitez jamais le fichier `config.data` dans le dépôt Git (il est déjà dans `.gitignore`).

## Utilisation

Exécutez simplement le script :

```bash
python change_pref.py
```

Le script va :
1. S'authentifier auprès de l'API avec vos identifiants
2. Récupérer vos préférences actuelles
3. Détecter si vous êtes en mode "Petit format" (imprimante ID 1) ou "Grand format" (imprimante ID 3)
4. Basculer automatiquement vers l'autre format
5. Afficher un message de confirmation ou d'erreur

## Fonctionnement

### Détection du format

- **Petit format** : Détecté par la présence de l'imprimante ID 1 (Atelier 19)
- **Grand format** : Détecté par la présence de l'imprimante ID 3 (Atelier 74)

### Préférences configurées

Le script configure automatiquement :
- **Grand format** : Imprimantes [9, 4, 18, 19, 39, 26, 3, 59, 23]
- **Petit format** : Imprimantes [48, 41, 11, 21, 35, 10, 1, 20, 8, 29, 13, 42, 25, 36, 45, 23, 33, 34, 28, 47, 5, 49, 55, 56, 6, 15, 16, 2, 7, 43, 46, 14]
- **États de commande favoris** : [6, 18, 19, 25] (pour les deux formats)
- **Période de recherche** : 90 jours (pour les deux formats)

## Structure du projet

```
connecte-filter-atelier/
├── change_pref.py      # Script principal pour changer les préférences
├── login_ing.py        # Module d'authentification
├── config.data         # Fichier de configuration (à créer, non versionné)
├── requirements.txt    # Dépendances Python
├── .gitignore         # Fichiers ignorés par Git
└── README.md          # Ce fichier
```

## Gestion des erreurs

Le script gère les erreurs suivantes :
- Échec d'authentification
- Erreur de connexion à l'API
- Format non reconnu (ni Petit ni Grand format détecté)
- Erreurs de parsing JSON
- Erreurs lors de la mise à jour des préférences

## Sécurité

- Le fichier `config.data` contenant vos identifiants est exclu du contrôle de version
- Ne partagez jamais vos identifiants ou votre clé API
- Le fichier `.gitignore` empêche l'envoi accidentel de fichiers sensibles

## Dépendances

- `requests` : Pour les requêtes HTTP vers l'API

Voir `requirements.txt` pour les versions exactes.

## Auteur

Script développé pour contourner l'absence de fonctionnalité de bascule automatique dans le back office de l'Imprimerie Européenne.

## Licence

Ce projet est fourni tel quel, sans garantie.
