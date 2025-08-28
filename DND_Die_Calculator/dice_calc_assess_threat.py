# This code is for my DND campaign. It asks how you are rolling (regularly, with
# advantage, with disadvantage) and then compares your roll with a set of outcomes
# to determine what monster you encounter.

# Written by Timothy Serrano

import random


def ask_operation():
    while True:
        # ask what operation to use.
        operate = input("What kind of dice roll is this? (reg/adv/dadv): ")
        if operate == 'reg':
            print('\n Operation to make: Regular Roll\n')
            break
        elif operate == 'adv':
            print('\n Operation to make: Roll Advantage\n')
            break
        elif operate == 'dadv':
            print('\n Operation to make: Roll Disadvantage\n')
            break
        # repeat question loop if input is not r/a/d.
        print("I need you to enter reg/adv/dadv.\n")

    return operate


def roll_regular():
    answer = input(f'You are rolling a regular D20. Ready to roll? ')

    if answer == 'yes':
        # roll dice
        roll = random.randint(1, 20)
        print(f'\n You rolled a {roll}')
        return roll

    else:
        # don't roll
        print(' No roll made.')
        return 0


def roll_advantage():
    answer = input(f'You are rolling with advantage. Ready to roll? ')

    if answer == 'yes':
        # roll dice twice
        roll1 = random.randint(1, 20)
        roll2 = random.randint(1, 20)
        print(f'\n Roll 1: {roll1}  Roll 2: {roll2}\n')

        # if roll1 is greater than or the same as roll2 return roll1
        if roll1 >= roll2:
            print(f' You rolled a {roll1}')
            return roll1

        # if roll2 is greater than roll1 return roll2
        else:
            print(f' You rolled a {roll2}')
            return roll2
    else:
        # don't roll
        print(' No roll made.')
        return 0


def roll_disadvantage():
    answer = input(f'You are rolling with disadvantage. Ready to roll? ')

    if answer == 'yes':
        # roll dice twice
        roll1 = random.randint(1, 20)
        roll2 = random.randint(1, 20)
        print(f'\n Roll 1: {roll1}  Roll 2: {roll2}\n')

        # if roll1 is greater than or the same as roll2 return roll2
        if roll1 >= roll2:
            print(f' You rolled a {roll2}')
            return roll2

        # if roll2 is greater than roll1 return roll1
        else:
            print(f' You rolled a {roll1}')
            return roll1

    else:
        # don't roll
        print(' No roll made.')
        return 0


def assess_threat(convoy):
    # ask what operation to use
    operate = ask_operation()
    roll = 0

    # if the player wants to roll regularly, roll regularly
    if operate == 'reg':
        # ask if ready to roll and then roll regularly
        roll = roll_regular()

    # if the player wants to roll with advantage, roll with advantage
    elif operate == 'adv':
        # ask if ready to roll and then roll with advantage
        roll = roll_advantage()

    # if the player wants to roll with disadvantage, roll with disadvantage
    elif operate == 'dadv':
        # ask if ready to roll and then roll with disadvantage
        roll = roll_disadvantage()

    # after rolling, compare the roll value to a table to determine what threat you encounter
    if roll == 0:
        print(f'No roll was made.')
    elif roll == 1:
        print('You encountered a Crowned Sedigan!')
        print("Your convoy took 14 damage!")
    elif roll == 2:
        print('You encountered a Greatwyrm!')
        print("Your convoy took 13 damage!")
    elif roll == 3:
        print('You encountered a Stone Talus!')
        print("Your convoy took 12 damage!")
    elif 4 <= roll <= 5:
        print('You encountered a Titan Scorpion!')
        print("Your convoy took 8 damage!")
    elif 6 <= roll <= 8:
        print('You encountered a Sedigan!')
        print("Your convoy took 7 damage!")
    elif 9 <= roll <= 11:
        print('You encountered Raiders!')
        print("Your convoy took 5 damage!")
    elif 12 <= roll <= 15:
        print('You encountered a Sandstorm!')
        print("Your convoy took 2 damage!")
    # elif 15 <= roll <= 17:
    #     print('You encountered a Desert Snipe Pack!')
    #     print("Your convoy took 2 damage!")
    elif 16 <= roll <= 20:
        print('Nothing happened. You move on safely.')


if __name__ == '__main__':
    assess_threat(convoy=6)
