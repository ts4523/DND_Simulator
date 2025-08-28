import random

import pandas as pd
from tabulate import tabulate
# from DND_Die_Calculator.dice_main import build_table


def compare_price(gold, price):
    if (gold - price) < 0:
        print("\033[1;31m  You don't have enough money to buy this.\033[0m")
        buys = False
    else:
        buys = True

    return buys


def build_table(ru, u, s, lu, ri, i, g, c, rlt, lt,
                csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf):
    mon = [csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf]
    met = [ru, u, s, lu, ri, i, g, c, rlt, lt]
    cargo_mon = pd.DataFrame(data=mon, columns=['Monster Part', 'GP', 'Qt'])
    cargo_met = pd.DataFrame(data=met, columns=['Metal', 'GP', 'Qt'])

    cargo = pd.concat([cargo_mon, cargo_met], axis=1)
    print(cargo)
    print()


def buy(gold, bonus, convoy, convoy_point,
        head3, sm, la, ar, ha, ca, lc, mi, lm, ba, lb, speed):

    col1 = []  # item name
    col2 = []  # convoy points
    col2_total = 0
    col3 = []  # hunt points
    col3_total = 0
    col4 = []  # hunt actions
    col4_total = 0
    print("\033[1;34m    Here is the Speeder Catalog:\033[0m\n")
    print(speed)
    print()

    if convoy is None:
        convoy = []
    while gold > 0:
        print(f"\033[1;34m  Balance: {gold}gp\033[0m")
        pick = input("What would you like to buy?: ")
        if pick == 'Tim' and bonus is True:
            print("\033[1;34m    Well, I can't give you that. How about instead I give you 200 bonus gold?\033[0m\n")
            gold += 200
            bonus = False
        elif pick == 'small':
            if compare_price(gold, 15):
                print("\033[1;34m  You have bought a Small Speeder.\033[0m\n")
                gold -= 15
                convoy.append(sm)
                col1.append('Small Speeder')
                col2.append(1)
                col2_total += 1
                col3.append(0)
                col4.append(0)
        elif pick == 'large':
            if compare_price(gold, 25):
                print("\033[1;34m  You have bought a Large Speeder.\033[0m\n")
                gold -= 25
                convoy.append(la)
                col1.append('Large Speeder')
                col2.append(2)
                col2_total += 2
                col3.append(0)
                col4.append(0)
        elif pick == 'armored':
            if compare_price(gold, 45):
                print("\033[1;34m  You have bought an Armored Speeder.\033[0m\n")
                gold -= 45
                convoy.append(ar)
                col1.append('Armored Speeder')
                col2.append(3)
                col2_total += 3
                col3.append(0)
                col4.append(0)
        elif pick == 'heavy armored':
            if compare_price(gold, 80):
                print("\033[1;34m  You have bought a Heavy Armored Speeder.\033[0m\n")
                gold -= 80
                convoy.append(ha)
                col1.append('Heavy Armored Speeder')
                col2.append(4)
                col2_total += 4
                col3.append(0)
                col4.append(0)
        elif pick == 'cargo':
            if compare_price(gold, 100):
                print("\033[1;34m  You have bought a Cargo Speeder.\033[0m\n")
                gold -= 100
                convoy.append(ca)
                col1.append('Cargo Speeder')
                col2.append(2)
                col2_total += 2
                col3.append(0)
                col4.append(1)
                col4_total += 1
        elif pick == 'large cargo':
            if compare_price(gold, 500):
                print("\033[1;34m  You have bought a Large Cargo Speeder.\033[0m\n")
                gold -= 500
                convoy.append(lc)
                col1.append('Large Cargo Speeder')
                col2.append(5)
                col2_total += 5
                col3.append(0)
                col4.append(2)
                col4_total += 2
        elif pick == 'mining':
            if compare_price(gold, 45):
                print("\033[1;34m  You have bought a Mining Rig.\033[0m\n")
                gold -= 45
                convoy.append(mi)
                col1.append('Mining Rig')
                col2.append(2)
                col2_total += 2
                col3.append(-1)
                col3_total -= 1
                col4.append(0)
        elif pick == 'large mining':
            if compare_price(gold, 90):
                print("\033[1;34m  You have bought a Large Mining Rig.\033[0m\n")
                gold -= 90
                convoy.append(lm)
                col1.append('Large Mining Rig')
                col2.append(5)
                col2_total += 5
                col3.append(-2)
                col3_total -= 2
                col4.append(0)
        elif pick == 'battle':
            if compare_price(gold, 30):
                print("\033[1;34m  You have bought a Battle Rig.\033[0m\n")
                gold -= 30
                convoy.append(ba)
                col1.append('Battle rig')
                col2.append(1)
                col2_total += 1
                col3.append(1)
                col3_total += 1
                col4.append(0)
        elif pick == 'large battle':
            if compare_price(gold, 60):
                print("\033[1;34m  You have bought a Large Battle Rig.\033[0m\n")
                gold -= 60
                convoy.append(lb)
                col1.append('Large Battle Rig')
                col2.append(3)
                col2_total += 3
                col3.append(2)
                col3_total += 2
                col4.append(0)
        elif pick == 'quit':
            col1.append('Total')
            col2.append(col2_total)
            col3.append(col3_total)
            col4.append(col4_total)
            print("\033[1;34m  Purchase finished.\033[0m\n")
            break
        else:
            print("\033[1;31m  That is not a valid input.\033[0m\n")

    convoy = tabulate(convoy, headers=head3)
    print("\033[1;34m    Here are your current convoy stats:\033[0m\n")
    convoy_sorted = pd.DataFrame({'Item': col1, 'Convoy Point': col2, 'Hunt Point': col3, 'Hunt Action': col4})
    convoy_sorted = convoy_sorted.sort_values(by=["Item"])
    convoy_point += col2_total

    print(convoy_sorted)
    return gold, bonus, convoy_sorted, convoy_point


def sell_item(item, g, mod_cargo_add):
    item_name = item[0]
    if mod_cargo_add > item[2]:
        print("\033[1;31m    You do not have that many to sell.\033[0m")
        profit = 0
        mod_cargo_add = 0
        return item, profit, item_name, mod_cargo_add
    else:
        item[2] -= mod_cargo_add
        profit = int(item[1] * mod_cargo_add)
        g[2] += profit
        return item, profit, item_name, mod_cargo_add


def vendor(mod_cargo, mod_cargo_add,
           ru, u, s, lu, ri, i, g, c, rlt, lt,
           csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf):

    item_name = "nothing"
    profit = 0
    if mod_cargo == 'csh':
        csh, profit, item_name, mod_cargo_add = sell_item(csh, g, mod_cargo_add)
    elif mod_cargo == 'csb':
        csb, profit, item_name, mod_cargo_add = sell_item(csb, g, mod_cargo_add)
    elif mod_cargo == 'csc':
        csc, profit, item_name, mod_cargo_add = sell_item(csc, g, mod_cargo_add)
    elif mod_cargo == 'css':
        css, profit, item_name, mod_cargo_add = sell_item(css, g, mod_cargo_add)
    elif mod_cargo == 'csv':
        csv, profit, item_name, mod_cargo_add = sell_item(csv, g, mod_cargo_add)
    elif mod_cargo == 'gsc':
        gsc, profit, item_name, mod_cargo_add = sell_item(gsc, g, mod_cargo_add)
    elif mod_cargo == 'gsa':
        gsa, profit, item_name, mod_cargo_add = sell_item(gsa, g, mod_cargo_add)
    elif mod_cargo == 'tsb':
        tsb, profit, item_name, mod_cargo_add = sell_item(tsb, g, mod_cargo_add)
    elif mod_cargo == 'tsc':
        tsc, profit, item_name, mod_cargo_add = sell_item(tsc, g, mod_cargo_add)
    elif mod_cargo == 'tsa':
        tsa, profit, item_name, mod_cargo_add = sell_item(tsa, g, mod_cargo_add)
    elif mod_cargo == 'tsv':
        tsv, profit, item_name, mod_cargo_add = sell_item(tsv, g, mod_cargo_add)
    elif mod_cargo == 'sdh':
        sdh, profit, item_name, mod_cargo_add = sell_item(sdh, g, mod_cargo_add)
    elif mod_cargo == 'sdc':
        sdc, profit, item_name, mod_cargo_add = sell_item(sdc, g, mod_cargo_add)
    elif mod_cargo == 'sds':
        sds, profit, item_name, mod_cargo_add = sell_item(sds, g, mod_cargo_add)
    elif mod_cargo == 'rds':
        rds, profit, item_name, mod_cargo_add = sell_item(rds, g, mod_cargo_add)
    elif mod_cargo == 'dsc':
        dsc, profit, item_name, mod_cargo_add = sell_item(dsc, g, mod_cargo_add)
    elif mod_cargo == 'cvv':
        cvv, profit, item_name, mod_cargo_add = sell_item(cvv, g, mod_cargo_add)
    elif mod_cargo == 'cvf':
        cvf, profit, item_name, mod_cargo_add = sell_item(cvf, g, mod_cargo_add)
    elif mod_cargo == 'ru':
        ru, profit, item_name, mod_cargo_add = sell_item(ru, g, mod_cargo_add)
    elif mod_cargo == 'u':
        u, profit, item_name, mod_cargo_add = sell_item(u, g, mod_cargo_add)
    elif mod_cargo == 's':
        s, profit, item_name, mod_cargo_add = sell_item(s, g, mod_cargo_add)
    elif mod_cargo == 'lu':
        lu, profit, item_name, mod_cargo_add = sell_item(lu, g, mod_cargo_add)
    elif mod_cargo == 'ri':
        ri, profit, item_name, mod_cargo_add = sell_item(ri, g, mod_cargo_add)
    elif mod_cargo == 'i':
        i, profit, item_name, mod_cargo_add = sell_item(i, g, mod_cargo_add)
    elif mod_cargo == 'g':
        print("\033[1;34m    Selling gold for gold is pointless. Pick something else.\033[0m")
    elif mod_cargo == 'c':
        c, profit, item_name, mod_cargo_add = sell_item(c, g, mod_cargo_add)
    elif mod_cargo == 'rlt':
        rlt, profit, item_name, mod_cargo_add = sell_item(rlt, g, mod_cargo_add)
    elif mod_cargo == 'lt':
        lt, profit, item_name, mod_cargo_add = sell_item(lt, g, mod_cargo_add)
    else:
        print("\033[1;31m  That does not correspond to an item.\033[0m")

    return item_name, profit, mod_cargo_add


def sell(gold, ru, u, s, lu, ri, i, g, c, rlt, lt,
         csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf):
    print("\033[1;34m  You have entered the vendor. Here is your current Inventory:\033[0m\n")
    build_table(ru, u, s, lu, ri, i, g, c, rlt, lt,
                csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf)
    while True:
        mod_cargo = input("What item are you selling (enter capitalised letters of item name): ")
        if mod_cargo == 'quit':
            print("\033[1;34m  You have exited the vendor and returned to the market.\033[0m\n")
            break
        mod_cargo_add = int(input("How many are you selling?: "))
        name, gold, mod_cargo_add = vendor(mod_cargo, mod_cargo_add,
                                           ru, u, s, lu, ri, i, g, c, rlt, lt,
                                           csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf)
        print(f"\033[1;34m    You have sold {mod_cargo_add} {name} for {gold} gold.\033[0m\n")

    print("\033[1;34m    Here is your new Inventory:\033[0m\n")
    build_table(ru, u, s, lu, ri, i, g, c, rlt, lt,
                csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf)
    return gold


def market(gold, bonus, convoy, convoy_point,
           head3, sm, la, ar, ha, ca, lc, mi, lm, ba, lb, speed,
           ru, u, s, lu, ri, i, g, c, rlt, lt,
           csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf):
    print("\033[1;34m  You have accessed the market.\033[0m")
    while True:
        action = input("\nDo you want to buy or sell?: ")
        if action == 'buy':
            gold, bonus, convoy, convoy_point = buy(gold, bonus, convoy, convoy_point,
                                      head3, sm, la, ar, ha, ca, lc, mi, lm, ba, lb, speed)
        elif action == 'sell':
            gold = sell(gold, ru, u, s, lu, ri, i, g, c, rlt, lt,
                        csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf)
        elif action == 'quit':
            print("\033[1;34m  You have exited the market.\033[0m")
            break

    return gold, bonus, convoy


if __name__ == '__main__':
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
    #                           [0  , 1 , 2 , 3 , 4  , 5 , 6 , 7 , 8  , 9  ]
    speed = tabulate([sm, la, ar, ha, ca, lc, mi, lm, ba, lb], headers=head2)

    # tuples of all metals, price, and quantity
    ru = ['Refined Unobtainium', 12.0, 10]
    u = ['Unobtainium', 8.0, 20]
    s = ['Shika', 6.0, 20]
    lu = ['LUmosite', 4.0, 20]
    ri = ['Refined Iron', 2.0, 50]
    i = ['Iron', 1.0, 50]
    g = ['Gold', 1.0, 450]
    c = ['Copper', 0.1, 1000]
    rlt = ['Rare Lost Tech', 'DC*5', 10]
    lt = ['Lost Tech', 'DC', 20]

    # tuples of all monsters parts, prices, and quantity
    csh = ['Crowned Sedigan Horn', 10.0, 10]
    csb = ['Crowned Sedigan Barb', 8.0, 10]
    csc = ['Crowned Sedigan Claw', 6.0, 20]
    css = ['Crowned Sedigan Scale', 4.0, 20]
    csv = ['Crowned Sedigan Venom', 8.0, 10]
    gsc = ['Greatwyrm SCale', 6.0, 10]
    gsa = ['Greatwyrm SAliva', 4.0, 10]
    tsb = ['Titan Scorpion Barb', 6.0, 10]
    tsc = ['Titan Scorpion Claw', 6.0, 10]
    tsa = ['Titan Scorpion Armor', 4.0, 20]
    tsv = ['Titan Scorpion Venom', 2.0, 20]
    sdh = ['SeDigan Horn', 6.0, 50]
    sdc = ['SeDigan Claw', 4.0, 50]
    sds = ['SeDigan Scale', 2.0, 60]
    rds = ['Rattle Dread Spine', 1.0, 200]
    dsc = ['Desert Snipe Claw', 0.5, 30]
    cvv = ['Canyon Viper Venom', 1.0, 20]
    cvf = ['Canyon Viper Fangs', 0.5, 40]

    # buy()
    # sell()
    gold = 200
    bonus = True
    convoy = []
    market(gold, bonus, convoy,
           head3, sm, la, ar, ha, ca, lc, mi, lm, ba, lb, speed,
           ru, u, s, lu, ri, i, g, c, rlt, lt,
           csh, csb, csc, css, csv, gsc, gsa, tsb, tsc, tsa, tsv, sdh, sdc, sds, rds, dsc, cvv, cvf)

