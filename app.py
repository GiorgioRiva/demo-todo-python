import json
import os

FILE_DATI = "attivita.json"

def carica_attivita():
    if os.path.exists(FILE_DATI):
        with open(FILE_DATI, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def salva_attivita(lista):
    with open(FILE_DATI, "w", encoding="utf-8") as f:
        json.dump(lista, f, indent=4)

def main():
    attivita = carica_attivita()
    print(f"Totale attività: {len(attivita)}")
    while True:
        print("\n--- GESTORE ATTIVITÀ ---")
        for i, item in enumerate(attivita, 1):
            print(f"{i}. {item}")
        
        scelta = input("\n[A]ggiungi | [R]imuovi | [E]sci: ").strip().upper()
        if scelta == "A":
            nuova = input("Nuova attività: ")
            attivita.append(nuova)
            salva_attivita(attivita)
        elif scelta == "R":
            num = int(input("Numero da rimuovere: ")) - 1
            if 0 <= num < len(attivita):
                attivita.pop(num)
                salva_attivita(attivita)
        elif scelta == "E":
            break

if __name__ == "__main__":
    main()
