import sys
import time
# On essaie d'importer, sinon on gérera l'erreur
try:
    from pymavlink import mavutil
except ImportError:
    print("Installation de pymavlink nécessaire...")
    sys.exit(1)

# À L'INTÉRIEUR DU CONTENEUR, le drone est en local
# Port 14550 est celui où le GCS écoute
TARGET_URL = "udpout:127.0.0.1:14550"

print(f"--- TEST INTERNE ---")
print(f"Connexion locale vers {TARGET_URL}")

try:
    # Source system 240 pour être un "attaquant"
    master = mavutil.mavlink_connection(TARGET_URL, source_system=240)
    
    print("Envoi de Heartbeats...")
    for i in range(5):
        master.mav.heartbeat_send(mavutil.mavlink.MAV_TYPE_GCS, mavutil.mavlink.MAV_AUTOPILOT_INVALID, 0, 0, 0)
    
    print("Ecoute...")
    while True:
        msg = master.recv_match(blocking=True, timeout=5)
        if not msg:
            print("Silence...")
            # On relance un ping
            master.mav.heartbeat_send(mavutil.mavlink.MAV_TYPE_GCS, mavutil.mavlink.MAV_AUTOPILOT_INVALID, 0, 0, 0)
            continue
            
        if msg.get_type() == 'SYS_STATUS':
            print(f"VICTOIRE ! Batterie reçue : {msg.battery_remaining}%")
            print("Le script fonctionne DANS le conteneur !")
            break
            
except Exception as e:
    print(f"Erreur : {e}")
