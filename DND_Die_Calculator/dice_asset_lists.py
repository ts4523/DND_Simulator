import pandas as pd
from tabulate import tabulate


def get_assets():
    head1 = ['Metal', 'Price', 'Monster', 'Price']
    head2 = ['Item', 'Price']

    # list of all speeders available for purchase
    ss = ('Small Speeder', '+1 Convoy Point', 15)
    sl = ('Large Speeder', '+2 Convoy Point', 25)
    sa = ('Armored Speeder', '+3 Convoy Point', 45)
    sha = ('Heavy Armored Speeder', '+4 Convoy Point', 80)
    sc = ('Cargo Speeder', '+2 Convoy Point, +1 Hunt', 100)
    slc = ('Large Cargo Speeder', '+5 Convoy Point, +2 Hunt', 500)
    rm = ('Mining Rig', '+2 Convoy Point, -1 Hunt Point', 45)
    rlm = ('Large Mining Rig', '+5 Convoy Point, -2 Hunt Point', 90)
    rb = ('Battle Rig', '+1 Convoy Point, +1 Hunt Point', 30)
    rlb = ('Large Battle Rig', '+3 Convoy Point, +2 Hunt Point', 60)
    #                           [0  , 1 , 2 , 3 , 4  , 5 , 6 , 7 , 8  , 9  ]
    speeders = tabulate([ss, sl, sa, sha, sc, slc, rm, rlm, rb, rlb], headers=head2)

    # # dictionary of all metals
    metals = {'Refined Unobtainium': 0,
              'Unobtainium': 0,
              'Shika': 0,
              'Lumosite': 0,
              'Refined Iron': 0,
              'Iron': 0,
              'Gold': 450,
              'Copper': 0,
              'Rare Lost Tech': 0,
              'Lost Tech': 0}

    # rub = ['Refined Unobtainium', 0]
    # ub = ['Unobtainium', 0]
    # sk = ['Shika', 0]
    # lm = ['Lumosite', 0]
    # rfe = ['Refined Iron', 0]
    # fe = ['Iron', 0]
    # au = ['Gold', 450]
    # cu = ['Copper', 0]
    # rlt = ['Rare Lost Tech', 0]
    # lt = ['Lost Tech', 0]
    #
    # #                            [0  , 1 , 2 , 3 , 4  , 5 , 6 , 7 , 8  , 9 ]
    # metals = tabulate([rub, ub, sk, lm, rfe, fe, au, cu, rlt, lt], headers=head2)

    # list of all monsters parts
    monsters = {'Crowned Sedigan Horn': 0,
                'Crowned Sedigan Barb': 0,
                'Crowned Sedigan Claw': 0,
                'Crowned Sedigan Scale': 0,
                'Crowned Sedigan Venom': 0,
                'Greatwyrm SCale': 0,
                'Greatwyrm SAliva': 0,
                'Titan Scorpion Barb': 0,
                'Titan Scorpion Claw': 0,
                'Titan Scorpion Armor': 0,
                'Titan Scorpion Venom': 0,
                'SeDigan horn': 0,
                'SeDigan Claw': 0,
                'SeDigan Scale': 0,
                'Rattle Dread Spine': 0,
                'SNipe Claw': 0,
                'Canyon Viper Venom': 0,
                'Canyon Viper Fangs': 0}

    # csh = ['Crowned Sedigan Horn', 0]
    # csb = ['Crowned Sedigan Barb', 0]
    # csc = ['Crowned Sedigan Claw', 0]
    # css = ['Crowned Sedigan Scale', 0]
    # csv = ['Crowned Sedigan Venom', 0]
    # gsc = ['Greatwyrm SCale', 0]
    # gsa = ['Greatwyrm SAliva', 0]
    # tsb = ['Titan Scorpion Barb', 0]
    # tsc = ['Titan Scorpion Claw', 0]
    # tsa = ['Titan Scorpion Armor', 0]
    # tsv = ['Titan Scorpion Venom', 0]
    # sdh = ['SeDigan horn', 0]
    # sdc = ['SeDigan Claw', 0]
    # sds = ['SeDigan Scale', 0]
    # rds = ['Rattle Dread Spine', 0]
    # snc = ['SNipe Claw', 0]
    # cvv = ['Canyon Viper Venom', 0]
    # cvf = ['Canyon Viper Fangs', 0]
    #
    # #                             [0  , 1  , 2  , 3  , 4  , 5  , 6  , 7  , 8  ,
    # monsters = tabulate([csh, csb, csc, css, csv, gsc, gsa, tsb, tsc,
    #                      # 9, 10 , 11 , 12 , 13 , 14 , 15 , 16 , 17 ]
    #                      tsa, tsv, sdh, sdc, sds, rds, snc, cvv, cvf],
    #                     headers=head2)
    # cargo = tabulate([metals, monsters], headers=head1)
    # cargo = metals + monsters

    # print(tabulate([au, fe, cu, ub], headers=heads))
    print(metals)
    print()
    print(monsters)
    print()
    # print(cargo)

    cargo01 = {'Monsters', [1, 2, 3]}
    cargo02 = {'Metals', ['A', 'B', 'C']}
    cargo03 = pd.concat([cargo01, cargo02])
    print(cargo01)
    print(cargo02)
    print(cargo03)

    # return cargo, metals, monsters, speeders
