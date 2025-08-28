import random
from DND_Stats.player_and_enemy import player_defense, players_turn, player_grapple_break


def titan_scorpion(num_players, cargo, tsb, tsc, tsa, tsv, grip):
    # cr = 8
    hp = 115  # 180
    ac = 16
    turn = 0
    # tsb = ['Titan Scorpion Barb', 6.0, 10]
    # tsc = ['Titan Scorpion Claw', 6.0, 10]
    # tsa = ['Titan Scorpion Armor', 4.0, 20]
    # tsv = ['Titan Scorpion Venom', 2.0, 20]
    gh = 17
    gp = 0
    first = True

    while True:
        # set the number of ground_players to a changeable variable
        player = num_players

        # this is the ground_players' turn
        if turn == 0:
            if grip is True:
                # any grappled ground_players attempt to escape
                player_grapple_break(grip, gp, gh)

            turn, hp = players_turn(player, ac, hp)

        # this is the titan scorpion's turn
        elif turn == 1:
            turn = titan_scorpion_turn(player)

        # when the enemy's hp is reduced to 0, the battle ends
        elif turn == 2:
            print('\033[1;33m  You have defeated the Titan Scorpion!\033[0m')
            for item in cargo:
                if item == tsb:
                    first = False
                    break
            if first:
                cargo.append(tsb)
                cargo.append(tsc)
                cargo.append(tsa)
                cargo.append(tsv)
            tsb[2] += 1
            tsc[2] += 2
            haul1 = random.randint(1, 20)
            tsa[2] += haul1
            haul2 = (random.randint(1, 20) - 3)
            tsv[2] += haul2
            print(f"\033[1;34m    You have collected 1 Titan Scorpion Barb, 2 Titan Scorpion Claws,"
                  f"  {haul1} shards of Titan Scorpion Armor, and {haul2} vials of Titan Scorpion Venom.\033[0m")
            break

    return cargo, tsb, tsc, tsa, tsv


def titan_scorpion_turn(players):  # not complete
    # set multiple attack counter
    multiple_attack = 4

    while multiple_attack > 0:
        # choose random attack and target
        attack = random.randint(1, 3)
        target = random.randint(1, players)

        # web attack, not complete
        if attack == 1 and multiple_attack == 4:
            # use one of Titan Scorpion's attacks and set dice
            multiple_attack = multiple_attack - 4
            hit_add, dice1, kind1, add, dice2, kind2 = 7, 2, 10, 4, 1, 8
            print(f'\033[1;34m  The Titan Scorpion used Web on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage and '
                  f'{damage2} fire damage.\033[0m\n')

        # claw attack
        elif attack == 2:
            # use one of Titan Scorpion's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 7, 2, 6, 4, 0, 0
            print(f'\033[1;34m  The Titan Scorpion used Claw on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} bludgeoning damage.\033[0m')
            # if the titan scorpion hits, the target is now grappled
            if damage1 > 0:
                grip = True
                grip_play = target
                print(f'\033[1;34m    Player {grip_play} is now grappled.\033[0m')

            print()

        # sting attack
        elif attack == 3:
            # use one of Titan Scorpion's attacks and set dice
            multiple_attack = multiple_attack - 2
            hit_add, dice1, kind1, add, dice2, kind2 = 7, 2, 10, 4, 6, 10
            print(f'\033[1;34m  The Titan Scorpion used Sting on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage and {damage2} poison damage.'
                  f'  Roll a DC 15 Con sav for 1/2 damage.\033[0m\n')

        else:
            pass

    return 0


if __name__ == '__main__':
    test_num_players = 3
    test_cargo = []
    tsb0 = ['Titan Scorpion Barb', 6.0, 10]
    tsc0 = ['Titan Scorpion Claw', 6.0, 10]
    tsa0 = ['Titan Scorpion Armor', 4.0, 20]
    tsv0 = ['Titan Scorpion Venom', 2.0, 20]
    test_grip = False
    titan_scorpion(test_num_players, test_cargo, tsb0, tsc0, tsa0, tsv0, test_grip)
