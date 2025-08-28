# This code is for my DND campaign. It only rolls with a D20 dice.It asks how
# you are rolling (regularly, with advantage, with disadvantage) and if you
# have any modifiers to apply to the roll (+-*/). It then compares your roll
# with a set of outcomes to determine what you discover.

# Written by Timothy Serrano

import random
from DND_Stats.canyon_viper import canyon_viper
from DND_Stats.crowned_sedigan import crowned_sedigan
from DND_Stats.desert_snipe import desert_snipe
from DND_Stats.greatwyrm import greatwyrm
from DND_Stats.rattle_dread import rattle_dread
from DND_Stats.sedigan import sedigan
from DND_Stats.stone_talus import stone_talus
from DND_Stats.titan_scorpion import titan_scorpion


def ask_operation():
    while True:
        # ask what operation to use.
        operate = input("\nWhat kind of dice roll is this? (reg/adv/dadv): ")
        if operate == 'reg':
            print('\033[1;34m  Operation to make: Regular Roll\033[0m')
            break
        elif operate == 'adv':
            print('\033[1;34m  Operation to make: Roll Advantage\033[0m')
            break
        elif operate == 'dadv':
            print('\033[1;34m  Operation to make: Roll Disadvantage\033[0m')
            break
        # repeat question loop if input is not r/a/d.
        print("\033[1;31m  I need you to enter reg/adv/dadv\033[0m")

    return operate


def get_mod_add():
    while True:
        # set how much to add
        mod_add = input('How much is added? (0 = no addition): ')
        if mod_add.isdigit():
            mod_add = int(mod_add)
            break
        # repeat question loop if not a number
        print('\033[1;31m  I need you to enter a number.\033[0m')

    return mod_add


def get_mod_sub():
    while True:
        # set how much to add
        mod_sub = input('How much is subtracted? (0 = no subtraction): ')
        if mod_sub.isdigit():
            mod_sub = int(mod_sub)
            break
        # repeat question loop if not a number
        print('\033[1;31m  I need you to enter a number.\033[0m')

    return mod_sub


def get_mod_mul():
    while True:
        # set how much to add
        mod_mul = input('How much is it multiplied? (1 = no multiplication): ')
        if mod_mul.isdigit():
            mod_mul = int(mod_mul)
            break
        # repeat question loop if not a number
        print('\033[1;31m  I need you to enter a number.\033[0m')

    return mod_mul


def get_mod_div():
    while True:
        # set how much to add
        mod_div = input('How much is it divided? (1 = no division): ')
        if mod_div.isdigit():
            mod_div = int(mod_div)
            break
        # repeat question loop if not a number
        print('\033[1;31m  I need you to enter a number.\033[0m')

    return mod_div


def ask_modifier():
    while True:
        # ask for modifiers.
        mod_add, mod_sub, mod_mul, mod_div = 0, 0, 1, 1
        mod = input("Are there any modifiers? (yes/no): ")
        print()
        if mod == 'yes':
            mod_add = get_mod_add()
            mod_sub = get_mod_sub()
            mod_mul = get_mod_mul()
            mod_div = get_mod_div()
            print(f'\033[1;34m  Modifiers: add {mod_add}, subtract {mod_sub}, '
                  f'multiply {mod_mul}, divide {mod_div}\033[0m\n')
            break
        elif mod == 'no':
            break
        # repeat question loop if input is not yes/no.
        else:
            print("\033[1;31m  I need you to enter yes/no\033[0m")

    return mod, mod_add, mod_sub, mod_mul, mod_div


def roll_regular():
    answer = input(f'You are rolling a regular D20. Ready to roll? ')

    if answer == 'yes':
        # roll dice
        roll = random.randint(1, 20)
        print(f'\n\033[1;34m  You rolled a {roll}\033[0m')
        return roll

    else:
        # don't roll
        print('\033[1;31m  No roll made.\033[0m')
        return -10


def roll_advantage():
    answer = input(f'You are rolling 2 D20 with advantage. Ready to roll? ')

    if answer == 'yes':
        # roll dice twice
        roll1 = random.randint(1, 20)
        roll2 = random.randint(1, 20)
        print(f'\n\033[1;34m  Roll 1: {roll1}  Roll 2: {roll2}\033[0m\n')

        # if roll1 is greater than or the same as roll2 return roll1
        if roll1 >= roll2:
            print(f'\033[1;34m  You rolled a {roll1}\033[0m')
            return roll1

        # if roll2 is greater than roll1 return roll2
        else:
            print(f'\033[1;34m  You rolled a {roll2}\033[0m')
            return roll2
    else:
        # don't roll
        print('\033[1;31m  No roll made.\033[0m')
        return -10


def roll_disadvantage():
    answer = input(f'You are rolling 2 D20 with disadvantage. Ready to roll? ')

    if answer == 'yes':
        # roll dice twice
        roll1 = random.randint(1, 20)
        roll2 = random.randint(1, 20)
        print(f'\n\033[1;34m  Roll 1: {roll1}  Roll 2: {roll2}\033[0m\n')

        # if roll1 is greater than or the same as roll2 return roll2
        if roll1 >= roll2:
            print(f'\033[1;34m  You rolled a {roll2}\033[0m')
            return roll2

        # if roll2 is greater than roll1 return roll1
        else:
            print(f'\033[1;34m  You rolled a {roll1}\033[0m')
            return roll1

    else:
        # don't roll
        print('\033[1;31m  No roll made.\033[0m')
        return -10


def get_hunt(cargo, team_stats, ru, u, s, lu, ri, i, g, c, rlt, lt,
             csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, snc, cvv, cvf):
    while True:
        count = input("How many hunts do you want to make?: ")
        if count.isdigit():
            count = int(count)
            break
        print("\033[1;31m  I need you to enter a number.\033[0m")

    ask = input("Ready to hunt? (yes/quit): ")
    if ask == 'yes':
        while count > 0:
            (cargo, ru, u, s, lu, ri, i, g, c, rlt, lt, csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc,
             sds, rds, snc, cvv, cvf) = hunt(cargo, team_stats, ru, u, s, lu, ri, i, g, c, rlt, lt,
                                             csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds,
                                             snc, cvv, cvf)
            count -= 1
    elif ask == 'quit':
        print("\033[1;34m  You have quit the hunt.\033[0m")
    else:
        print("\033[1;31m  I did not recognize this prompt so I am cancelling the hunt.\033[0m")

    return (cargo, ru, u, s, lu, ri, i, g, c, rlt, lt,
            csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, snc, cvv, cvf)


def hunt(cargo, players,
         ru, u, s, lu, ri, i, g, c, rlt, lt,
         csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf):

    first = True
    plays = players[0]

    # ask what operation to use
    operate = ask_operation()
    print()

    # ask if there are modifiers
    mod, mod_add, mod_sub, mod_mul, mod_div = ask_modifier()
    roll = 0

    # if the player wants to roll regularly, roll regularly
    if operate == 'reg':
        # ask if ready to roll and then roll regularly and apply modifiers
        roll = roll_regular()
        roll = ((roll + mod_add - mod_sub) * mod_mul) / mod_div
        print(f'\033[1;34m  Final roll: {roll}\033[0m\n')

    # if the player wants to roll with advantage, roll with advantage
    elif operate == 'adv':
        # ask if ready to roll and then roll with advantage and apply modifiers
        roll = roll_advantage()
        roll = ((roll + mod_add - mod_sub) * mod_mul) / mod_div
        print(f'\033[1;34m  Final roll: {roll}\033[0m\n')

    # if the player wants to roll with disadvantage, roll with disadvantage
    elif operate == 'dadv':
        # ask if ready to roll and then roll with disadvantage and apply modifiers
        roll = roll_disadvantage()
        roll = ((roll + mod_add - mod_sub) * mod_mul) / mod_div
        print(f'\033[1;34m  Final roll: {roll}\033[0m\n')

    # after rolling, compare the roll value to a table to determine what you encounter
    if roll == -10:
        print('\033[1;31m  No roll was made.\033[0m')

    elif roll < -10 or roll == -9:
        for item in cargo:
            if item == u:
                first = False
                break
        if first:
            cargo.append(u)
        haul = (random.randint(1, 20)) // 2
        u[2] += haul
        print(f'\033[1;34m  You found an Unobtainium deposit and collected {haul} Unobtainium!\033[0m')
        print(cargo)

    elif roll == -8:
        for item in cargo:
            if item == rlt:
                first = False
                break
        if first:
            cargo.append(rlt)
        rlt[2] += 1
        print('\033[1;34m  You found a piece of Rare Lost Tech!\033[0m')
        print(cargo)

    elif roll == -7 or roll == 9:
        for item in cargo:
            if item == lt:
                first = False
                break
        if first:
            cargo.append(lt)
        lt[2] += 3
        print('\033[1;34m  You found 3 pieces of Lost Tech!\033[0m')
        print(cargo)

    elif roll == -6 or roll == 10:
        for item in cargo:
            if item == g:
                first = False
                break
        if first:
            cargo.append(g)
        haul = (random.randint(1, 20)) * 3
        g[2] += haul
        print(f'\033[1;34m  You found a Large Gold deposit and collected {haul} gold!\033[0m')
        print(cargo)

    elif roll == -5 or roll == -4:
        for item in cargo:
            if item == s:
                first = False
                break
        if first:
            cargo.append(s)
        haul = (random.randint(1, 20)) // 2
        s[2] += haul
        print(f'\033[1;34m  You found a Shika deposit and collected {haul} Shika!\033[0m')
        print(cargo)

    elif roll == -3 or 11 <= roll <= 12:
        for item in cargo:
            if item == i:
                first = False
                break
        if first:
            cargo.append(i)
        haul = (random.randint(1, 20)) * 2
        i[2] += haul
        print(f'\033[1;34m  You found a Medium Iron deposit and collected {haul} Iron!\033[0m')
        print(cargo)

    elif roll == -2 or roll == 6:
        for item in cargo:
            if item == g:
                first = False
                break
        if first:
            cargo.append(g)
        haul = (random.randint(1, 20))
        g[2] += haul
        print(f'\033[1;34m  You found a Small Gold deposit and collected {haul} Gold!\033[0m')
        print(cargo)

    elif roll == -1 or 7 <= roll <= 8:
        for item in cargo:
            if item == i:
                first = False
                break
        if first:
            cargo.append(i)
        haul = (random.randint(1, 20))
        i[2] += haul
        print(f'\033[1;34m  You found a Small Iron deposit and collected {haul} Iron!\033[0m')
        print(cargo)

    elif roll == 0 or roll == 5:
        for item in cargo:
            if item == c:
                first = False
                break
        if first:
            cargo.append(c)
        haul = (random.randint(1, 20)) * 10
        c[2] += haul
        print(f'\033[1;34m  You found a Copper deposit and collected {haul} Copper!\033[0m')
        print(cargo)

    elif 1 <= roll <= 4:
        print('\033[1;34m  You found nothing. Better luck next time.\033[0m')
    elif roll == 13:
        for item in cargo:
            if item == i:
                first = False
                break
        if first:
            cargo.append(i)
        haul = (random.randint(1, 20))
        i[2] += haul
        print(f'\033[1;34m  You found a Large Iron deposit and collected {haul} Iron!\033[0m')
        print(cargo)

    elif 14 <= roll <= 15:
        print('\033[1;34m  You encountered a Canyon Viper!\033[0m')
        cargo, cvv, cvf = canyon_viper(plays, cargo, cvv, cvf)
        print(cargo)

    elif 16 <= roll <= 18:
        print('\033[1;34m  You encountered a Desert Snipe Pack!\033[0m')
        cargo, dsc = desert_snipe(plays, cargo, dsc)
        print(cargo)

    elif 19 <= roll <= 20:
        print('\033[1;34m  You encountered a Rattle Dread!\033[0m')
        cargo, rds = rattle_dread(plays, cargo, rds)
        print(cargo)

    elif 21 <= roll <= 22:
        print('\033[1;34m  You encountered a Sedigan!\033[0m')
        cargo, sdh, sdc, sds = sedigan(plays, cargo, sdh, sdc, sds)
        print(cargo)

    elif 23 <= roll <= 25:
        print('\033[1;34m  You encountered a Titan Scorpion!\033[0m')
        cargo, tsb, tsc, tsa, tsv = titan_scorpion(plays, cargo, tsb, tsc, tsa, tsv, grip=False)
        print(cargo)

    elif 26 <= roll <= 27:
        print('\033[1;34m  You encountered a Stone Talus!\033[0m')
        cargo, s, i, g = stone_talus(plays, cargo, s, i, g)
        print(cargo)

    elif 28 <= roll <= 29:
        print('\033[1;34m  You encountered a Greatwyrm!\033[0m')
        cargo, gsc, gsa = greatwyrm(plays, cargo, gsc, gsa)
        print(cargo)

    elif roll >= 30:
        print('\033[1;34m  You encountered a Crowned Sedigan!\033[0m')
        cargo, csh, csb, csc, css, csv = crowned_sedigan(plays, cargo, csh, csb, csc, css, csv)
        print(cargo)

    return (cargo,
            ru, u, s, lu, ri, i, g, c, rlt, lt,
            csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf)


if __name__ == '__main__':
    # list of all metals
    ru0 = ['Refined Unobtainium', 0]
    u0 = ['Unobtainium', 0]
    s0 = ['Shika', 0]
    lu0 = ['Lumosite', 0]
    ri0 = ['Refined Iron', 0]
    i0 = ['Iron', 0]
    g0 = ['Gold', 100]
    c0 = ['Copper', 0]
    rlt0 = ['Rare Lost Tech', 0]
    lt0 = ['Lost Tech', 0]

    # list of all monster parts
    csh0 = ['Crowned Sedigan Horn', 0]
    csb0 = ['Crowned Sedigan Barb', 0]
    csc0 = ['Crowned Sedigan Claw', 0]
    css0 = ['Crowned Sedigan Scale', 0]
    csv0 = ['Crowned Sedigan Venom', 0]
    gsc0 = ['Greatwyrm SCale', 0]
    gsa0 = ['Greatwyrm SAliva', 0]
    tsb0 = ['Titan Scorpion Barb', 0]
    tsc0 = ['Titan Scorpion Claw', 0]
    tsa0 = ['Titan Scorpion Armor', 0]
    tsv0 = ['Titan Scorpion Venom', 0]
    sdh0 = ['SeDigan Horn', 0]
    sdc0 = ['SeDigan Claw', 0]
    sds0 = ['SeDigan Scale', 0]
    rds0 = ['Rattle Dread Spine', 0]
    dsc0 = ['Desert Snipe Claw', 0]
    cvv0 = ['Canyon Viper Venom', 0]
    cvf0 = ['Canyon Viper Fangs', 0]

    test_players = [3, 10]
    test_cargo = [s0, lu0, i0, g0, c0, lt0]
    hunt(test_cargo, test_players,
         ru0, u0, s0, lu0, ri0, i0, g0, c0, rlt0, lt0,
         csh0, csb0, csc0, css0, csv0, gsc0, gsa0, tsb0, tsc0, tsa0, tsv0, sdh0, sdc0, sds0, rds0, dsc0, cvv0, cvf0)
