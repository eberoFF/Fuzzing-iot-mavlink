import time
import json
import socket
import sys
import random
import os
from datetime import datetime
from pymavlink import mavutil
from ai_mutator import generate_smart_mutation

# --- CONFIGURATION ---
TARGET_IP = "127.0.0.1"
TARGET_PORT = 14550 
SPECS_FILE = "../data/mavlink_specs.json"
LOG_DIR = "../logs"

TARGET_MESSAGES = [
    "COMMAND_LONG", "PARAM_SET", "MISSION_ITEM", 
    "RC_CHANNELS_OVERRIDE", "SET_MODE", "MANUAL_CONTROL"
]

def load_specs():
    current_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(current_dir, SPECS_FILE)
    try:
        with open(path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"[-] Erreur : {path} introuvable.")
        sys.exit(1)

def generate_seed_from_spec(msg_name, spec):
    seed = {"type": msg_name}
    if 'fields' in spec:
        for field in spec['fields']:
            fname = field['name']
            ftype = field['type']
            if any(t in ftype for t in ['uint', 'int', 'short', 'long', 'byte']):
                seed[fname] = 0
            elif ftype in ['float', 'double']:
                seed[fname] = 0.0
            elif 'char' in ftype:
                seed[fname] = "A"
    seed['target_system'] = 1
    seed['target_component'] = 1
    return json.dumps(seed)

def send_raw_payload(sock, ip, port, payload_str):
    try:
        sock.sendto(bytes(payload_str, 'utf-8'), (ip, port))
    except Exception as e:
        print(f"[-] Erreur envoi : {e}")

def main():
    print(f"=== PRO2102J : Advanced Smart Fuzzer (Llama 3.1) ===")
    
    # 1. Chargement des specs
    print("[*] Chargement des spécifications MAVLink...")
    specs = load_specs()
    print(f"[+] {len(specs)} définitions chargées.")

    # 2. Connexion (Mode Client UDP avec Réveil)
    try:
        print(f"[*] Connexion vers {TARGET_IP}:{TARGET_PORT}...")
        master = mavutil.mavlink_connection(f'udp:{TARGET_IP}:{TARGET_PORT}', source_system=245)
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        
        # Envoi du Heartbeat de réveil (Le secret pour débloquer Docker)
        print("[*] Envoi du Heartbeat de réveil...")
        master.mav.heartbeat_send(mavutil.mavlink.MAV_TYPE_GCS, mavutil.mavlink.MAV_AUTOPILOT_INVALID, 0, 0, 0)
        
        print("[*] En attente de réponse (Max 10s)...")
        master.wait_heartbeat(timeout=10)
        print("[+] Heartbeat reçu ! Cible verrouillée.")
        
    except Exception as e:
        print(f"[-] Erreur connexion : {e}")
        sys.exit(1)

    # --- INITIALISATION DU COMPTEUR (C'était l'erreur précédente) ---
    counter = 1
    
    # 3. Boucle principale
    while True:
        try:
            print(f"\n--- Attaque #{counter} ---")
            
            # A. Choix cible
            target_msg_name = random.choice(TARGET_MESSAGES)
            if target_msg_name not in specs: continue 
                
            print(f"[*] Cible : {target_msg_name}")
            
            # B. Seed
            base_seed = generate_seed_from_spec(target_msg_name, specs[target_msg_name])
            
            # C. Mutation IA
            print(f"[AI] Mutation en cours...")
            mutation = generate_smart_mutation(base_seed)
            
            if mutation and "{" in mutation:
                clean_mutation = mutation[mutation.find("{"):mutation.rfind("}")+1]
                print(f"[>] Injection : {clean_mutation[:80]}...") 
                send_raw_payload(sock, TARGET_IP, TARGET_PORT, clean_mutation)
            else:
                print("[-] Pas de mutation valide.")
            
            # D. Monitoring
            msg = master.recv_match(blocking=False)
            if msg:
                print(f"[+] Drone vivant (Reçu: {msg.get_type()})")
            else:
                print("[!] Pas de réponse immédiate.")

            counter += 1
            time.sleep(2) 

        except KeyboardInterrupt:
            print("\nArrêt du Fuzzer.")
            break

if __name__ == "__main__":
    main()
