# SecureCloud

## 1. Présentation du projet

SecureCloud est une application web déployée sur Amazon Web Services (AWS), dans le cadre d'un mini-projet académique consacré au déploiement et à la sécurisation d'une application dans le cloud.

Le projet repose sur une architecture conteneurisée avec Docker. Il comprend une interface web (Frontend), une API Backend et une base de données MySQL.

L'objectif est de mettre en place une application accessible à distance tout en appliquant plusieurs mécanismes de sécurité au niveau de l'application, des conteneurs et de l'infrastructure cloud.

## 2. Objectifs du projet

Les principaux objectifs sont :

- Déployer une application web sur une instance Amazon EC2.
- Configurer un accès sécurisé via HTTPS.
- Mettre en place une authentification basée sur JWT.
- Protéger les mots de passe grâce au hachage.
- Gérer les rôles utilisateur et administrateur.
- Isoler les services avec un réseau Docker privé.
- Protéger la base de données contre les accès directs depuis Internet.
- Contrôler les accès réseau avec les AWS Security Groups.
- Faciliter le déploiement et la gestion des services avec Docker Compose.

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| Amazon Web Services (AWS) | Infrastructure cloud |
| Amazon EC2 | Hébergement de l'application |
| Ubuntu Server 24.04 | Système d'exploitation |
| Docker | Conteneurisation des services |
| Docker Compose | Orchestration des conteneurs |
| Python | Langage du backend |
| Flask | Développement de l'API REST |
| Gunicorn | Serveur WSGI |
| MySQL 8 | Gestion de la base de données |
| Nginx | Serveur web et reverse proxy |
| Let's Encrypt | Certificat SSL/TLS |
| JWT | Authentification et gestion des sessions |
| Werkzeug | Hachage des mots de passe |
| Git / GitHub | Gestion du code source |

## 4. Architecture du projet

SecureCloud repose sur trois services principaux :

### 4.1 Frontend

Le frontend est une interface web statique développée en HTML et servie par Nginx.

Il permet à l'utilisateur d'interagir avec l'application et d'envoyer des requêtes à l'API Backend.

### 4.2 Backend

Le backend est développé avec Python et Flask.

Il expose une API REST permettant notamment :
- L'inscription des utilisateurs.
- L'authentification.
- La consultation du profil.
- La gestion des accès administrateur.

Gunicorn est utilisé pour exécuter l'application Flask.

### 4.3 Base de données

La base de données MySQL 8 assure le stockage des informations des utilisateurs.

Elle est accessible uniquement depuis le réseau interne Docker et n'est pas directement exposée sur Internet.

### 4.4 Communication entre les services

Nginx joue le rôle de reverse proxy :
- Il reçoit les requêtes HTTP et HTTPS.
- Il redirige les requêtes HTTP vers HTTPS.
- Il transmet les requêtes `/api/` au backend Flask.
- Il sert les fichiers statiques du frontend.

Les trois services communiquent à travers un réseau Docker privé.

## 5. Fonctionnalités de l'application

L'API propose les endpoints suivants :

| Méthode | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Vérifier l'état de l'API |
| GET | `/api` | Point d'accueil de l'API |
| POST | `/api/register` | Créer un compte utilisateur |
| POST | `/api/login` | Authentifier un utilisateur |
| GET | `/api/profile` | Consulter le profil avec un JWT valide |
| GET | `/api/admin` | Accéder à une ressource réservée à l'administrateur |

### Gestion des utilisateurs

- Inscription avec un mot de passe respectant une longueur minimale.
- Hachage des mots de passe avant leur stockage.
- Authentification avec génération d'un token JWT.
- Protection des routes nécessitant une authentification.
- Vérification du rôle pour les accès administrateur.

## 6. Structure du projet

```text
SecureCloud/
│
├── api/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/
│   └── index.html
│
├── mysql/
│   └── init.sql
│
├── nginx/
│   └── default.conf
│
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
```

## 7. Installation et configuration

### 7.1 Prérequis

Avant de lancer le projet, il faut disposer de :

- Git
- Docker
- Docker Compose
- Un environnement Linux ou une instance AWS EC2 sous Ubuntu Server
- Un nom de domaine pour la configuration HTTPS

### 7.2 Récupération du projet

Cloner le dépôt GitHub :

```bash
git clone https://github.com/Meryem2005/SecureCloud.git
```

Accéder au répertoire :

```bash
cd SecureCloud
```

### 7.3 Configuration des variables d'environnement

Créer le fichier `.env` à partir du modèle fourni :

```bash
cp .env.example .env
```

Modifier les valeurs dans `.env` avec des secrets personnels et sécurisés.

Les variables concernent notamment :
- Le mot de passe administrateur MySQL.
- Le nom de la base de données.
- Le compte applicatif MySQL.
- Le mot de passe du compte applicatif.
- Le secret utilisé pour signer les tokens JWT.

**Important :** le fichier `.env` contient des informations sensibles. Il ne doit jamais être publié sur GitHub.

### 7.4 Configuration HTTPS

Le projet utilise un certificat SSL/TLS délivré par Let's Encrypt.

Le certificat doit être configuré dans le répertoire :

```text
/etc/letsencrypt/live/securecloud-meryaicha.duckdns.org/
```

Les fichiers utilisés par Nginx sont :
- `fullchain.pem`
- `privkey.pem`

Le nom de domaine doit pointer vers l'adresse publique de l'instance EC2.

### 7.5 Lancement de l'application

Construire les images et démarrer les services :

```bash
sudo docker compose up -d --build
```

Vérifier l'état des conteneurs :

```bash
sudo docker compose ps
```

Consulter les journaux :

```bash
sudo docker compose logs
```

## 8. Mesures de sécurité mises en place

### 8.1 Sécurité des communications

- Utilisation du protocole HTTPS.
- Certificat SSL/TLS Let's Encrypt.
- Redirection des requêtes HTTP vers HTTPS.

### 8.2 Sécurité de l'authentification

- Authentification basée sur JWT.
- Expiration des tokens après une durée définie.
- Hachage des mots de passe avec Werkzeug.
- Protection des routes nécessitant une authentification.

### 8.3 Gestion des autorisations

- Distinction entre utilisateur standard et administrateur.
- Vérification du rôle avant l'accès aux ressources administrateur.

### 8.4 Sécurité de la base de données

- MySQL n'est pas directement exposé sur Internet.
- Communication avec la base de données via le réseau Docker privé.
- Utilisation de variables d'environnement pour les identifiants.

### 8.5 Sécurité de l'infrastructure AWS

Les AWS Security Groups permettent de filtrer les connexions entrantes :

| Port | Protocole | Utilisation |
|---|---|---|
| 22 | TCP | Accès SSH restreint |
| 80 | TCP | Accès HTTP et redirection HTTPS |
| 443 | TCP | Accès HTTPS |

Le port MySQL 3306 n'est pas ouvert publiquement.

## 9. Tests et vérifications réalisés

Plusieurs tests ont été effectués pour vérifier le fonctionnement de l'application et ses mécanismes de sécurité.

| Test | Résultat attendu |
|---|---|
| Vérification de l'API | Réponse HTTP 200 |
| Accès au site web | Page accessible en HTTPS |
| Inscription d'un utilisateur | Compte créé |
| Connexion | Token JWT généré |
| Accès au profil sans token | Accès refusé (401) |
| Accès avec un token invalide | Accès refusé (401) |
| Accès administrateur avec un compte standard | Accès refusé (403) |
| Accès administrateur avec le rôle approprié | Accès autorisé (200) |
| Redirection HTTP vers HTTPS | Redirection vérifiée |
| Connexion entre API et MySQL | Connexion réussie |
| État des conteneurs | Services opérationnels |

## 10. Déploiement sur AWS

L'application SecureCloud est hébergée sur une instance Amazon EC2 fonctionnant sous Ubuntu Server 24.04.

Le déploiement utilise Docker Compose pour gérer les différents services.

**Adresse de l'application :**

https://securecloud-meryaicha.duckdns.org

**Dépôt GitHub :**

https://github.com/Meryem2005/SecureCloud

## 11. Conclusion

Ce projet a permis de mettre en pratique les principales étapes du déploiement d'une application web dans un environnement cloud.

La solution SecureCloud combine la conteneurisation avec Docker, l'hébergement sur AWS EC2, la gestion des utilisateurs avec JWT, la protection des mots de passe, l'isolation des services et la sécurisation des communications avec HTTPS.

Ce mini-projet constitue une mise en pratique des concepts de déploiement, d'administration et de sécurité des applications dans le cloud.

---

**Projet académique : SecureCloud**
