# IP Address Application

## 1. Présentation du projet

**IP Address Application** est une application développée en Python qui permet de récupérer et d'afficher les informations relatives à l'adresse IP publique de l'utilisateur.

L'application permet notamment de :

- Récupérer l'adresse IPv4 publique.
- Récupérer l'adresse IPv6 publique lorsque celle-ci est disponible.
- Obtenir des informations géographiques associées à une adresse IP.
- Afficher le pays, la ville et le fournisseur d'accès Internet (ISP).
- Valider une adresse IP à l'aide du module Python `ipaddress`.

Le projet propose deux modes d'utilisation :

- Une interface en ligne de commande (CLI) lancée avec `main.py`.
- Une interface Web développée avec Flask, HTML et CSS, lancée avec `app.py`.

## 2. Objectifs du projet

Les principaux objectifs sont :

- Comprendre le fonctionnement des adresses IPv4 et IPv6.
- Utiliser des API REST pour récupérer des données à distance.
- Manipuler les requêtes HTTP avec la bibliothèque `requests`.
- Valider les adresses IP.
- Organiser une application Python en plusieurs modules.
- Utiliser Git et GitHub pour le travail collaboratif.
- Développer une interface Web simple pour présenter les résultats.

## 3. Technologies utilisées

| Technologie   | Utilisation                           |
| ------------- | ------------------------------------- |
| Python        | Langage principal                     |
| Flask         | Développement de l'interface Web      |
| HTML          | Structure de la page Web              |
| CSS           | Mise en forme de l'interface          |
| Requests      | Envoi des requêtes HTTP               |
| ipaddress     | Validation des adresses IP            |
| Pytest        | Exécution des tests                   |
| Git et GitHub | Gestion des versions et collaboration |

## 4. API utilisées

Le projet utilise les services suivants :

### Récupération de l'adresse IPv4

`https://api.ipify.org?format=json`

Cette API permet de récupérer l'adresse IPv4 publique de l'utilisateur.

### Récupération de l'adresse IPv6

`https://api6.ipify.org?format=json`

Cette API permet de récupérer l'adresse IPv6 publique lorsque la connexion Internet prend en charge IPv6.

### Géolocalisation IP

`http://ip-api.com/json/{ip}`

Cette API permet d'obtenir des informations associées à une adresse IP, notamment :

- Country : pays.
- City : ville.
- ISP : fournisseur d'accès Internet.

La géolocalisation IP reste approximative et ne représente pas nécessairement l'adresse physique exacte de l'utilisateur.

## 5. Structure du projet

```text
IP-Address-Application/
│
├── models/
│   ├── __init__.py
│   └── ip_address.py
│
├── services/
│   ├── __init__.py
│   └── api_client.py
│
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
├── application/
│   ├── __init__.py
│   └── ip_application.py
│
├── utils/
│   └── ip_validator.py
│
├── tests/
│   ├── test_api_client.py
│   ├── test_ip_address.py
│   └── test_ip_validator.py
│
├── .gitignore
├── app.py
├── main.py
├── README.md
└── requirements.txt
```

### Description des principaux fichiers

- `models/` : contient les classes utilisées pour représenter les adresses IP.
- `services/` : contient la communication avec les API externes.
- `application/` : contient la logique principale de l'application.
- `utils/` : contient les fonctions utilitaires, notamment la validation IP.
- `tests/` : contient les tests automatisés du projet.
- `templates/` : contient les pages HTML de l'interface Web.
- `static/` : contient les fichiers CSS.
- `main.py` : point d'entrée de la version en ligne de commande.
- `app.py` : point d'entrée de l'interface Web avec Flask.
- `requirements.txt` : liste les bibliothèques nécessaires.

## 6. Installation

### Prérequis

- Python 3 installé.
- Git installé.
- Une connexion Internet.

### Étape 1 : Cloner le projet

```bash
git clone URL_DU_DEPOT_GITHUB
```

Remplacer `URL_DU_DEPOT_GITHUB` par l'adresse réelle du dépôt GitHub.

### Étape 2 : Accéder au dossier

```bash
cd IP-Address-Application
```

### Étape 3 : Installer les dépendances

```bash
python -m pip install -r requirements.txt
```

## 7. Exécution de l'application

### Version en ligne de commande

```bash
python main.py
```

Cette commande permet de lancer l'application dans le terminal.

### Version Web

```bash
python app.py
```

Après le démarrage du serveur Flask, ouvrir le navigateur à l'adresse suivante :

`http://127.0.0.1:5000`

L'interface Web affiche :

- L'adresse IPv4 publique.
- L'adresse IPv6 publique si disponible.
- Le pays.
- La ville.
- Le fournisseur d'accès Internet (ISP).

Un bouton permet de rafraîchir les informations affichées.

## 8. Exécution des tests

Pour lancer les tests automatisés :

```bash
python -m pytest -v
```

Cette commande exécute les tests présents dans le dossier `tests/` et affiche le résultat détaillé de chaque test.

## 9. Travail collaboratif

Le projet a été réalisé en équipe à l'aide de Git et GitHub.

La répartition des tâches est la suivante :

- **Membre 1 :** développement des classes liées aux adresses IP et validation.
- **Membre 2 :** développement du client API et récupération des informations IP.
- **Membre 3 :** organisation du projet, suivi du travail collaboratif, documentation, intégration et tests de l'application.

GitHub a été utilisé pour partager le code, suivre les modifications et intégrer le travail des différents membres à travers les commits et les Pull Requests.

## 10. Remarques

- Une connexion Internet est nécessaire pour communiquer avec les API.
- L'adresse IPv6 peut ne pas être disponible selon la connexion de l'utilisateur.
- Les informations de géolocalisation sont approximatives.
- L'interface Flask est lancée localement et n'est pas automatiquement publiée sur Internet.

## 11. Conclusion

Ce projet nous a permis de mettre en pratique plusieurs notions étudiées en programmation et en réseaux informatiques. Il nous a également permis de découvrir l'utilisation des API REST, la validation des adresses IP, le développement d'une interface Web avec Flask et le travail collaboratif avec Git et GitHub.
