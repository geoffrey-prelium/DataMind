# 🤖 DataMind : Assistant d'Analyse de Données par IA

Une application Dashboard interactive capable d'analyser des fichiers CSV et de générer des graphiques via des commandes en langage naturel.

## 🚀 Fonctionnalités
- **Chat en langage naturel** avec vos données (via GPT-4).
- **Génération automatique de graphiques** (Bar charts, Scatter plots, etc.).
- **Upload de fichiers CSV** personnalisé.
- **Architecture modulaire** (DataManager / AIManager).

## 🛠️ Stack Technique
- **Langage :** Python 3.10+
- **Interface :** Streamlit
- **IA :** OpenAI API (Function Calling & JSON Mode)
- **Data :** Pandas, Matplotlib, Seaborn

## 📦 Installation

1. Clonez le repo :
git clone https://github.com/geoffrey-prelium/DataMind.git

2. Installez les dépendances :
pip install -r requirements.txt

3. Configurez la clé API :
Renommez `.env.example` en `.env` et ajoutez votre clé OpenAI.

4. Lancez l'application :
streamlit run app.py