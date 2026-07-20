import json

# Charger le fichier JSON
with open("sauv_atext.json", "r", encoding="utf-8") as f:
    data = json.load(f)

# Ajouter "to_del": false par défaut
for item in data:
    item.setdefault("to_del", False)

# Sauvegarder le fichier
with open("out.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)