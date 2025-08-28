from tabulate import tabulate
from dice_market import market, build_table
from dice_calc_battle import battle
from dice_calc_v1_1 import roll
from dice_calc_assess_threat import assess_threat
from dice_calc_hunt import hunt


def prologue():
    print("\033[1;34m    Welcome, brave adventurers!\n"
          "    You are about to embark on an epic quest filled with great danger and wondrous riches.\n"
          "    Before we begin, I must know a few things about you.\033[0m\n")

    team_lvl = 0
    while True:
        count = input("How many are in your party?: ")
        if count.isdigit():
            count = int(count)
            break
        print("  I need you to enter a number.")

    print("\033[1;34m    Excellent.\n"
          "    Now I must know each player's level.\033[0m")
    counter = count
    while counter > 0:
        while True:
            lvl = input(f"What level is Player {counter}?: ")
            if lvl.isdigit():
                lvl = int(lvl)
                team_lvl += lvl
                counter -= 1
                break
            print("\033[1;31m  I need you to enter a number.\033[0m\n")

    team_lvl //= count
    print("\033[1;34m    Marvelous.\n"
          "    With this knowledge, I will craft the perfect experience for you young adventurers."
          "    May the dice roll in your favor.\n")
    input("    Let the games begin!\033[0m\n")

    team_stats = [count, team_lvl]
    return team_stats


def get_assess(convoy):
    while True:
        count = input("How far are you travelling?: ")
        if count.isdigit():
            count = int(count)
            count //= 100
            break
        print("\033[1;31m  I need you to enter a number of miles.\033[0m")

    ask = input("Ready to run? (yes/quit): ")
    if ask == 'yes':
        while count > 0:
            convoy = assess_threat(convoy)
            count -= 1
    elif ask == 'quit':
        print("\033[1;34m  You have quit the run.\033[0m")
    else:
        print("\033[1;31m  I did not recognize this prompt so I am cancelling the run.\033[0m")


def main():
    # all assets used in the game:
    # head1 = ['Monster', 'GP', 'Qt', 'Metal', 'GP', 'Qt']
    # head2 = ['Item', 'Price']
    head3 = ['Item', 'Effect', 'Price(gp)']

    # list of all speeders available for purchase
    sm = ('SMall speeder', '+1 Convoy Point', 15)
    la = ('LArge speeder', '+2 Convoy Point', 25)
    ar = ('ARmored speeder', '+3 Convoy Point', 45)
    ha = ('Heavy Armored speeder', '+4 Convoy Point', 80)
    ca = ('CArgo speeder', '+2 Convoy Point, +1 Hunt', 100)
    lc = ('Large Cargo speeder', '+5 Convoy Point, +2 Hunt', 500)
    mi = ('MIning rig', '+2 Convoy Point, -1 Hunt Point', 45)
    lm = ('Large Mining rig', '+5 Convoy Point, -2 Hunt Point', 90)
    ba = ('BAttle rig', '+1 Convoy Point, +1 Hunt Point', 30)
    lb = ('Large Battle rig', '+3 Convoy Point, +2 Hunt Point', 60)
    #                           [0 , 1 , 2 , 3 , 4 , 5 , 6 , 7 , 8 , 9 ]
    speed = tabulate([sm, la, ar, ha, ca, lc, mi, lm, ba, lb], headers=head3)

    # tuples of all metals, price, and quantity
    ru = ['Refined Unobtainium', 12.0, 0]
    u = ['Unobtainium', 8.0, 0]
    s = ['Shika', 6.0, 0]
    lu = ['LUmosite', 4.0, 0]
    ri = ['Refined Iron', 2.0, 0]
    i = ['Iron', 1.0, 0]
    g = ['Gold', 1.0, 100]
    c = ['Copper', 0.1, 0]
    rlt = ['Rare Lost Tech', 'DC*5', 0]
    lt = ['Lost Tech', 'DC', 0]

    # tuples of all monsters parts, prices, and quantity
    csh = ['Crowned Sedigan Horn', 10.0, 0]
    csb = ['Crowned Sedigan Barb', 8.0, 0]
    csc = ['Crowned Sedigan Claw', 6.0, 0]
    css = ['Crowned Sedigan Scale', 4.0, 0]
    csv = ['Crowned Sedigan Venom', 8.0, 0]
    gsc = ['Greatwyrm SCale', 6.0, 0]
    gsa = ['Greatwyrm SAliva', 4.0, 0]
    tsb = ['Titan Scorpion Barb', 6.0, 0]
    tsc = ['Titan Scorpion Claw', 6.0, 0]
    tsa = ['Titan Scorpion Armor', 4.0, 0]
    tsv = ['Titan Scorpion Venom', 2.0, 0]
    sdh = ['SeDigan Horn', 6.0, 0]
    sdc = ['SeDigan Claw', 4.0, 0]
    sds = ['SeDigan Scale', 2.0, 0]
    rds = ['Rattle Dread Spine', 1.0, 0]
    dsc = ['Desert Snipe Claw', 0.5, 0]
    cvv = ['Canyon Viper Venom', 1.0, 0]
    cvf = ['Canyon Viper Fangs', 0.5, 0]

    team_stats = prologue()
    prompt, gold, bonus = 0, 0, True
    convoy = []
    convoy_point = 0
    cargo = []
    while True:
        action = input("What would you like to do?: ")
        if action == 'quit':
            print("\033[1;34m  You have successfully quit the game. Thank you for playing!\033[0m")
            break

        elif action == 'hunt':
            while True:
                count = input("How many hunts do you want to make?: ")
                if count.isdigit():
                    count = int(count)
                    break
                print("\033[1;31m  I need you to enter a number.\033[0m")

            ask = input("\nReady to hunt? (yes/quit): ")
            if ask == 'yes':
                while count > 0:
                    (cargo, ru, u, s, lu, ri, i, g, c, rlt, lt, csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa,
                     tsv, sdh, sdc, sds, rds, snc, cvv, cvf) = hunt(cargo, team_stats,
                                                                    ru, u, s, lu, ri, i, g, c, rlt, lt,
                                                                    csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa,
                                                                    tsv, sdh, sdc, sds, rds, dsc, cvv, cvf)
                    count -= 1
            elif ask == 'quit':
                print("\033[1;34m  You have quit the hunt.\033[0m\n")
            else:
                print("\033[1;31m  I did not recognize this prompt, so I am cancelling the hunt.\033[0m\n")

            print("\033[1;34m  Hunting complete. Here is your current inventory:\033[0m\n"
                  f"{cargo}\n")

        elif action == 'run':
            get_assess(convoy_point)  # in progress
            print("\033[1;34m  You have reached your destination.\033[0m\n")

        elif action == 'roll':
            roll()
            print()

        elif action == 'battle':
            battle(team_stats)  # in progress
            print()

        elif action == 'market':
            g[2], bonus, convoy, convoy_point = market(g[2], bonus, convoy, convoy_point,
                                                       head3, sm, la, ar, ha, ca, lc, mi, lm, ba, lb, speed,
                                                       ru, u, s, lu, ri, i, g, c, rlt, lt,
                                                       csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc,
                                                       sds, rds, dsc, cvv, cvf)
            print()

        elif action == 'cargo':
            build_table(ru, u, s, lu, ri, i, g, c, rlt, lt,
                        csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf)

        elif action == 'convoy':
            print(convoy)
            print()

        elif action == 'stats':
            print(f"\033[1;34m  Number of Players: {team_stats[0]}  Team Level: {team_stats[1]}\033[0m\n")

        elif action == 'help':
            print("\033[1;34m    This program can accept the following prompts:\n"
                  "     'hunt' , 'run' , 'roll' , 'battle' , 'market' , 'cargo' , 'convoy' , 'stats'\n"
                  "    Check that you are spelling the word correctly and have all letters in lowercase.\n"
                  "    If you want to quit the program, type 'quit' in the prompt.\033[0m\n")

        elif prompt == 3:
            print("\033[1;34m    This program can only accept the following prompts:\n"
                  "     'hunt' , 'run' , 'roll' , 'battle' , 'market' , 'cargo' , 'convoy' , 'stats'\n"
                  "    Check that you are spelling the word correctly and have all letters in lowercase.\n"
                  "    If you want to quit the program, type 'quit' in the prompt.\033[0m\n")
            prompt = 0

        else:
            print("\033[1;31m  That is not a valid input\033[0m\n")
            prompt += 1


if __name__ == '__main__':
    main()
