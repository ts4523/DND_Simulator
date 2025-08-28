import random
from DND_Stats.player_and_enemy import player_defense, players_turn


def sedigan(players, cargo, sdh, sdc, sds):
    # cr = 7
    hp = 150
    ac = 18
    turn = 0
    # sdh = ['SeDigan Horn', 6.0, 50]
    # sdc = ['SeDigan Claw', 4.0, 50]
    # sds = ['SeDigan Scale', 2.0, 60]
    first = True

    while True:
        # set the number of ground_players to a changeable variable
        player = players

        # this is the ground_players' turn
        if turn == 0:
            turn, hp = players_turn(player, ac, hp)

        # this is the sedigan's turn
        elif turn == 1:
            turn = sedigan_turn(players)

        # when the enemy's hp is reduced to 0, the battle ends
        elif turn == 2:
            print('\033[1;33m  You have defeated the Sedigan!\033[0m')
            for item in cargo:
                if item == sdh:
                    first = False
                    break
            if first:
                cargo.append(sdh)
                cargo.append(sdc)
                cargo.append(sds)
            haul = ((random.randint(1, 20)) * 4)
            sdh[2] += 5
            sdc[2] += 10
            sds[2] += haul
            print(f"\033[1;34m  You have collected 5 Sedigan Horns, 10 Sedigan Claws, and "
                  f"{haul} Sedigan Scales.\033[0m")
            break

    return cargo, sdh, sdc, sds


def sedigan_turn(players):
    # set multiple attack counter
    multiple_attack = 2

    while multiple_attack > 0:
        # choose random attack and target
        attack = random.randint(1, 4)
        target = random.randint(1, players)

        # bite attack
        if attack == 1:
            # use one of Sedigan's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 7, 2, 10, 4, 1, 8
            print(f'\033[1;34m  The Sedigan used Bite on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage and '
                  f'{damage2} fire damage.\033[0m\n')

        # claw attack
        elif attack == 2:
            # use one of Sedigan's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 7, 2, 6, 4, 0, 0
            print(f'\033[1;34m  The Sedigan used Claw on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} slashing damage.\033[0m\n')

        # tail swipe attack
        elif attack == 3:
            # use one of Sedigan's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 5, 1, 4, 3, 0, 0
            print(f'\033[1;34m  The Sedigan used Tail Swipe on Player {target}!')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} bludgeoning damage.\033[0m\n')

        # scorching breath attack
        elif attack == 4 and multiple_attack == 3:
            # use one of Sedigan's attacks and set dice
            multiple_attack = multiple_attack - 2
            hit_add, dice1, kind1, add, dice2, kind2 = 0, 8, 8, 0, 0, 0
            print(f'\033[1;34m  The Sedigan used Scorching Breath on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} fire damage. '
                  f'Roll a DC 15 Con sav for 1/2 damage.\033[0m\n')

        else:
            pass

    return 0
