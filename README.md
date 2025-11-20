📊 Dashboard Augmenté par IA



Une application Streamlit offrant un dashboard interactif (KPIs, graphiques, filtres) augmenté par une IA capable d’expliquer les chiffres, détecter des tendances et répondre à vos questions métier.



🚀 Fonctionnalités



Dashboard interactif

* Visualisation des ventes
* KPIs (CA total, quantités, moyenne…)
* Filtres par produit / région



Assistant IA intégré

* Compréhension du contexte du dashboard
* Analyse des chiffres
* Explication des tendances
* Aide à la prise de décision



Données facilement remplaçables

* Fichier CSV simple (data/ventes.csv)



Déploiement facile sur Streamlit Cloud



🛠️ Installation locale

1\. Cloner le dépôt

git clone https://github.com/TON-PSEUDO/dashboard-augmentee.git

cd dashboard-augmentee



2\. (Optionnel) Créer un environnement virtuel

python -m venv .venv

\# Windows

.venv\\Scripts\\activate

\# macOS / Linux

source .venv/bin/activate



3\. Installer les dépendances

pip install -r requirements.txt



4\. Ajouter votre clé OpenAI

Créer un fichier .env à la racine :

OPENAI\_API\_KEY=VotreCléIci



▶️ Lancement de l’application

Depuis la racine du projet :

streamlit run app.py

L’application sera accessible à l’adresse :

👉 http://localhost:8501



🔧 Structure du projet

dashboard-augmentee/

├─ app.py                 # Interface Streamlit (frontend)

├─ backend/

│  ├─ ai\_client.py        # "API interne" pour l'IA

│  └─ \_\_init\_\_.py

├─ data/

│  └─ ventes.csv          # Données d'exemple

├─ .env                   # (non versionné) variables secrètes

├─ requirements.txt       # Dépendances Python

└─ README.md





📦 Personnalisation



Vous pouvez :

* Remplacer data/ventes.csv par vos propres données
* Modifier le prompt IA dans backend/ai\_client.py
* Ajouter de nouveaux graphiques
* Étendre le backend vers une vraie API (FastAPI)



🤝 Contributions

Les contributions, issues, suggestions et PR sont les bienvenues !



📄 Licence

Ce projet est distribué sous licence MIT (modifiable selon ton choix).



