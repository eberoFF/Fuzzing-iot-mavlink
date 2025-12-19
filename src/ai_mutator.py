import ollama
import json

# Prompt optimisé pour le modèle léger (1B)
SYSTEM_PROMPT = """
Tu es un Fuzzer MAVLink.
Reçois un JSON, renvoie UNIQUEMENT une version mutée (valeurs extrêmes, buffer overflow).
Règle stricte : Réponds SEULEMENT avec le JSON. Pas de texte.
"""

def generate_smart_mutation(packet_description):
    """
    Appelle le modèle Llama 3.2 (1B) pour générer l'attaque.
    """
    # print(f"[*] [IA] Génération en cours...") # Debug
    
    try:
        # Appel à l'IA (Modèle léger)
        response = ollama.chat(model='llama3.2:1b', messages=[
            {
                'role': 'system',
                'content': SYSTEM_PROMPT,
            },
            {
                'role': 'user',
                'content': packet_description,
            },
        ])
        
        # On récupère le résultat
        return response['message']['content']

    except Exception as e:
        print(f"[-] Erreur IA : {e}")
        return None
