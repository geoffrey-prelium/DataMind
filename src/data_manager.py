import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns

class DataManager:
    """
    Classe responsable du chargement, du traitement et de la visualisation.
    """
    
    def __init__(self, file_path: str):
        self.file_path = file_path
        self.df = None 

    def load_data(self) -> bool:
        """Charge le CSV en mémoire."""
        if not os.path.exists(self.file_path):
            print(f"❌ Erreur : Fichier introuvable à {self.file_path}")
            return False
        
        try:
            self.df = pd.read_csv(self.file_path)
            print(f"✅ Données chargées : {len(self.df)} lignes.")
            return True
        except Exception as e:
            print(f"❌ Erreur de lecture : {e}")
            return False

    def get_summary(self) -> str:
        """Résumé statistique textuel pour l'IA."""
        if self.df is None: return "Aucune donnée."
        
        colonnes = ", ".join(self.df.columns)
        # On évite d'envoyer trop de décimales à l'IA
        stats = self.df.describe().round(2).to_string()
        
        return (
            f"Jeu de données ({len(self.df)} lignes).\n"
            f"Colonnes : {colonnes}\n\n"
            f"Stats :\n{stats}"
        )

    def create_chart(self, x_col: str, y_col: str, chart_type: str = "bar") -> str:
        """
        Génère un graphique et le sauvegarde en image.
        Retourne le chemin du fichier image généré.
        """
        if self.df is None: return ""

        plt.figure(figsize=(10, 6)) # Taille de l'image
        
        try:
            # Création du graphique selon le type demandé
            if chart_type == "bar":
                sns.barplot(data=self.df, x=x_col, y=y_col)
            elif chart_type == "scatter":
                sns.scatterplot(data=self.df, x=x_col, y=y_col)
            elif chart_type == "line":
                sns.lineplot(data=self.df, x=x_col, y=y_col)
            
            plt.title(f"Graphique : {y_col} par {x_col}")
            plt.tight_layout()
            
            # Sauvegarde dans un dossier 'static' (nécessaire pour le web plus tard)
            os.makedirs("static", exist_ok=True)
            filename = f"static/chart_{x_col}_{y_col}.png"
            plt.savefig(filename)
            plt.close() # Important : ferme la figure pour libérer la mémoire
            
            print(f"📊 Graphique généré : {filename}")
            return filename

        except Exception as e:
            print(f"❌ Erreur graphique : {e}")
            return ""

# --- TEST UNITAIRE ---
if __name__ == "__main__":
    # Assurez-vous d'avoir créé le dossier 'data' et le fichier 'ventes.csv' (voir message précédent)
    manager = DataManager("./data/ventes.csv")
    
    if manager.load_data():
        print("\n--- RÉSUMÉ ---")
        print(manager.get_summary())
        
        print("\n--- TEST GRAPHIQUE ---")
        # On teste la création d'un bar chart : Quantité par Produit
        path = manager.create_chart("produit", "quantite", "bar")