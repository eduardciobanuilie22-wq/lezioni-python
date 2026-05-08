eta = int(input("dammi la tua eta: "))

if eta >= 18:
    print("Maggiorene")
else:
    print("minorenne")



num1 = int(input("dammi un numero: "))
num2 = int(input("dammi un numero: "))


if num1 > num2:
    print("il numero maggiore e: ")
    print(num1)
elif num2 > num1:
    print("il numero maggiore e: ")
    print(num2)
elif num1 == num2:
    print("sono uguali")
else:
    print("non funziona")