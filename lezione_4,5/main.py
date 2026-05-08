print("ciao")

nome = input("Inserisci il tuo nome: ")
print("Il tuo nome è " + nome)

nome = input("Inserisci il tuo nome: ")
eta = int(input("Inserisci la tua età: "))
print("Il tuo nome è " + nome)
print("La tua età è " + str(eta))

if eta >= 18:
    print("Sei maggiorenne")
else:
    print("Sei minorenne")

ripetizioni = int(input("Quante volte vuoi stampare il nome?"))
contatore = 0
while contatore < ripetizioni:
    print(nome)
    contatore += 1

hobbies = ["Programmare", "Leggere", "Dormire"]
print("Ecco i tuoi hobby di default:")
for hobby in hobbies:
    print("- " + hobby)

print("Grazie " + nome + ". Arrivederci!")