import random 
import string
lettres=string.ascii_letters
l=""
counter=0
while l !="w":
    l=random.choice(lettres)
    print(f"la lettres choisie est{l}")
    counter+=1

    print(f"le nombre de tirage effectue est {counter}")