# =========== Game works ==================
# You choose | Computer choose | Result
#    Sanke   |      Water      | Snake(You) wins
#    Water   |      Gun        | Water(You) wins
#    Gun     |      Snake      | Gun(You) wins

#    Water   |      Sanke      | Snake(Computer) wins
#    Gun     |      Water      | Water(Computer) wins
#    Snake   |      Gun        | Gun(Computer) wins
# =========================================

# 1 for snake
# -1 for water
# 0 for gun

import random

game_dict = {"Snake":1,"Water":-1,"Gun":0}

computer_choice = random.choice([1,-1,0])

def play_game():
    play_again = True
    while play_again:
        user_choice = input("Enter Your Input(Sanke,Water,Gun): ").capitalize()

        # Check user choice in dictionary 
        if user_choice in game_dict:
            for key, value in game_dict.items():
                if value == computer_choice:
                    print(f"Computer Choose: {key}")

            print(f"You Choose: {user_choice}")
            
            # Get value from dictionary
            get_value_from_dict = game_dict[user_choice]

            # Checking game conditions
            if(computer_choice == get_value_from_dict):
                print("Game is draw.")
            else:
                if get_value_from_dict == 1 and computer_choice == -1:
                    print("You Win..!")
                elif get_value_from_dict == -1 and computer_choice == 1:
                    print("You Lose!")
                elif get_value_from_dict == -1 and computer_choice == 0:
                    print("You Win..!")
                elif get_value_from_dict == 0 and computer_choice == -1:
                    print("You Lose!")
                elif get_value_from_dict == 0 and computer_choice == 1:
                    print("You Win..!")
                elif get_value_from_dict == 1 and computer_choice == 0:
                    print("You Lose!")
        else:
            print("Entered value is not valid. Please enter proper input.")
        
        user_input = input("Do you want to play again? (yes/no): ").lower()
        
        # Check if the user wants to continue
        if user_input != 'yes':
            play_again = False
            print("Thanks for playing! Goodbye!")

play_game()


    
