import random
from DND_Stats.player_and_enemy import players_turn, player_defense


def crowned_sedigan_turn(players):
    # set multiple attack counter
    print("\033[1;34m  It is now the Crowned Sedigan's turn.\033[0m")
    multiple_attack = 3

    while multiple_attack > 0:
        # choose random attack and target
        attack = random.randint(1, 4)
        target = random.randint(1, players)

        # bite attack
        if attack == 1:
            # use one of Crowned Sedigan's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 11, 2, 10, 6, 1, 8
            print(f'\033[1;34m  The Crowned Sedigan used Bite on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage and '
                  f'{damage2} fire damage.\033[0m\n')

        # claw attack
        elif attack == 2:
            # use one of Crowned Sedigan's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 11, 2, 6, 6, 0, 0
            print(f'\033[1;34m  The Crowned Sedigan used Claw on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} slashing damage.\033[0m\n')

        # poison barb attack
        elif attack == 3:
            # use one of Crowned Sedigan's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 7, 2, 8, 4, 1, 8
            print(f'\033[1;34m  The Crowned Sedigan used Poison Barb on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage and '
                  f'{damage2} poison damage.\033[0m\n')

        # scorching breath attack
        elif attack == 4 and multiple_attack == 3:
            # use one of Crowned Sedigan's attacks and set dice
            multiple_attack = multiple_attack - 3
            hit_add, dice1, kind1, add, dice2, kind2 = 0, 11, 8, 0, 0, 0
            print(f'\033[1;34m  The Crowned Sedigan used Scorching Breath on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} fire damage.\033[0m\n')

        else:
            pass

    print(f"\033[1;34m  The Crowned Sedigan's turn ends.\033[0m\n")
    return 0


def crowned_sedigan(num_players, cargo, csh, csb, csc, css, csv):
    # cr = 14
    hp = 225
    ac = 19
    turn = 0
    # csh = ['Crowned Sedigan Horn ', 10.0, 10]
    # csb = ['Crowned Sedigan Barb ', 8.0, 10]
    # csc = ['Crowned Sedigan Claw ', 6.0, 20]
    # css = ['Crowned Sedigan Scale', 4.0, 20]
    # csv = ['Crowned Sedigan Venom', 8.0, 10]
    first = True

    while True:
        # set the number of ground_players to a changeable variable
        player = num_players

        # this is the ground_players' turn
        if turn == 0:
            turn, hp = players_turn(player, ac, hp)

        # this is the crowned sedigan's turn
        elif turn == 1:
            turn = crowned_sedigan_turn(player)

        # when the enemy's hp is reduced to 0, the battle ends
        elif turn == 2:
            print('\033[1;33m  You have defeated the Crowned Sedigan! \033[0m')
            for item in cargo:
                if item == csh:
                    first = False
                    break
            if first:
                cargo.append(csh)
                cargo.append(csb)
                cargo.append(csc)
                cargo.append(css)
                cargo.append(csv)
            csh[2] += 10
            csb[2] += 1
            csc[2] += 10
            haul1 = random.randint(1, 20) * 5
            css[2] += haul1
            haul2 = random.randint(1, 20) - 5
            csv[2] += haul2
            print(f"\033[1;34m    You have collected 10 Crowned Sedigan Horns, 1 Crowned Sedigan Barb, "
                  f"10 Crowned Sedigan Claws, {haul1} Crowned Sedigan Scales, "
                  f"and {haul2} vials of Crowned Sedigan Venom.\033[0m")
            break
    return cargo, csh, csb, csc, css, csv


if __name__ == '__main__':
    test_num_players = 3
    test_cargo = []
    csh0 = ['Crowned Sedigan Horn ', 10.0, 10]
    csb0 = ['Crowned Sedigan Barb ', 8.0, 10]
    csc0 = ['Crowned Sedigan Claw ', 6.0, 20]
    css0 = ['Crowned Sedigan Scale', 4.0, 20]
    csv0 = ['Crowned Sedigan Venom', 8.0, 10]
    crowned_sedigan(test_num_players, test_cargo, csh0, csb0, csc0, css0, csv0)
