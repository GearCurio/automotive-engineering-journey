def kmh_to_ms(n):
    return int(n)*0.2778


def ms_to_kmh(n):
    return int(n)*3.6


def rpm_to_rads(n):
    return int(n)*0.1047


def rads_to_rpm(n):
    return int(n)*9.5481


test = int(input(""))
if not int(test):
    print("enter a number")
result = kmh_to_ms(test)
print(f"{result:.4f}")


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


print(mpg_to_l_per_100km(30))  # 7.84
print(mpg_to_l_per_100km(30, "uk"))  # 9.416
print(l_per_100km_to_mpg(8))  # 29.4
print(l_per_100km_to_mpg(8, "uk"))  # 35.31
print(kmpl_to_l_per_100km(12.5))   # 8.0
