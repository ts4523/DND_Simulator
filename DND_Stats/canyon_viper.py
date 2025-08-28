import random
from DND_Stats.player_and_enemy import player_defense, players_turn


def canyon_viper(plays, cargo, cvv, cvf):
    # cr = 1
    hp = 33  # //ground_players[1]
    ac = 11  # //ground_players[1]
    turn = 0
    # cvv = ['Canyon Viper Venom', 1.0, 0]
    # cvf = ['Canyon Viper Fangs', 0.5, 0]
    first = True

    while True:
        # set the number of ground_players to a changeable variable
        play = plays

        # this is the ground_players' turn
        if turn == 0:
            turn, hp = players_turn(play, ac, hp)

        # this is the canyon viper's turn
        elif turn == 1:
            turn = canyon_viper_turn(plays)

        # when the enemy's hp is reduced to 0, the battle ends
        elif turn == 2:
            print('\033[1;33m  You have defeated the Canyon Viper! \033[0m')
            for item in cargo:
                if item == cvf:
                    first = False
                    break
            if first:
                cargo.append(cvf)
                cargo.append(cvv)
            haul = ((random.randint(1, 20))//4)
            cvf[2] += 2
            cvv[2] += haul
            print(f"\033[1;34m    You have collected 2 Canyon Viper Fangs and "
                  f"{haul} vials of Canyon Viper Venom.\033[0m")
            break

    return cargo, cvv, cvf


def canyon_viper_turn(plays):
    # set multiple attack counter
    print()
    multiple_attack = 1

    while multiple_attack > 0:
        # choose random attack and target
        attack = random.randint(1, 1)
        target = random.randint(1, plays)

        # bite attack
        if attack == 1:
            # use one of Canyon Viper's attacks and set dice
            multiple_attack = multiple_attack - 1
            hit_add, dice1, kind1, add, dice2, kind2 = 6, 1, 4, 2, 1, 4
            print(f'\033[1;34m  The Canyon Viper used Bite on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage and '
                  f'{damage2} poison damage.\033[0m')
            print()

        else:
            pass

    return 0
