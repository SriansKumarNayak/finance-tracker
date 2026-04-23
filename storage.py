import json

def load_data():
    try:
        with open("data.json", "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []
    
def save_data(transactions):
    with open("data.json", "w") as f:
        json.dump(transactions, f, indent=4)
