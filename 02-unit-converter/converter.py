def kmh_to_ms(n):
    return int(n)*0.2778


def ms_to_kmh(n):
    return int(n)*3.6


def rpm_to_rads(n):
    return int(n)*0.1047


def rads_to_rpm(n):
    return int(n)*9.5481


test = int(input(""))
result = kmh_to_ms(test)
print(f"{result:.4f}")
