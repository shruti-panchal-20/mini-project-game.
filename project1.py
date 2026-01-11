import random
choices = ['snake', 'water', 'gun']
user_choice = input("Enter your choice : snake, water, or gun:").lower()
computer_choice = random.choice(choices)
print(f"Computer chose: {computer_choice}")
print(f"You chose: {user_choice}")

if user_choice == computer_choice:
    print("It's a tie!")

elif (user_choice =='snake' and computer_choice == 'water') or \
(user_choice == 'water' and computer_choice == 'gun')or \
(user_choice == 'gun' and computer_choice == 'snake'):
    print("You win!")

elif (computer_choice =='snake' and user_choice == 'water') or \
(computer_choice == 'water' and user_choice == 'gun')or \
(computer_choice == 'gun' and user_choice == 'snake'):
    print("Computer wins!")

else:
    print("Invalid input! Please choose snake, water, or gun.")