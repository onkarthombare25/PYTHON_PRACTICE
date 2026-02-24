import random

while True:
    print("rolling dice ")

    print(f"the value is ", random.randint(1,6))

    repeat = input("roll dice again? 'y' for yes and 'n' for no ")

    if repeat=='no':
        break

