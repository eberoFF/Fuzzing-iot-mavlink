from pymavlink import mavutil
import time

# --- CONFIGURATION ---
# Si tu utilises le simulateur SITL sur la même machine :
connection_string = 'udpin:127.0.0.1:14550'

print(f"Tentative de connexion sur {connection_string}...")

# 1. Création de la connexion
try:
    master = mavutil.mavlink_connection(connection_string)
except Exception as e:
    print(f"Erreur de création de socket: {e}")
    exit(1)

# 2. Attendre le premier Heartbeat (Preuve de vie du drone)
print("En attente du Heartbeat du drone (lance le SITL maintenant !)...")
master.wait_heartbeat()

print(f"Succès ! Heartbeat reçu.")
print(f"Système ID: {master.target_system}, Composant ID: {master.target_component}")

# 3. Envoi d'un message de test (Ping)
print("Envoi d'une demande de capacités...")
master.mav.command_long_send(
    master.target_system,
    master.target_component,
    mavutil.mavlink.MAV_CMD_REQUEST_AUTOPILOT_CAPABILITIES,
    0, 1, 0, 0, 0, 0, 0, 0
)
print("Message envoyé. Fin du test.")
