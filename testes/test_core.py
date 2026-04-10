from src.core import MedicationManager
import os

def test_add_medication():
    # Setup: usa um arquivo temporário para não sujar seus dados reais
    path = "test_data.json"
    manager = MedicationManager(storage_path=path)
    
    manager.add_medication("Paracetamol", "500mg", "8", "08:00")
    
    assert len(manager.meds) == 1
    assert manager.meds[0]["name"] == "Paracetamol"
    
    # Cleanup
    if os.path.exists(path):
        os.remove(path)