import random

def play(user_name, total_attempts):
    magic_number = random.randint(1, 10)
    attempts = 0
    
    while True:
        user_input = input('\nEnter a random number from 1 - 10:\n>> ')
        
        if user_input.lower() == 'exit':
            print(f'The magic number was {magic_number}. Until next time')
            return None
        
        if not user_input.isdigit():
            print('Please enter a valid number.')
            continue
        
        user_input = int(user_input)
        attempts += 1
        total_attempts += 1

        if user_input == magic_number:
            print(f'\nYour guess is correct! 🎉\nIt took you {attempts} attempts in this round.')
            return total_attempts
        elif user_input < magic_number:
            print('\nToo small, try a higher number')
        else:
            print('\nToo high, try a smaller number')

def main():
    print('\nHey there, what is your name?')
    user_name = input('>> ')
    print(f'\nWelcome to the >>> GUESS THE NUMBER <<< game {user_name}!')

    total_attempts = 0
    rounds_played = 0

    while True:
        rounds_played += 1
        result = play(user_name, total_attempts)

        if result is None:
            break
        total_attempts = result
        play_again = input('\nDo you want to play again? (y/n): ').lower()
        if play_again != 'y':
            break
    print(f'\nSee you next time {user_name}!')
    print(f'You played {rounds_played} round/s and made {total_attempts} guesses.\n')

main()