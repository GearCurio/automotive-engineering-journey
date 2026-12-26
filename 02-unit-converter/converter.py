import math


def self_test():
    tolerance = 0.001
    assert abs(kmh_to_ms(100) - 27.77777778) < tolerance
    assert abs(ms_to_kmh(25) - 90.0) < tolerance
    assert abs(rpm_to_rads(3000) - 314.1592653589793) < tolerance
    assert abs(rads_to_rpm(314.1592653589793) - 3000.0) < tolerance
    assert abs(mpg_to_l_per_100km(30) - 7.84) < tolerance
    assert abs(mpg_to_l_per_100km(30, "uk") - 9.416) < tolerance
    assert abs(l_per_100km_to_mpg(8) - 29.401823) < tolerance
    assert abs(l_per_100km_to_mpg(8, "uk") - 35.31) < tolerance
    assert abs(kmpl_to_l_per_100km(12.5) - 8.0) < tolerance
    assert abs(hp_to_kw(200) - 149.139974) < tolerance
    assert abs(hp_to_kw(200, "metric") - 147.09975) < tolerance
    assert abs(nm_to_lbft(250) - 184.39053725) < tolerance


def kmh_to_ms(n):
    return float(n)*0.2777777778


def ms_to_kmh(n):
    return float(n)*3.6


def rpm_to_rads(n):
    return n * 2 * math.pi / 60


def rads_to_rpm(n):
    return n * 60 / (2 * math.pi)


L_per_G_US = float(3.785411784)
L_per_G_UK = float(4.54609)
km_per_mile = float(1.609344)
const_US = (L_per_G_US*100)/km_per_mile
const_UK = (L_per_G_UK*100)/km_per_mile


def mpg_to_l_per_100km(n, gallon="us"):
    gallon = gallon.lower()
    if gallon == "us":
        return const_US/n
    elif gallon == "uk":
        return const_UK/n
    else:
        print("enter gallon")


def l_per_100km_to_mpg(n, gallon="us"):

    gallon = gallon.lower()
    if gallon == "us":
        return const_US/n
    elif gallon == "uk":
        return const_UK/n
    else:
        print("enter gallon")


def kmpl_to_l_per_100km(n):
    return 100/n


def hp_to_kw(hp, kind="mechanical"):
    kind = kind.lower()
    if kind == "mechanical":
        return hp*0.74569987
    elif kind == "metric":
        return hp*0.73549875
    else:
        print("enter kind")


def nm_to_lbft(nm):
    return nm*0.737562149


self_test()

while True:
    print("1. km/h - m/s")
    print("2. m/s - km/h")
    print("3. rpm - rad/s")
    print("4. rad/s - rpm")
    print("5. mpg - l/100km")
    print("6. l/100km - mpg")
    print("7. kmpl - l/100km")
    print("8. hp - kw")
    print("9. nm - lbft")
    print("q. Quit")
    choice = input("choose a number: ").strip()
    if choice == "q":
        break
    if choice not in ['1', '2', '3', '4', '5', '6', '7', '8', '9']:
        print("unknown choice, try again")
        continue
    value = float(input("enter a number: "))
    if choice == "1":
        print(kmh_to_ms(value))
    elif choice == "2":
        print(ms_to_kmh(value))
    elif choice == "3":
        print(rpm_to_rads(value))
    elif choice == "4":
        print(rads_to_rpm(value))
    elif choice == "5":
        print(mpg_to_l_per_100km(value))
    elif choice == "6":
        print(l_per_100km_to_mpg(value))
    elif choice == "7":
        print(kmpl_to_l_per_100km(value))
    elif choice == "8":
        print(hp_to_kw(value))
    elif choice == "9":
        print(nm_to_lbft(value))
    else:
        print("invalid input")
