# 📊 DataViz Dashboard

Une application web interactive développée avec **Streamlit** pour l'analyse et la visualisation rapide de données CSV.

## 🚀 Fonctionnalités

- **Upload CSV** : Importation facile de vos propres données.
- **Exploration** : Visualisation du tableau complet avec dimensions et colonnes.
- **Statistiques Automatiques** : Calcul de la moyenne, médiane, écart-type, valeurs uniques, détection des valeurs manquantes et matrice de corrélation.
- **Visualisations Interactives** : Création dynamique de graphiques (Lignes, Histogrammes, Barres, Scatter plots) via Plotly.

## 🏢 Architecture Web du Projet

Le projet repose sur une architecture client-serveur simplifiée par Streamlit :
1.  **Frontend (Navigateur)** : Streamlit génère dynamiquement une application React sous le capot. L'interface affiche les composants (boutons, graphiques Plotly, tableaux) et renvoie les interactions au serveur.
2.  **Serveur (Python Runtime)** : 
    - **Logic Controller** : Le script `app.py` s'exécute de haut en bas à chaque interaction.
    - **Data Processing** : **Pandas** traite le fichier CSV uploadé en mémoire. **NumPy** effectue les calculs statistiques.
    - **Visualisation** : **Plotly** crée des graphiques au format JSON, qui sont rendus de manière interactive par le frontend via la bibliothèque Plotly.js.

## 🛠️ Installation et Lancement Local

1. **Prérequis** : Installez Python 3.9+.
2. **Dépendances** :
   ```bash
   pip install -r requirements.txt
   ```
3. **Exécution** :
   ```bash
   python3 -m streamlit run app.py
   ```

## 🌐 Déploiement (Mise en ligne)

Une fois votre code prêt sur GitHub, voici les options pour le rendre accessible partout :

### 1. Hugging Face Spaces (Recommandé - Gratuit & Facile)
- Créez un nouveau "Space".
- Choisissez le SDK "Streamlit".
- Connectez votre dépôt GitHub ou uploadez `app.py` et `requirements.txt`.
- C'est tout ! L'application est déployée automatiquement.

### 2. Streamlit Community Cloud (Le plus simple)
- Allez sur [share.streamlit.io](https://share.streamlit.io).
- Connectez votre GitHub et sélectionnez votre dépôt.
- Cliquez sur "Deploy".

### 3. Render
- Créez un nouveau "Web Service".
- Commande de runtime : `Python`.
- Build Command : `pip install -r requirements.txt`.
- Start Command : `streamlit run app.py --server.port $PORT`.

### 4. PythonAnywhere
- Nécessite de configurer un serveur Web WSGI ou d'utiliser une tâche en arrière-plan (plus complexe pour Streamlit car il utilise WebSockets). Préférer Dash si PythonAnywhere est obligatoire.

### 5. Render / Vercel (via Docker)
- Pour Vercel, il est préférable d'utiliser Docker ou de configurer des fonctions Serverless, bien que Streamlit ne soit pas nativement optimisé pour Vercel (qui préfère Next.js/Dash).

---
*Développé avec ❤️ pour l'analyse de données.*
