import random
from DND_Stats.player_and_enemy import player_defense, enemy_damage_receive


def player_grapple_break(grappling, grappled_player, grapple_hold, ground_players):
    while grappling is True:
        # get player's DC roll
        while True:
            print(f'\033[1;34m  Player {grappled_player} tries to escape being grappled.\033[0m')
            grip_break = input(f'What is Player {grappled_player}s DC? You must roll a DC 17 to escape: ')
            if grip_break.isdigit():
                grip_break = int(grip_break)
                break
            # repeat question loop if not a number
            print('\033[1;31m  I need you to enter a number. \033[0m')

        if grip_break > grapple_hold:
            print(f'\033[1;32m    Player {grappled_player} broke out of the grapple. \033[0m')
            grappling = False
            ground_players.append(grappled_player)
            grappled_player = None
        else:
            print(f'\033[1;31m    Player {grappled_player} failed to escape. \033[0m')
            break

    return grappling, grappled_player, grapple_hold, ground_players


def greatwyrm(num_players, cargo, gsc, gsa):
    # cr = 13
    hp = 165
    ac = 19
    turn = 0
    # gsc = ['Greatwyrm SCale', 6.0, 10]
    # gsa = ['Greatwyrm SAliva', 4.0, 10]
    first = True
    grappling = False
    swallow = False
    grapple_hold = 17
    grappled_player = None
    swallowed_players = []
    player = num_players
    all_players = []

    # make a list of all the ground_players in this battle
    while player > 0:
        all_players.append(player)
        player -= 1

    ground_players = all_players

    while True:
        # this is the players' turn
        if turn == 0:
            if grappling is True:
                # any grappled players attempt to escape before turns
                grappling, grappled_player, grapple_hold, ground_players = (
                    player_grapple_break(grappling, grappled_player, grapple_hold, ground_players))
            print(f"\033[1;34m  Ground: {ground_players}  Swallowed: {swallowed_players}  "
                  f"Grappled: {grappled_player}\033[0m")

            # players turn
            turn, hp = players_turn(ground_players, hp, ac)
            print(f"\033[1;34m  Ground: {ground_players}  Swallowed: {swallowed_players}  "
                  f"Grappled: {grappled_player}\033[0m")

        # this is the greatwyrm's turn
        elif turn == 1:
            turn, ground_players, grappling, grappled_player, swallow, swallowed_players = (
                greatwyrm_turn(ground_players, grappling, grappled_player, swallow, swallowed_players))
            print(f"\033[1;34m  Ground: {ground_players}  Swallowed: {swallowed_players}  "
                  f"Grappled: {grappled_player}\033[0m")

        # when the enemy's hp is reduced to 0, the battle ends
        elif turn == 2:
            print('\033[1;33m  You have defeated the Greatwyrm! \033[0m')
            for item in cargo:
                if item == gsc:
                    first = False
                    break
            if first:
                cargo.append(gsc)
                cargo.append(gsa)
            haul1 = random.randint(1, 20) * 2
            gsc[2] += haul1
            haul2 = (random.randint(1, 20) - 4)
            gsa[2] += haul2
            print(f"\033[1;34m    You have collected {haul1} shards of Greatwyrm Scales and "
                  f"{haul2} vials of Greatwyrm Saliva.\033[0m")
            break

    return cargo, gsc, gsa


def digest(swallow, swallowed_players):
    if swallow is True:
        count = 5
        damage = 0
        while count > 0:
            sub_damage = random.randint(1, 6)
            damage += sub_damage
            count -= 1

        print(f'\033[1;34m    Player {swallowed_players} was dealt {damage} acid damage.\033[0m\n')


def bite(target):
    # set dice
    hit_add, dice1, kind1, add, dice2, kind2 = 11, 3, 10, 6, 0, 0
    print(f'\033[1;34m  The Greatwyrm used Bite on Player {target}!\033[0m')

    damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
    print(f'\033[1;34m    Player {target} was dealt {damage1} piercing damage.\033[0m\n')


def swallow_atk(grappled_player, ground_players, swallowed_players):
    # the Greatwyrm can only use this attack on a grappled player
    print(f'\033[1;34m  The Greatwyrm used Swallow on Player {grappled_player}!\033[0m')

    grappling, swallow = False, True
    swallowed_players.append(grappled_player)
    print(f'\n\033[1;34m    Player {grappled_player} is now swallowed.\033[0m\n')
    grappled_player = None

    return grappling, swallow, grappled_player, ground_players, swallowed_players


def tongue(grappling, grappled_player, ground_players):
    free_players = []
    target = random.choice(ground_players)
    hit_add, dice1, kind1, add, dice2, kind2 = 11, 1, 8, 6, 0, 0
    print(f'\033[1;34m  The Greatwyrm used Tongue on Player {target}!\033[0m')

    damage1, damage2 = player_defense(target, hit_add, dice1, kind1, add, dice2, kind2)
    print(f'\033[1;34m    Player {target} was dealt {damage1} bludgeoning damage.\033[0m')

    # if the greatwyrm hits, the target is now grappled
    if damage1 > 0:
        grappling = True
        grappled_player = target
        print(f'\033[1;34m    Player {grappled_player} is now grappled.\033[0m')

        for player in ground_players:
            if player != target:
                free_players.append(player)
        ground_players = free_players

    return grappling, grappled_player, ground_players


def greatwyrm_turn(ground_players, grappling, grappled_player, swallow, swallowed_players):
    # this enemy has a set pattern of attack so only pick a target
    print("\033[1;34m  It is now the Greatwyrm's turn.\033[0m")
    target = random.choices(ground_players)

    # deal damage to swallowed players
    digest(swallow, swallowed_players)

    if grappling is False:
        # bite attack. this can only be done if greatwyrm is not grappling
        bite(target)

    else:
        # swallow attack. this can only be done if greatwyrm is grappling, not complete
        grappling, swallow, grappled_player, ground_players, swallowed_players = (
            swallow_atk(grappled_player, ground_players, swallowed_players))

    # tongue attack. this can only be done if greatwyrm is not grappling, not complete
    grappling, grappled_player, ground_players = tongue(grappling, grappled_player, ground_players)

    turn = 0
    print("\n\033[1;34m  The Greatwyrm's turn ends.\033[0m\n")
    return turn, ground_players, grappling, grappled_player, swallow, swallowed_players


def players_turn(ground_players, hp, ac):
    print('\033[1;34m  It is now the Players turn.\033[0m')
    while hp > 0:
        for player in ground_players:
            while True:
                attack = input(f'What is your attack roll, Player {player}?: ')
                if attack.isdigit():
                    attack = int(attack)
                    break
                # repeat question loop if not a number
                print('\033[1;31m  I need you to enter a number. \033[0m')

            # determine if the player hits
            if attack > ac:
                print('\033[1;32m  You hit!\033[0m')
                hp, damage = enemy_damage_receive(hp)
            else:
                print('\033[1;31m  You missed.\n\033[0m')

    if hp <= 0:
        turn = 2
    else:
        turn = 1

    return turn, hp


if __name__ == '__main__':
    test_num_players = 3
    test_cargo = []
    gsc0 = ['Greatwyrm SCale', 6.0, 10]
    gsa0 = ['Greatwyrm SAliva', 4.0, 10]
    greatwyrm(test_num_players, test_cargo, gsc0, gsa0)
