import random
import string

k = int(input("\nEnter the length of the password : "))
random_word = ''.join(random.choices(string.ascii_letters + string.digits + string.punctuation,k=k))
print(random_word)


print("\n")