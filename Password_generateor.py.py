import random
import string

how_many= int(input("How many password do you want:--"))
long = int (input("how long do you want:--"))
times = 0
password = string.ascii_letters + string.digits + string.punctuation 

for i in range (how_many):
    generated_password = ""

    for j in range(long):
        generated_password += random.choice(password)

    print("Password", i + 1, "=", generated_password)




