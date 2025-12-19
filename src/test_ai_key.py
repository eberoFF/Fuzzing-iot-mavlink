import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. Charge les variables du fichier .env
load_dotenv()

# 2. Récupère la clé
api_key = os.getenv("OPENAI_API_KEY")

print("Vérification de la configuration...")

if not api_key:
    print("ERREUR : Aucune clé trouvée. Vérifie ton fichier .env !")
    exit(1)

print(f"Clé trouvée : {api_key[:5]}...*******")

# 3. Test réel d'appel (Optionnel, consomme quelques centimes)
try:
    client = OpenAI(api_key=api_key)
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": "Dis juste 'Connexion réussie' en français."}]
    )
    print("Réponse de l'IA : {response.choices[0].message.content}")
    print("Tout fonctionne ! Tu es prêt pour l'extraction.")
except Exception as e:
    print(f"Erreur de connexion OpenAI : {e}")
