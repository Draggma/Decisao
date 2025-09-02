#Basicamente vai ajudar a decidir qual filme assistir, supondo que esteja em dúvida entre quatro opções, ele irá escolher uma delas.

import random

a = 1
b = 2
c = 3
d = 4

random_film = random.randint(a, d)
tentativas = 1



print("Irei lhe ajudar a escolher um filme! cite de um á quatros filmes! ")
a = str(input("Primeiro filme: "))
b = str(input("Segundo filme: "))
c = str(input("Terceiro filme: "))
d = str(input("Quarto filme: "))


while True:
 if random_film == 1:
    print("Seu resultado: ", a)
 elif random_film == 2:
        print("Seu resultado: ", b)
        continue
 elif random_film == 3:
        print("Seu resultado: ", c)
 else:
        print("Seu resultado: ", d)
 break



