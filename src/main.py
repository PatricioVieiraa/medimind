from core import MedicationManager

def main():
    manager = MedicationManager()
    print("--- MediMind: Gestão de Medicamentos ---")
    
    while True:
        print("\n1. Adicionar Medicamento")
        print("2. Listar Meus Remédios")
        print("3. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == "1":
            nome = input("Nome do remédio: ")
            dose = input("Dosagem (ex: 500mg): ")
            intervalo = input("Intervalo (em horas): ")
            inicio = input("Hora da primeira dose (ex: 08:00): ")
            
            manager.add_medication(nome, dose, intervalo, inicio)
            print(f"✅ {nome} adicionado com sucesso!")
            
        elif opcao == "2":
            meds = manager.list_medications()
            if not meds:
                print("Nenhum medicamento cadastrado.")
            for m in meds:
                print(f"💊 {m['name']} - {m['dosage']} | A cada {m['interval']}h | Início: {m['start_time']}")
                
        elif opcao == "3":
            break

if __name__ == "__main__":
    main()