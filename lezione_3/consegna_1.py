# --------------------------------
# Chiedi all'utente il suo nome e salvalo in una variabile.
# Stampa in console "Il tuo nome è " e il nome inserito.
nome = str(input("dammi il tuo nome"))
print("Il tuo nome è:", nome)
# --------------------------------
# Chiedi all'utente due numeri e salvali in due variabili.
# Stampa la somma dei due.
num1 = int(input("dammi un numero: "))
num2 = int(input("dammi un numero: "))
somma = num1 + num2
print(somma)
# --------------------------------
# Data questa variabile stringa
numero = "10.7"
# Trasformala in int e stampa in console valore e tipo:
numero_int = int(float(numero))
print(numero_int)
print(type(numero_int))
# Trasformala in float e stampa in console valore e tipo:
numero_float = float(numero)
print(numero_float)
print(type(numero_float))
