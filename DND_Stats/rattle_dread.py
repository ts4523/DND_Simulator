import random
from DND_Stats.player_and_enemy import player_defense, players_turn


def rattle_dread(players, cargo, rds):
    # cr = 2
    hp = 50
    ac = 16
    turn = 0
    # rds = ['Rattle Dread Spine', 1.0, 0]
    first = True

    while True:
        # set the number of ground_players to a changeable variable
        player = players

        # this is the ground_players' turn
        if turn == 0:
            turn, pp = players_turn(player, ac, hp)

        # this is the rattle dread's turn
        elif turn == 1:
            turn = rattle_dread_turn(players)

        # when the enemy's hp is reduced to 0, the battle ends
        elif turn == 2:
            print('\033[1;33m  You have defeated the Rattle Dread! \033[0m')
            for item in cargo:
                if item == rds:
                    first = False
                    break
            if first:
                cargo.append(rds)
            haul = ((random.randint(1, 20)) + 1)
            rds[2] += haul
            print(f"\033[1;34m  You have collected {haul} Rattle Dread Spines.\033[0m")
            break

    return cargo, rds


def rattle_dread_turn(players):
    # set multiple attack counter
    print()
    multiple_attack = 2

    while multiple_attack > 0:
        # choose random attack and target
        attack = random.randint(1, 3)
        target = random.randint(1, players)

        # bite attack
        if attack == 1:
            # use one of Rattle Dread's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 4, 1, 10, 2, 0, 0
            print(f'\033[1;34m  The Rattle Dread used Bite on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage.\033[0m\n')

        # shriek attack
        elif attack == 2:
            # use one of Rattle Dread's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 0, 3, 4, 0, 0, 0
            print(f'\033[1;34m  The Rattle Dread used Shriek on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} thunder damage. '
                  f'Roll a DC 11 Con sav for 1/2 damage.\033[0m\n')

        # tail spine attack
        elif attack == 3:
            # use one of Rattle Dread's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 4, 1, 6, 2, 0, 0
            print(f'\033[1;34m  The Rattle Dread used Tail Spine on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage.\033[0m\n')

        else:
            pass

    return 0
