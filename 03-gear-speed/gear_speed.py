import math


def tyre_radius_m(code):
    if len(code.split("/")) != 2:
        raise ValueError(f"Invalid tyre code:{code!r}")
    width, part = code.split("/")
    if len(part.split("R")) != 2:
        raise ValueError(f"Invalid tyre code:{code!r}")
    part_1, part_2 = part.split("R")
    if not (width.isdigit() and part_1.isdigit() and part_2.isdigit()):
        raise ValueError(f"Invalid tyre code:{code!r}")
    if int(width) <= 0 or int(part_1) <= 0 or int(part_2) <= 0:
        raise ValueError(f"Invalid tyre code:{code!r}")
    height = int(width)*int(part_1)/100
    rim_diameter = int(part_2)*25.4
    loaded_radius = height + (rim_diameter/2)

    return loaded_radius/1000


def speed_kmh(rpm, gear_ratio_, final_drive_, radius_m):
    if rpm < 0 or gear_ratio_ <= 0 or final_drive_ <= 0 or radius_m <= 0:
        raise ValueError(
            f"Invalid input values: rpm={rpm}, gear_ratio={gear_ratio_}, final_drive={final_drive_}, radius_m={radius_m}")
    wheel_rpm = rpm / (gear_ratio_ * final_drive_)
    angular_velocity = wheel_rpm * (2 * math.pi / 60)
    linear_velocity = angular_velocity * radius_m
    speed = linear_velocity * 3.6
    return speed


def rpm_at_speed(speed_in_kmh, gear_ratio_, final_drive_, radius_m):
    if speed_in_kmh < 0 or gear_ratio_ <= 0 or final_drive_ <= 0 or radius_m <= 0:
        raise ValueError(
            f"Invalid input values: rpm={speed_in_kmh}, gear_ratio={gear_ratio_}, final_drive={final_drive_}, radius_m={radius_m}")
    speed_in_ms = speed_in_kmh/3.6
    angular_velocity = speed_in_ms/radius_m
    wheel_rpm = angular_velocity*(60/(2*math.pi))
    rpm = wheel_rpm*gear_ratio_*final_drive_
    return rpm


def real_speed_when_speedo_reads(indicated_kmh, stock_code, fitted_code):
    stock_radius = tyre_radius_m(stock_code)
    fitted_radius = tyre_radius_m(fitted_code)
    radius_ratio = fitted_radius / stock_radius
    real_speed = indicated_kmh * radius_ratio
    return real_speed


gear_ratio = [3.58, 2.04, 1.33, 1.00, 0.80]
final_drive = 3.9
tyre_radius = tyre_radius_m("205/55R16")
print("GEARBOX SPEED_KM/H TABLE")
print("-" * 45)

print(f"{'Gear':<10}{'Ratio':<10}{'3000 RPM':<10}{'6000 RPM':<10}")
print("-" * 45)
for number, ratio in enumerate(gear_ratio, start=1):
    speed_kmh_3000 = speed_kmh(3000, ratio, final_drive, tyre_radius)
    speed_kmh_6000 = speed_kmh(6000, ratio, final_drive, tyre_radius)
    print(f"{number:<10.2f}{ratio:<10}{speed_kmh_3000:<10.2f}{speed_kmh_6000:<10.2f}")


if __name__ == "__main__":
    radius = tyre_radius_m("205/55R16")
    test_speed = speed_kmh(3000, 0.8, 3.9, radius)
    print(radius)
    print(speed_kmh(3000, 1.0, 3.9, radius))
    print(test_speed)
    print(rpm_at_speed(100, 0.8, 3.9, radius))
    print(rpm_at_speed(test_speed, 0.8, 3.9, radius))
    print(real_speed_when_speedo_reads(100, "205/55R16", "215/60R16"))
