import xml.etree.ElementTree as ET
import json
import os

# --- Configuration des chemins ---
# On récupère le dossier où se trouve ce script (src/)
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
# On remonte d'un cran (..) pour aller dans data/
XML_FILE = os.path.join(CURRENT_DIR, '../data/common.xml')
JSON_OUTPUT = os.path.join(CURRENT_DIR, '../data/mavlink_specs.json')

def parse_mavlink_xml(xml_file):
    print(f"Lecture du fichier : {xml_file}")
    try:
        tree = ET.parse(xml_file)
    except FileNotFoundError:
        print("ERREUR : Fichier common.xml introuvable dans data/ !")
        return {}
    except Exception as e:
        print(f"ERREUR lors du parsing XML : {e}")
        return {}
        
    root = tree.getroot()
    messages_spec = {}

    # Extraction des messages
    for message in root.findall(".//message"):
        msg_id = message.get('id')
        msg_name = message.get('name')
        
        # Récupération propre de la description
        desc_node = message.find('description')
        description = desc_node.text.strip() if desc_node is not None and desc_node.text else "Pas de description"
        
        fields = []
        for field in message.findall('field'):
            field_data = {
                'name': field.get('name'),
                'type': field.get('type'),
                'description': field.text.strip() if field.text else ""
            }
            if field.get('enum'):
                field_data['enum'] = field.get('enum')
            
            fields.append(field_data)

        messages_spec[msg_name] = {
            'id': msg_id,
            'description': description,
            'fields': fields
        }
    
    return messages_spec

if __name__ == "__main__":
    print("--- Démarrage de l'extraction ---")
    specs = parse_mavlink_xml(XML_FILE)
    
    if specs:
        with open(JSON_OUTPUT, 'w') as f:
            json.dump(specs, f, indent=4)
        print(f"SUCCÈS ! {len(specs)} messages extraits.")
        print(f"Fichier généré : {JSON_OUTPUT}")
    else:
        print("ÉCHEC : Aucune spécification extraite.")
