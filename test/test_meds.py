from src.core import MedicationManager
import os

def test_add_medication():
    path = "test_data.json"
    manager = MedicationManager(storage_path=path)
    manager.add_medication("Dipirona", "500mg", "6", "10:00")
    assert len(manager.meds) == 1
    if os.path.exists(path):
        os.remove(path)