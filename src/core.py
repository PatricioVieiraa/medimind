import json

class MedicationManager:
    def __init__(self, storage_path="data.json"):
        self.storage_path = storage_path
        self.meds = self._load()

    def _load(self):
        try:
            with open(self.storage_path, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def add_medication(self, name, dosage, interval_hours, start_time):
        med = {
            "name": name,
            "dosage": dosage,
            "interval": interval_hours,
            "start_time": start_time
        }
        self.meds.append(med)
        self._save()

    def _save(self):
        with open(self.storage_path, "w") as f:
            json.dump(self.meds, f, indent=4)
            import json

class MedicationManager:
    def __init__(self, storage_path="data.json"):
        self.storage_path = storage_path
        self.meds = self._load()

    def _load(self):
        try:
            with open(self.storage_path, "r") as f:
                return json.load(f)
        except FileNotFoundError:
            return []

    def add_medication(self, name, dosage, interval_hours, start_time):
        med = {
            "name": name,
            "dosage": dosage,
            "interval": interval_hours,
            "start_time": start_time
        }
        self.meds.append(med)
        self._save()

    def _save(self):
        with open(self.storage_path, "w") as f:
            json.dump(self.meds, f, indent=4)

    # --- AQUI ENTRA O PASSO 2 ---
    def list_medications(self):
        return self.meds