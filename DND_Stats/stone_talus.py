import random
from DND_Stats.player_and_enemy import player_defense, enemy_damage_receive


def stone_talus(num_players, cargo, s, i, g):
    hp, ac, turn, arms = 276, 20, 0, 2
    climb = False
    down = False
    first = False
    # s = ['Shika', 6.0, 0]
    # i = ['Iron', 1.0, 0]
    # g = ['Gold', 1.0, 0]
    player = num_players
    all_players = []

    # make a list of all the ground_players in this battle
    while player > 0:
        all_players.append(player)
        player -= 1

    players_on_talus = []
    players_on_ground = all_players
    print(f"\033[1;34m    Players on Talus: {players_on_talus}   Players on Ground: {players_on_ground}\033[0m")

    while True:
        # set the number of ground_players to a changeable variable
        player = num_players

        # this is the ground_players' turn
        if turn == 0:
            turn, hp, climb, players_on_talus, players_on_ground = players_turn(player, hp, ac, climb)

        # this is the stone talus's turn
        elif turn == 1:
            turn, climb, down, arms, players_on_talus, players_on_ground = (
                stone_talus_turn(climb, down, arms, players_on_talus, players_on_ground))

        # when the enemy's hp is reduced to 0, the battle ends
        elif turn == 2:
            print('\033[1;33m  You have defeated the Stone Talus!\033[0m')
            for item in cargo:
                if item == s:
                    first = False
                    break
            if first:
                cargo.append(s)
                cargo.append(i)
                cargo.append(g)
            haul1 = random.randint(1, 20) + 5
            s[2] += haul1
            haul2 = random.randint(1, 20) + 10
            i[2] += haul2
            haul3 = random.randint(1, 20) + 15
            g[2] += haul3
            print(f"\033[1;34m  You have collected {haul1} Shika, {haul2} Iron, and "
                  f"{haul3} Gold from the Stone Talus.\033[0m")
            break

    return cargo, s, i, g


# the talus slams its body into the ground to damage ground_players and gain an arm
def slam(down, arms, target, multiple_attack):
    if down is True:
        print("\033[1;34m  The Stone Talus got back up.\033[0m")
        down = False
        multiple_attack -= 1
    elif arms < 2:
        hit_add, dice1, kind1, add, dice2, kind2 = 8, 5, 10, 4, 0, 0
        print(f'\033[1;34m  The Stone Talus used Slam on Player {target}!\033[0m')

        damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
        print(f'\033[1;34m    Player {target} was dealt {damage1} bludgeoning damage.\n'
              f'    The Stone Talus has gained an arm and is now prone on the ground.\033[0m')
        arms += 1
        down = True
        multiple_attack -= 2

    return down, arms, multiple_attack


def rumble(players_on_talus, players_on_ground, climb):
    if climb is True:
        print(f'\033[1;34m  The Stone Talus used Rumble!\033[0m')
        count, damage1 = 6, 0
        held_on = []

        # roll 6d6 for damage
        while count > 0:
            sub_dmg = random.randint(1, 6)
            damage1 += sub_dmg
            count -= 1

        print(f'\033[1;34m    Players {players_on_talus} on the Stone Talus were dealt {damage1} bludgeoning damage. '
              f'All Players climbing the Stone Talus must make a Strength check.\033[0m\n')

        for play in players_on_talus:
            chk = int(input(f"What is Player {play}'s Strength check?: "))
            if chk > 35:
                print(f"\033[1;32m  Player {play} managed to stay on the Talus.\033[0m\n")
                held_on.append(play)
            else:
                print(f"\033[1;31m  Player {play} was knocked off the Stone Talus.\033[0m\n")
                players_on_ground.append(play)

        players_on_talus = held_on
        print(f"\033[1;34m    Players on Talus: {players_on_talus}   Players on Ground: {players_on_ground}\033[0m")

        if len(held_on) == 0:
            climb = False

    return players_on_talus, players_on_ground, climb


def stone_talus_turn(climb, down, arms, players_on_talus, players_on_ground):
    # set multiple attack counter
    multiple_attack = 2
    # rumble attack
    players_on_talus, players_on_ground, climb = rumble(players_on_talus, players_on_ground, climb)

    while multiple_attack > 0 and arms > 0:
        # choose random attack and target
        attack = random.randint(1, 3)
        target = random.choices(players_on_ground)

        # fist attack: can only be used against ground Players
        if attack == 1:
            # use one of Stone Talus's attacks and set dice
            multiple_attack -= 1
            hit_add, dice1, kind1, add, dice2, kind2 = 8, 3, 10, 4, 0, 0
            print(f'\033[1;34m  The Stone Talus used Fist on Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} bludgeoning damage.\033[0m\n')

        # lob attack: can only be used against ground Players
        elif attack == 2:
            # use one of Stone Talus's attacks and set dice
            multiple_attack -= 1
            arms -= 1
            hit_add, dice1, kind1, add, dice2, kind2 = 8, 2, 8, 4, 0, 0
            print(f'\033[1;34m  The Stone Talus Lobbed an arm at Player {target}!\033[0m')

            damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
            print(f'\033[1;34m    Player {target} was dealt {damage1} bludgeoning damage.\033[0m\n')

        # slam attack: can only be used against ground Players
        elif attack == 3:
            down, arms, multiple_attack = slam(down, arms, target, multiple_attack)

        else:
            pass

    return 0, down, climb, arms, players_on_talus, players_on_ground


def players_turn(num_play, hp, ac, climb):
    print('\n\033[1;34m  It is now the Players turn.\033[0m')
    play = 1
    climbing_players = []
    ground_players = []
    while num_play > 0 and hp > 0:
        action = input(f"Player {play}, what is your action?: ")

        if action == 'attack':
            # while it is the ground_players' turns, input atk roll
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
                hp, damage = enemy_damage_receive(hp)
            else:
                print('\033[1;31m  You missed.\n\033[0m')

            ground_players.append(play)
            num_play -= 1
            play += 1

        elif action == 'climb':
            print("\033[1;34m  You have climbed onto the Stone Talus.\033[0m\n")
            climbing_players.append(play)
            num_play -= 1
            climb = True
            play += 1

        else:
            print("\033[1;31m  I need you to enter (attack/climb).\033[0m")

    # once all ground_players have attacked, assess hp and switch to the enemy's turn
    players_on_talus = climbing_players
    players_on_ground = ground_players
    print(f"\033[1;34m    Players on Talus: {players_on_talus}   Players on Ground: {players_on_ground}\033[0m\n")
    if hp <= 0:
        turn = 2
    else:
        turn = 1

    return turn, hp, climb, players_on_talus, players_on_ground


if __name__ == '__main__':
    test_num_players = 3
    test_cargo = []
    s0 = ['Shika', 6.0, 0]
    i0 = ['Iron', 1.0, 0]
    g0 = ['Gold', 1.0, 0]
    stone_talus(test_num_players, test_cargo, s0, i0, g0)
