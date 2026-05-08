numero_tentativi = 3
numero_emergenza = 3 

for i in range(numero_tentativi)  or (numero_emergenza):
    
    try:
        scelta = int(input("Scegli 1 (Pass/Età) o 2 (Emergenza): "))
    except ValueError:
        print("Errore! Devi inserire un numero, non una lettera o un numero diverso.")
        continue
    
    if scelta == 1:
        password = input("dammi la password: ")
        eta = int(input("dimmi la tua eta: "))
        if password == "python123" and eta >= 14:
            print("accesso confermato")
            break
        else:
            if i < numero_tentativi - 1:
                print(f"Dati errati! Hai ancora dei tentativi.")
            else:
                print("hai finiti i tentativi")
    elif scelta == 2:
        codice_demergenza = input("dammi il codice: ")
        if codice_demergenza == "bob":
            print("accesso confermato")
            break
        else:
            if i < numero_emergenza - 1:
                print(f"Dati errati! Hai ancora dei tentativi.")
            else:
                print("hai finiti i tentativi")
    else:
        print("Scelta non valida! Riprova.")
        continue
