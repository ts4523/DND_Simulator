# This code can roll multiple dice and sum the total or roll for advantage and
# disadvantage. It first asks how you are rolling: to sum the dice, with advantage,
# or with disadvantage.

# If you are rolling for advantage or disadvantage, it will ask what kind of dice you
# are rolling. It will then roll the dice twice by picking a random number between 1
# and the kind of dice. If you told it to roll with advantage, it will return the
# higher roll. If you told it to roll with disadvantage, it will return the lower roll.

# If you told it to sum multiple dice it first asks how many dice you want to roll
# and what kind of dice they are. Then it asks if there are any modifiers you want
# to apply (+-*/). If yes, it will let you set the modifiers, else it will use preset
# 'zero' modifiers. The code then picks a random number between 1 and the type of dice for
# how many dice you specified. It then adds all the rolls together and returns the subtotal.
# If you told it to apply any modifiers, it will apply the modifiers and return the grand
# total, otherwise it will apply the "zero" modifiers and return the same value.

# Written by Timothy Serrano

import random


def get_mod_add():
    while True:
        # set how much to add
        mod_add = input('How much is added? (0 = no addition): ')
        if mod_add.isdigit():
            mod_add = int(mod_add)
            break
        # repeat question loop if not a number
        print('I need you to enter a number.')

    return mod_add


def get_mod_sub():
    while True:
        # set how much to add
        mod_sub = input('How much is subtracted? (0 = no subtraction): ')
        if mod_sub.isdigit():
            mod_sub = int(mod_sub)
            break
        # repeat question loop if not a number
        print('I need you to enter a number.')

    return mod_sub


def get_mod_mul():
    while True:
        # set how much to add
        mod_mul = input('How much is it multiplied? (1 = no multiplication): ')
        if mod_mul.isdigit():
            mod_mul = int(mod_mul)
            break
        # repeat question loop if not a number
        print('I need you to enter a number.')

    return mod_mul


def get_mod_div():
    while True:
        # set how much to add
        mod_div = input('How much is it divided? (1 = no division): ')
        if mod_div.isdigit():
            mod_div = int(mod_div)
            break
        # repeat question loop if not a number
        print('I need you to enter a number.')

    return mod_div


def ask_modifier():
    while True:
        # ask for modifiers.
        mod = input("Are there any modifiers? (y/n): ")
        print()
        if mod == 'y':
            break
        elif mod == 'n':
            break
        # repeat question loop if input is not y/n.
        print("I need you to enter y/n.")

    return mod


def get_amount():
    while True:
        count = input("How many dice are you rolling?: ")
        if count.isdigit():
            count = int(count)
            break
        print("I need you to enter a number.")

    return count


def get_kind():
    while True:
        kind = input("What kind of dice are you rolling?: ")
        if kind.isdigit():
            kind = int(kind)
            break
        print("I need you to enter a number.")

    return kind


def roll_dice_sum(count, kind, mod_add, mod_sub, mod_mul, mod_div):  # call preexisting vars to use
    # instructions
    total = 0
    print()
    print(f"Rolling dice. Rolls to make: {count}  Total: {total}")
    print(f'Modifiers: {mod_add} added, {mod_sub} subtracted, {mod_mul} multiplied, {mod_div} divided')
    print()

    # while count > 0, there are still dice to roll so loop the
    # roll code. Once count == 0, it will break out of the loop.
    while count > 0:
        # if the count value is above 0, keep rolling
        print(f'Roll {count}:')  # how many rolls are left
        guess = random.randint(1, kind)
        count = count - 1
        total = total + guess
        print(f'This D{kind} rolled a {guess}.  Rolls left: {count}  Subtotal: {total}')

    # summarize the subtotal rolled
    print()
    print(f'All dice rolled. Count: {count}  Subtotal: {total}')

    return total


def ask_operation():
    while True:
        # ask what operation to use.
        operate = input("What kind of dice roll is this? (s/a/d): ")
        if operate == 's':
            print('Operation to make: Summation')
            break
        elif operate == 'a':
            print('Operation to make: Advantage')
            break
        elif operate == 'd':
            print('Operation to make: Disadvantage')
            break
        # repeat question loop if input is not s/a/d.
        print("I need you to enter s/a/d.")

    return operate


def roll_sum(count, kind, mod_add, mod_sub, mod_mul, mod_div):
    print()
    print(f'You are rolling {count} D{kind}. Mods: add {mod_add}, sub {mod_sub}, mul {mod_mul}, div {mod_div}.')
    answer = input('Ready to roll? ')

    if answer == 'y':
        # roll dice
        total = roll_dice_sum(count, kind, mod_add, mod_sub, mod_mul, mod_div)

        # apply modifiers
        total = ((total + mod_add - mod_sub) * mod_mul) / mod_div
        print(f'Total: {total}')

    else:
        # don't roll
        print('No roll made.')


def roll_advantage(kind):
    answer = input(f'You are rolling 2 D{kind} with advantage. Ready to roll? ')
    if answer == 'y':
        # roll dice twice
        roll1 = random.randint(1, kind)
        roll2 = random.randint(1, kind)
        print()
        print(f'Roll 1: {roll1}  Roll 2: {roll2}')

        # if roll1 is greater than or the same as roll2 return roll1
        if roll1 >= roll2:
            print(f'You rolled a {roll1}')

        # if roll2 is greater than roll1 return roll2
        else:
            print(f'You rolled a {roll2}')

    else:
        # don't roll
        print('No roll made.')


def roll_disadvantage(kind):
    answer = input(f'You are rolling 2 D{kind} with disadvantage. Ready to roll? ')

    if answer == 'y':
        # roll dice twice
        roll1 = random.randint(1, kind)
        roll2 = random.randint(1, kind)
        print()
        print(f'Roll 1: {roll1}  Roll 2: {roll2}')

        # if roll1 is greater than or the same as roll2 return roll2
        if roll1 >= roll2:
            print(f'You rolled a {roll2}')

        # if roll2 is greater than roll1 return roll1
        else:
            print(f'You rolled a {roll1}')

    else:
        # don't roll
        print('No roll made.')


def roll():
    # ask what operation to use
    operate = ask_operation()
    print()

    # set modifier "zero" values
    mod_add, mod_sub, mod_mul, mod_div = 0, 0, 1, 1

    # if the player wants to sum the dice, roll the dice and sum the subtotal
    if operate == 's':
        # get dice amount
        count = get_amount()

        # get kind of dice
        kind = get_kind()

        # ask for any modifiers
        mod = ask_modifier()

        if mod == 'y':
            # get modifier types (addition, subtraction, multiplication, division)
            mod_add = get_mod_add()
            mod_sub = get_mod_sub()
            mod_mul = get_mod_mul()
            mod_div = get_mod_div()
            print(f'Modifiers: {mod_add} added, {mod_sub} subtracted, {mod_mul} multiplied, {mod_div} divided')

        elif mod == 'n':
            print('No modifiers. Using preset modifier zero values')
            print(f'Modifiers: {mod_add} added, {mod_sub} subtracted, {mod_mul} multiplied, {mod_div} divided')

        # ask if ready to roll and then roll with summing
        roll_sum(count, kind, mod_add, mod_sub, mod_mul, mod_div)

    # if the player wants to roll with advantage, roll with advantage
    elif operate == 'a':
        # get kind of dice
        kind = get_kind()

        # ask if ready to roll and then roll with advantage
        roll_advantage(kind)

    # if the player wants to roll with disadvantage, roll with disadvantage
    elif operate == 'd':
        # get kind of dice
        kind = get_kind()

        # ask if ready to roll and then roll with disadvantage
        roll_disadvantage(kind)


if __name__ == '__main__':
    roll()
