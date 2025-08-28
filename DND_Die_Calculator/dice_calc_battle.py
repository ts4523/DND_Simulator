from DND_Stats.canyon_viper import canyon_viper
from DND_Stats.crowned_sedigan import crowned_sedigan
from DND_Stats.desert_snipe import desert_snipe
from DND_Stats.greatwyrm import greatwyrm
from DND_Stats.player_and_enemy import get_enemy
from DND_Stats.rattle_dread import rattle_dread
from DND_Stats.sedigan import sedigan
from DND_Stats.stone_talus import stone_talus
from DND_Stats.titan_scorpion import titan_scorpion


# ------------------------------------------------ MAIN
def battle(player):
    plays = player
    # get dice roll and choose corresponding enemy
    enemy = get_enemy()

    if 14 <= enemy <= 15:
        print('  You are fighting a Canyon Viper!')
        canyon_viper(plays[0], cargo)

    elif 16 <= enemy <= 18:
        print('  You are fighting a Desert Snipe Pack!')
        desert_snipe(plays[0], cargo)

    elif 19 <= enemy <= 20:
        print('  You are fighting a Rattle Dread!')
        rattle_dread(plays[0], cargo)

    elif 21 <= enemy <= 22:
        print('  You are fighting a Sedigan!')
        sedigan(plays[0], cargo)

    elif 23 <= enemy <= 25:
        print('  You are fighting a Titan Scorpion!')
        print('    Code unfinished: Continue fight with physical dice.')
        titan_scorpion(plays[0], cargo, grip=False)

    elif 26 <= enemy <= 27:
        print('  You are fighting a Stone Talus!')
        stone_talus(plays[0], cargo)

    elif 28 <= enemy <= 29:
        print('  You are fighting a Greatwyrm!')
        greatwyrm(plays[0], cargo)

    elif enemy >= 30:
        print('  You are fighting a Crowned Sedigan!')
        crowned_sedigan(plays[0], cargo)

    else:
        print('\033[1;31m  This is not a real enemy. \033[0m')


if __name__ == '__main__':
    players = [3, 10]
    cargo = []
    battle(players)
