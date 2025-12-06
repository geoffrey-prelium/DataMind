from src.data_manager import DataManager
from src.ai_manager import AIManager

def main():
    print("🚀 Initialisation du système...")
    
    # 1. Chargement des données
    # Assure-toi que le chemin est bon depuis la racine
    data_mgr = DataManager("data/ventes.csv") 
    if not data_mgr.load_data():
        return

    # 2. Initialisation de l'IA
    ai_mgr = AIManager()
    
    # 3. Récupération du résumé pour l'IA
    summary = data_mgr.get_summary()
    
    # 4. Boucle d'interaction
    while True:
        question = input("\n👤 Posez votre question (ou 'q' pour quitter) : ")
        if question.lower() == 'q': break
        
        print("🤖 L'IA réfléchit...")
        decision = ai_mgr.analyze_query(question, summary)
        
        print(f"DEBUG (Décision IA) : {decision}")
        
        # Exécution de la décision
        if decision.get("action") == "plot":
            print(f"🎨 Génération du graphique : {decision['chart_type']} ({decision['x_col']} vs {decision['y_col']})")
            
            image_path = data_mgr.create_chart(
                decision["x_col"], 
                decision["y_col"], 
                decision["chart_type"]
            )
            print(f"✅ Image sauvegardée ici : {image_path}")
            print(f"💬 Commentaire IA : {decision['reponse_textuelle']}")
            
        else:
            print(f"💬 Réponse IA : {decision['reponse_textuelle']}")

if __name__ == "__main__":
    main()