import sys
import time
from pymavlink import mavutil

# Cible : Le Companion Computer (le voisin sur le réseau Docker)
TARGET_URL = "udpout:10.13.0.3:14540"

print(f"--- TEST INTERNE ---")
print(f"Connexion vers {TARGET_URL}...")

try:
    # 1. Connexion
    master = mavutil.mavlink_connection(TARGET_URL, source_system=245)
    
    # 2. DEMANDE EXPLICITE DE DONNÉES (C'est la clé !)
    # On demande toutes les données (MAV_DATA_STREAM_ALL) à 4 Hz
    print("Envoi de la commande REQUEST_DATA_STREAM...")
    master.mav.request_data_stream_send(
        master.target_system,
        master.target_component,
        mavutil.mavlink.MAV_DATA_STREAM_ALL,
        4, # Fréquence (Hz)
        1  # Start (1 = on)
    )

    print("Ecoute de la télémétrie...")
    
    # 3. Boucle d'écoute
    while True:
        msg = master.recv_match(blocking=True, timeout=2)
        
        if not msg:
            # On relance la demande si ça s'endort
            master.mav.heartbeat_send(mavutil.mavlink.MAV_TYPE_GCS, mavutil.mavlink.MAV_AUTOPILOT_INVALID, 0, 0, 0)
            sys.stdout.write(".")
            sys.stdout.flush()
            continue
            
        # Si on voit la batterie
        if msg.get_type() == 'SYS_STATUS':
            print(f"\n🔋 VICTOIRE ! Batterie : {msg.battery_remaining}%")
            print(f"   Voltage : {msg.voltage_battery} mV")
            print(">>> PREUVE VALIDÉE : Flux de données intercepté <<<")
            sys.exit(0)

        # Si on voit l'altitude (VFR_HUD)
        elif msg.get_type() == 'VFR_HUD':
             print(f"\n✈️  VICTOIRE ! Altitude : {msg.alt} m")
             print(">>> PREUVE VALIDÉE : Flux de données intercepté <<<")
             sys.exit(0)

except Exception as e:
    print(f"\nErreur : {e}")
