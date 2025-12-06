import os
import json
from openai import OpenAI
from dotenv import load_dotenv

class AIManager:
    def __init__(self):
        load_dotenv()
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise ValueError("Clé API manquante dans .env")
        self.client = OpenAI(api_key=api_key)

    def analyze_query(self, user_query: str, data_summary: str) -> dict:
        """
        Analyse la demande de l'utilisateur et décide s'il faut répondre 
        ou tracer un graphique. Retourne un dictionnaire (JSON).
        """
        
        system_prompt = """
        Tu es un assistant Data Scientist expert connecté à un Dashboard.
        
        Ton objectif est d'analyser la demande de l'utilisateur et les métadonnées du fichier CSV fournies.
        
        Tu dois répondre UNIQUEMENT au format JSON strict avec cette structure :
        {
            "action": "chat" ou "plot",
            "chart_type": "bar", "line", "scatter" (seulement si action=plot, sinon null),
            "x_col": "nom_colonne_exacte" (seulement si action=plot, sinon null),
            "y_col": "nom_colonne_exacte" (seulement si action=plot, sinon null),
            "reponse_textuelle": "Ta réponse ou commentaire ici."
        }
        
        Règles :
        1. Si l'utilisateur demande une visualisation, une courbe, un comparatif visuel -> action = "plot".
        2. Choisis les colonnes X et Y les plus pertinentes d'après le résumé des données.
        3. Si l'utilisateur pose une question simple -> action = "chat".
        """

        user_content = f"""
        CONTEXTE DES DONNÉES (Résumé) :
        {data_summary}

        DEMANDE UTILISATEUR :
        "{user_query}"
        """

        try:
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_content}
                ],
                temperature=0, # On veut de la rigueur, pas de poésie
                response_format={"type": "json_object"} # Force le JSON
            )
            
            content = response.choices[0].message.content
            return json.loads(content)
            
        except Exception as e:
            # En cas d'erreur, on renvoie une structure de secours pour ne pas faire planter l'app
            print(f"Erreur IA : {e}")
            return {"action": "chat", "reponse_textuelle": "Désolé, je n'ai pas compris."}

# --- TEST UNITAIRE ---
if __name__ == "__main__":
    # Simulation d'un résumé de données (normalement fourni par DataManager)
    fake_summary = "Colonnes : produit (str), quantite (int), prix (float), date (date)."
    
    ai = AIManager()
    
    print("--- Test 1 : Question simple ---")
    print(ai.analyze_query("Quel est le sens de la vie ?", fake_summary))
    
    print("\n--- Test 2 : Demande de graphique ---")
    # L'IA devrait détecter "plot", x="produit", y="quantite"
    print(ai.analyze_query("Fais-moi un graphique des quantités par produit", fake_summary))