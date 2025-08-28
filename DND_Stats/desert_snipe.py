import math
import random
from DND_Stats.player_and_enemy import player_defense, enemy_damage_receive


def desert_snipe(players, cargo, dsc):
    # cr = 1
    hp = 15  # (21 + (3 * (cr**2)))
    ac = 13  # (12 + (2 * cr))
    ec = random.randint(2, 6)
    pp = hp * ec
    turn = 0
    # dsc = ['Desert Snipe Claw', 0.5, 0]
    first = True

    while True:
        # set the number of ground_players to a changeable variable
        player = players

        # this is the ground_players' turn
        if turn == 0:
            print(f'\033[1;34m  You are fighting {ec} Desert Snipes!\033[0m')
            print(f'\033[1;34m  AC: {ac}  Pack HP: {pp}, {hp} each\033[0m\n')
            turn, pp, ec = players_turn(player, ac, pp)
            print(f'\033[1;34m    Player turns end.\033[0m')

        # this is the desert snipe's turn
        elif turn == 1:
            print(f'\033[1;34m    Snipes left: {ec}  Remaining Pack HP: {pp}\033[0m\n')
            turn = desert_snipe_turn(players)

        # when the enemy's hp is reduced to 0, the battle ends
        elif turn == 2:
            print('\033[1;33m  You have defeated the Desert Snipe Pack! \033[0m')
            for item in cargo:
                if item == dsc:
                    first = False
                    break
            if first:
                cargo.append(dsc)
            haul = ((random.randint(1, 20)) + 1)
            dsc[2] += haul
            print(f"\033[1;34m    You have collected {haul} Desert Snipe Claws.\033[0m")
            break

    return cargo, dsc


def desert_snipe_turn(players):
    # set multiple attack counter
    multiple_attack = 3

    while multiple_attack > 0:
        # choose random attack and target
        attack = random.randint(1, 2)
        target = random.randint(1, players)

        # bite attack
        if attack == 1:
            # use one of Desert Snipe's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 5, 1, 4, 2, 0, 0
            print(f'\033[1;34m  A Desert Snipe used Bite on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage.\033[0m\n')

        # claw attack
        elif attack == 2:
            # use one of Desert Snipe's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 5, 1, 6, 1, 0, 0
            print(f'\033[1;34m  A Desert Snipe used Claw on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} slashing damage.\033[0m\n')

        else:
            pass

    return 0


def players_turn(player, ac, pp):
    while player > 0 and pp > 0:
        # while it is the num_players' turns, input atk roll
        while True:
            attack = input('What is your attack roll?: ')
            if attack.isdigit():
                attack = int(attack)
                break
            # repeat question loop if not a number
            print('\033[1;31m  I need you to enter a number. \033[0m')

        # determine if the player hits
        if attack > ac:
            print('\033[1;32m  You hit! \033[0m')
            hp, damage = enemy_damage_receive(pp)
            player = player - 1
            pp = pp - damage
        else:
            print('\033[1;31m  You missed. \033[0m\n')
            player = player - 1

    # once all ground_players have attacked, assess hp and switch to the enemy's turn
    ec = math.ceil(pp / 15)
    if ec <= 0:
        turn = 2
    else:
        turn = 1

    return turn, pp, ec
