# Roulette program
# Input up to 10

import random


def spin_roulette(options):
    print(options.split())
    random_spins = random.randint(5, 10)
    total_spins = random_spins
    roulette_list = options.capitalize().split()
    pointer = ""
    looping = True
    
    while looping:
        for i, opt in enumerate(roulette_list):
            pointer = roulette_list[i]
            print(f'=========== Spinning --> {pointer}')
            
        if random_spins == 0:
            print(f'\n===========> The chosen one is {pointer} <===========')
            print(f'\n Spun for {total_spins * len(roulette_list)} times')
            looping = False
            
        random_spins -= 1
          


print("\nRoulette Instructions: Enter list of things you want to have roulette (Max. of 10) - otherwise, enter \"exit\" to quit the application.\n")

while True:
    user_input = input("List down inputs separated by spaces (e.g. Keyboard Mouse Laptop): ")
    
    if user_input == " ":
        print("No input detected. Enter a list of items separated by spaces or \"exit\" to quit application.")
        continue
    elif user_input.lower() == "exit":
        print("Closing application...")
        break
    else:
        spin_roulette(user_input)
        break
    

    
    