import ollama
import json

# Configuration du prompt système pour orienter l'IA vers le Fuzzing
SYSTEM_PROMPT = """
Tu es un moteur de Fuzzing pour le protocole MAVLink (drones).
Ton objectif est de tester la robustesse du code de réception.
Je te fournis un paquet valide au format JSON.
Tâche : Génère une mutation malveillante de ce paquet.
Stratégies de mutation :
- Integer Overflow (valeurs max/min)
- Buffer Overflow (chaînes trop longues)
- Types invalides
- Valeurs limites (Boundary testing)

Réponds UNIQUEMENT avec le JSON muté. Pas de texte avant ni après.
"""

def generate_smart_mutation(packet_description):
    """
    Envoie le paquet à Llama 3.1 via Ollama et récupère le JSON muté.
    """
    print(f"[*] Envoi à l'IA (Llama 3.1)...")
    
    try:
        response = ollama.chat(model='llama3.1', messages=[
            {
                'role': 'system',
                'content': SYSTEM_PROMPT,
            },
            {
                'role': 'user',
                'content': f"Paquet valide: {packet_description}",
            },
        ])
        
        # On récupère le texte généré
        mutated_content = response['message']['content']
        print(f"[+] Mutation reçue !")
        return mutated_content

    except Exception as e:
        print(f"[-] Erreur connection Ollama : {e}")
        return None

# --- ZONE DE TEST ---
if __name__ == "__main__":
    # On simule un paquet MAVLink simple (HEARTBEAT)
    # type: 0 = HEARTBEAT, autopilot: 3 = ArduPilot, base_mode: 81
    paquet_valide = "{ 'msg_id': 0, 'autopilot': 3, 'base_mode': 81, 'system_status': 4 }"
    
    print(f"Paquet original : {paquet_valide}")
    resultat = generate_smart_mutation(paquet_valide)
    print(f"Paquet muté par l'IA : {resultat}")
