print("="*40)
print("password genarator")
print("="*40)

import random
import string

length = int(input("how many character should the password have?"))
Pool  = string.ascii_lowercase + string.ascii_uppercase + string.digits + string.punctuation
password ="" 
for number in range( length):
    computer = random.choice(Pool)
    password += computer
print(password)

