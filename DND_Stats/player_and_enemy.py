import random


def get_enemy():
    while True:
        enemy = input('What was rolled?: ')
        if enemy.isdigit():
            enemy = int(enemy)
            break
        # repeat question loop if not a number
        print('\033[1;31m  I need you to enter a number. \033[0m')

    return enemy


def grapple_attack():
    pass


def players_turn(player, armor_class, hit_point):
    print('\n\033[1;34m    It is now the Players turn.\033[0m')
    while player > 0 and hit_point > 0:
        # while it is the ground_players' turns, input atk roll
        while True:
            attack = input(f'Player {player}, what is your attack roll?: ')
            if attack.isdigit():
                attack = int(attack)
                break
            # repeat question loop if not a number
            print('\033[1;31m  I need you to enter a number. \033[0m')

        # determine if the player hits
        if attack > armor_class:
            print('\033[1;32m  You hit! \033[0m')
            hit_point, damage = enemy_damage_receive(hit_point)
            player = player - 1
        else:
            print('\033[1;31m  You missed. \033[0m\n')
            player = player - 1

    # once all ground_players have attacked, assess hp and switch to the enemy's turn
    if hit_point <= 0:
        turn = 2
    else:
        turn = 1

    return turn, hit_point


def player_grapple_break(grip, grip_play, grip_hold):
    while grip is True:
        # get player's DC roll
        while True:
            print(f'\033[1;34m  Player {grip_play} tries to escape being grappled.\033[0m')
            grip_break = input(f'What is Player {grip_play}s DC? You must roll a DC 17 to escape: ')
            if grip_break.isdigit():
                grip_break = int(grip_break)
                break
            # repeat question loop if not a number
            print('\033[1;31m  I need you to enter a number. \033[0m')

        if grip_break > grip_hold:
            print(f'\033[1;32m    Player {grip_play} broke out of the grapple. \033[0m')
            grip = False
            grip_play = 0
        else:
            print(f'\033[1;31m    Player {grip_play} failed to escape. \033[0m')
            break


def ask_player_armor(target):
    while True:
        player_armor = input(f'What is Player {target}s AC?: ')
        if player_armor.isdigit():
            player_armor = int(player_armor)
            break
        # repeat question loop if not a number
        print('\033[1;31m  I need you to enter a number. \033[0m')

    return player_armor


def player_defense(target, hit_add, dice1, kind1, add, dice2, kind2):
    # get player's AC
    player_armor = ask_player_armor(target)

    # enemy rolls to hit
    hit = random.randint(1, 20) + hit_add
    if hit < player_armor:
        print(f'\033[1;32m    Player {target} dodged the attack. \033[0m')
        damage1, damage2 = 0, 0
    else:
        print(f'\033[1;31m    Player {target} was hit. \033[0m')
        damage1, damage2 = enemy_damage_deal(dice1, kind1, add, dice2, kind2)

    return damage1, damage2


def enemy_damage_receive(hit_point):
    # get damage received
    while True:
        damage_received = input('How much damage was done?: ')
        if damage_received.isdigit():
            damage_received = int(damage_received)
            break
        # repeat question loop if not a number
        print('\033[1;31m  I need you to enter a number. \033[0m')

    hit_point = hit_point - damage_received
    print(f'\033[1;31m    Remaining HP: {hit_point} \033[0m \n')

    return hit_point, damage_received


def enemy_damage_deal(dice1, kind1, add, dice2, kind2):
    total1, total2 = 0, 0

    # roll dice 1
    while dice1 > 0:
        damage1 = random.randint(1, kind1)
        total1 = total1 + damage1
        dice1 = dice1 - 1

    # roll dice 2
    while dice2 > 0:
        damage2 = random.randint(1, kind2)
        total2 = total2 + damage2
        dice2 = dice2 - 1

    total1 = total1 + add
    return total1, total2
