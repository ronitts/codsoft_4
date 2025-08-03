import random

# ASCII Art for choices
rock = '''
    _______
---'   ____)
      (_)
      (_)
      ()
---.(_)
'''

paper = '''
    _______
---'   ___)___
          ______)
          _______)
         _______)
---.)
'''

scissors = '''
    _______
---'   ___)___
          ______)
       __________)
      ()
---.(_)
'''

# List of choices for computer
ascii_choices = [rock, paper, scissors]
name_choices = ["rock", "paper", "scissors"]

# Get user input
user_input = input("Choose rock, paper, or scissors: ").lower()

# Validate input
if user_input not in name_choices:
    print("Invalid choice.")
else:
    # Convert user input to index
    user_index = name_choices.index(user_input)
    user_choice = ascii_choices[user_index]

    # Computer move
    comp_index = random.randint(0, 2)
    comp_choice = ascii_choices[comp_index]
    comp_name = name_choices[comp_index]

    # Show choices
    print(f"\nYou chose:\n{user_choice}")
    print(f"Computer chose:\n{comp_choice}")

    # Determine winner
    if user_index == comp_index:
        print("It's a tie!")
    elif (
        (user_index == 0 and comp_index == 2) or  # Rock beats scissors
        (user_index == 1 and comp_index == 0) or  # Paper beats rock
        (user_index == 2 and comp_index == 1)     # Scissors beats paper
    ):
        print("You win!")
    else:
        print("Computer wins!")