import time
import json
import socket
import sys
from pymavlink import mavutil
from ai_mutator import generate_smart_mutation

# CONFIGURATION CIBLE
# Dans DVD Lite, le port 14550 est exposé sur localhost pour le GCS
TARGET_IP = "127.0.0.1"
TARGET_PORT = 14550 

def send_raw_payload(ip, port, payload_str):
    """ Envoie le paquet muté en UDP """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.sendto(bytes(payload_str, 'utf-8'), (ip, port))
        sock.close()
    except Exception as e:
        print(f"[-] Erreur envoi : {e}")

def main():
    print(f"=== Smart Fuzzer MAVLink (Llama 3.1) ===")
    
    # 1. Connexion de contrôle
    try:
        # source_system=245 pour ne pas conflire avec le GCS interne
        print(f"[*] Tentative de connexion sur {TARGET_IP}:{TARGET_PORT}...")
        master = mavutil.mavlink_connection(f'udpin:{TARGET_IP}:{TARGET_PORT}', source_system=245)
        
        print("[*] En attente de Heartbeat du drone (Assurez-vous que le simu est prêt)...")
        master.wait_heartbeat()
        print("[+] Heartbeat reçu ! Le drone est connecté.")
    except Exception as e:
        print(f"[-] Erreur : {e}")
        sys.exit(1)

    # 2. Seed (Modèle de paquet valide à casser)
    base_seed = json.dumps({
        "msg_id": 11, # SET_MODE
        "target_system": 1,
        "base_mode": 81,
        "custom_mode": 0
    })

    counter = 1
    
    # 3. Boucle d'attaque
    while True:
        try:
            print(f"\n--- Attaque #{counter} ---")
            
            # A. L'IA génère une horreur
            mutation = generate_smart_mutation(base_seed)
            
            if mutation:
                # On nettoie un peu la réponse de l'IA pour garder que le JSON
                if "{" in mutation and "}" in mutation:
                    clean = mutation[mutation.find("{"):mutation.rfind("}")+1]
                    print(f"[>] Injection : {clean}")
                    send_raw_payload(TARGET_IP, TARGET_PORT, clean)
            
            # B. On écoute si le drone est toujours vivant
            msg = master.recv_match(blocking=False)
            if msg:
                print(f"[+] Le drone répond (Type: {msg.get_type()})")
            else:
                print("[!] Silence radio... (Crash ?)")

            counter += 1
            time.sleep(2) # Pause

        except KeyboardInterrupt:
            print("Arrêt.")
            break

if __name__ == "__main__":
    main()
