# This code asks how many dice you want to roll and what kind of dice they are.
# Then it asks if there are any modifiers (+-*/). The code then picks a random
# number between 1 and the type of dice for how many dice you specified. It then
# adds all the rolls together and applies any modifiers you gave it and returns
# the grand total.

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


def roll_dice(count, kind):  # call preexisting count and kind vars to use
    # instructions
    total = 0
    print()
    print(f"Rolling dice. Rolls to make: {count}  Total: {total}")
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


def main():
    # get dice amount
    count = get_amount()
    print(f'Amount of dice: {count}')

    # get kind of dice
    kind = get_kind()
    print(f'Kind of dice: D{kind}')

    # set modifier "zero" values
    mod_add, mod_sub, mod_mul, mod_div = 0, 0, 1, 1

    # ask for any modifiers
    mod = ask_modifier()
    print(f'Mod: {mod}')
    if mod == 'y':
        # get modifier types (addition, subtraction, multiplication, division)
        mod_add = get_mod_add()
        mod_sub = get_mod_sub()
        mod_mul = get_mod_mul()
        mod_div = get_mod_div()
        print(f'Modifiers: {mod_add} added, {mod_sub} subtracted, {mod_mul} multiplied, {mod_div} divided')
    elif mod == 'n':
        print('No modifiers.')

    # ask if ready to roll
    answer = input(f'You are rolling {count} D{kind}. Ready to roll? ')
    if answer == 'y':
        # roll dice and apply modifiers
        total = roll_dice(count, kind)
        # apply modifiers
        print(f'Modifiers: {mod_add} added, {mod_sub} subtracted, {mod_mul} multiplied, {mod_div} divided')
        total = ((total + mod_add - mod_sub) * mod_mul) / mod_div
        print(f'Total: {total}')

    else:
        # don't roll
        print('No roll made.')


if __name__ == '__main__':
    main()
