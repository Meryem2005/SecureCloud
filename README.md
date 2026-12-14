# SecureCloud

## 1. Présentation du projet

SecureCloud est une application web déployée sur Amazon Web Services (AWS), dans le cadre d'un mini-projet consacré au déploiement et à la sécurisation d'une application dans le cloud.

Le projet repose sur une architecture Docker composée d'un frontend, d'une API backend et d'une base de données.

## 2. Objectifs

- Déployer une application web sur une instance AWS EC2.
- Mettre en place une communication HTTPS.
- Sécuriser l'accès à l'application avec JWT.
- Protéger les mots de passe par hachage.
- Gérer les rôles utilisateur et administrateur.
- Isoler les services avec un réseau Docker privé.
- Contrôler les accès réseau avec AWS Security Groups.

## 3. Technologies utilisées

| Technologie | Utilisation |
|---|---|
| AWS EC2 | Hébergement |
| Ubuntu Server | Système d'exploitation |
| Docker | Conteneurisation |
| Docker Compose | Orchestration |
| Python / Flask | API backend |
| Gunicorn | Serveur WSGI |
| MySQL 8 | Base de données |
| Nginx | Serveur web et reverse proxy |
| Let's Encrypt | Certificat HTTPS |
| JWT | Authentification |
| Werkzeug | Hachage des mots de passe |

## 4. Architecture

L'application comprend trois services :

- **Frontend :** page web statique servie par Nginx.
- **API Backend :** application Flask exécutée avec Gunicorn.
- **Base de données :** MySQL 8 pour stocker les utilisateurs.

Les services communiquent à travers un réseau Docker privé.

Nginx reçoit les requêtes HTTP et HTTPS. Les requêtes HTTP sont redirigées vers HTTPS. Les requêtes destinées à `/api/` sont transmises à l'API Flask.

La base de données MySQL n'est pas directement exposée sur Internet.

## 5. Fonctionnalités

| Méthode | Endpoint | Description |
|---|---|---|
| GET | `/api/health` | Vérifier l'état de l'API |
| GET | `/api` | Point d'accueil de l'API |
| POST | `/api/register` | Créer un compte utilisateur |
| POST | `/api/login` | Authentifier un utilisateur |
| GET | `/api/profile` | Consulter son profil avec un JWT valide |
| GET | `/api/admin` | Accéder à une ressource réservée à l'administrateur |

Les mots de passe sont stockés sous forme hachée. Les routes protégées nécessitent un token JWT valide. La route administrateur vérifie également le rôle associé au token.

## 6. Structure du projet

```text
securecloud/
├── api/
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
├── frontend/
│   └── index.html
├── mysql/
│   └── init.sql
├── nginx/
│   └── default.conf
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md

## 7. Installation et configuration

### Prérequis

- Docker
- Docker Compose
- Git
- Un environnement Linux ou une instance AWS EC2 Ubuntu

### Récupération du projet

Exécuter : `git clone URL_DU_DEPOT`

Puis : `cd securecloud`

### Configuration

Créer le fichier `.env` à partir du modèle avec : `cp .env.example .env`

Remplacer les valeurs fictives par des valeurs secrètes personnelles. Ne jamais publier `.env` sur GitHub.

### Certificat HTTPS

Le déploiement HTTPS nécessite un nom de domaine et un certificat Let's Encrypt configuré dans `/etc/letsencrypt`.

### Lancement

Exécuter : `sudo docker compose up -d --build`

Vérifier les conteneurs avec : `sudo docker compose ps`

## 8. Mesures de sécurité

- HTTPS avec certificat Let's Encrypt.
- Redirection HTTP vers HTTPS.
- Authentification JWT.
- Hachage des mots de passe.
- Contrôle des rôles utilisateur et administrateur.
- Réseau Docker privé.
- Port MySQL non exposé sur Internet.
- Filtrage réseau avec AWS Security Groups.
- Variables sensibles conservées dans `.env`.

## 9. Tests réalisés

- Vérification de la disponibilité de l'API.
- Inscription et connexion d'un utilisateur.
- Accès au profil avec un token valide.
- Refus d'accès sans token ou avec un token invalide.
- Refus d'accès administrateur pour un utilisateur standard.
- Autorisation d'accès administrateur avec le rôle approprié.
- Vérification de la redirection HTTP vers HTTPS.
- Vérification de l'état des conteneurs Docker.

## 10. Déploiement

L'application est hébergée sur une instance Amazon EC2 sous Ubuntu Server.

Adresse du projet : https://securecloud-meryaicha.duckdns.org

---

Projet académique : SecureCloud
