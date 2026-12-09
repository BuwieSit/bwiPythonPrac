# Roulette program
# Input up to 10

import random


def spin_roulette(options): # Loop around a certain list accepting a string paramenter

    random_spins = random.randint(2, 10) 
    total_spins = random_spins # used for saving the total spins before exhausting it
    roulette_list = options.split() 
    pointer = ""
    looping = True
    
    while looping:
        for i, opt in enumerate(roulette_list):
            pointer = roulette_list[i].capitalize()
            print(f'=========== Spinning --> {pointer}')
            
        if random_spins == 0:
            print(f'\n===========> The chosen one is {pointer} <===========')
            print(f'\n Spun for {total_spins * len(roulette_list)} times')
            looping = False
            
        random_spins -= 1
          


print("\nRoulette Instructions: Enter list of things you want to have roulette (Max. of 10) - otherwise, enter \"exit\" to quit the application.")

while True:
    user_input = input("List down inputs separated by spaces (e.g. Keyboard Mouse Laptop): ")
    option_list = user_input.split()
    
    if user_input == "" or user_input == " ":
        print("No input detected. Enter a list of items separated by spaces or \"exit\" to quit application.")
        continue
    elif len(option_list) > 10 or len(option_list) < 3:
        print("Minimum input is atleast 3, and Max input is 10 only.")
        continue 
    elif user_input.lower() == "exit":
        print("Closing application...")
        break
    else:
        spin_roulette(user_input)
        continue
    

    
    