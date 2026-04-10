import sys
import os

# Isso garante que o Python encontre a pasta src no GitHub
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from core import MedicationManager

def test_add_medication():
    path = "test_data.json"
    manager = MedicationManager(storage_path=path)
    manager.add_medication("Dipirona", "500mg", "6", "10:00")
    assert len(manager.meds) == 1
    if os.path.exists(path):
        os.remove(path)