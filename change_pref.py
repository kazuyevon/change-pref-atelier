"""
Script de modification des préférences utilisateur sur l'API Imprimerie Européenne.

Ce script permet de basculer automatiquement entre les préférences "Petit format" et "Grand format"
en fonction des imprimeurs favorites actuellement configurées dans le compte utilisateur.
"""

import requests
import json
import sys
from login_ing import get_login

# Authentification : récupération des headers d'authentification
headers = get_login()
if headers is None:
    input("Problème de login")
    sys.exit()

# URL pour récupérer les informations de l'utilisateur connecté
url_get = f"https://api.imprimerie-europeenne.com/v1/backend/authentication/user"

# Requête GET pour récupérer les données utilisateur, notamment les préférences actuelles
response = requests.get(url_get, headers=headers)
if response.status_code != 200:
    print(f"La connexion à l'API a échoué. Code de statut : {response.status_code}")
    print(f"Réponse : {response.text}")
    input("Appuyer sur Entrée pour quitter")
    sys.exit()
else:
    print("La connexion à l'API a réussi.")
    
    try:
        # Extraction des données utilisateur depuis la réponse JSON
        data = response.json()['data']
        
        # Récupération des préférences actuelles de l'utilisateur
        favorite_printers = data['favorite_printers']  # Liste des ID d'imprimeurs favorites
        favorite_order_states = data['favorite_order_states']  # États de commande favoris
        favorite_order_period = data['favorite_order_period']  # Période de recherche des commandes (en jours)
    except KeyError as e:
        print(f"Erreur : La structure de la réponse JSON est inattendue. Champ manquant : {e}")
        print(f"Réponse reçue : {response.json()}")
        input("Appuyer sur Entrée pour quitter")
        sys.exit()
    except json.JSONDecodeError as e:
        print(f"Erreur : Impossible de décoder la réponse JSON. {e}")
        input("Appuyer sur Entrée pour quitter")
        sys.exit()
    
    # URL pour mettre à jour les préférences du compte utilisateur
    url_post = f"https://api.imprimerie-europeenne.com/v1/backend/users/account"
    
    # Ajout du header Content-Type pour indiquer que l'on envoie du JSON
    headers.update({'Content-Type': 'application/json'})
    
    # Détection du format actuel et bascule vers l'autre format
    # Si l'imprimeur ID 1 (Atelier 19 - Petit format) est dans les favoris, on suggère que l'utilisateur est en Petit format
    # on bascule vers les préférences Grand format
    pref_json = None  # Initialisation de la variable
    if 1 in favorite_printers:  # Préférences petit format détectées (Atelier 19)
        # Configuration des préférences pour le Grand format
        print("Bascule préférences en Grand format")
        pref_data_big = {
            "favorite_printers": [9, 4, 18, 19, 39, 26, 3, 59, 23],  # Liste des imprimeurs Grand format
            "favorite_order_states": [6, 18, 19, 25],  # États de commande favoris
            "favorite_order_period": 90  # Période de recherche : 90 jours
        }
        pref_json = json.dumps(pref_data_big)  # Conversion du dictionnaire en JSON
        
    # Si l'imprimeur ID 3 (Atelier 74 - Grand format) est dans les favoris, on suggère que l'utilisateur est en Grand format
    # on bascule vers les préférences Petit format
    elif 3 in favorite_printers:  # Préférences grand format détectées (Atelier 74)
        # Configuration des préférences pour le Petit format
        print("Bascule préférences en Petit format")
        pref_data_little = {
            "favorite_printers": [48, 41, 11, 21, 35, 10, 1, 20, 8, 29, 13, 42, 25, 36, 45, 23, 33, 34, 28, 47, 5, 49, 55, 56, 6, 15, 16, 2, 7, 43, 46, 14],  # Liste des imprimeurs Petit format
            "favorite_order_states": [6, 18, 19, 25],  # États de commande favoris
            "favorite_order_period": 90  # Période de recherche : 90 jours
        }
        pref_json = json.dumps(pref_data_little)  # Conversion du dictionnaire en JSON
    else:
        # Cas où ni le format petit ni grand n'est détecté
        print(f"Aucun format reconnu. Imprimeurs favorites actuelles : {favorite_printers}")
        print("Le script nécessite la présence de l'imprimeur ID 1 (Petit format) ou ID 3 (Grand format)")

    # Envoi de la requête POST uniquement si un format a été détecté
    if pref_json:
        response = requests.post(url_post, headers=headers, data=pref_json)
        
        # Vérification du statut de la réponse de mise à jour
        if response.status_code == 200:
            print("Les préférences ont été mises à jour avec succès.")
        else:
            print(f"Erreur lors de la mise à jour des préférences. Code de statut : {response.status_code}")
            print(f"Réponse : {response.text}")
    else:
        print("Aucune modification n'a été effectuée.")
    
    # Pause avant la fermeture du script pour permettre à l'utilisateur de voir le résultat
    input("Appuyer sur Entrée pour quitter")
    
