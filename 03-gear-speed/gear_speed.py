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


def speed_kmh(rpm, gear_ratio, final_drive, radius_m):
    if rpm < 0 or gear_ratio <= 0 or final_drive <= 0 or radius_m <= 0:
        raise ValueError(
            f"Invalid input values: rpm={rpm}, gear_ratio={gear_ratio}, final_drive={final_drive}, radius_m={radius_m}")
    wheel_rpm = rpm / (gear_ratio * final_drive)
    angular_velocity = wheel_rpm * (2 * math.pi / 60)
    linear_velocity = angular_velocity * radius_m
    speed = linear_velocity * 3.6
    return speed


def rpm_at_speed(speed_in_kmh, gear_ratio, final_drive, radius_m):
    if speed_in_kmh < 0 or gear_ratio <= 0 or final_drive <= 0 or radius_m <= 0:
        raise ValueError(
            f"Invalid input values: rpm={speed_in_kmh}, gear_ratio={gear_ratio}, final_drive={final_drive}, radius_m={radius_m}")
    speed_in_ms = speed_in_kmh/3.6
    Angular_velocity = speed_in_ms/radius_m
    wheel_Rpm = Angular_velocity*(60/(2*math.pi))
    rpm = wheel_Rpm*gear_ratio*final_drive
    return rpm


if __name__ == "__main__":
    radius = tyre_radius_m("205/55R16")
    test_speed = speed_kmh(3000, 0.8, 3.9, radius)
    print(radius)
    print(speed_kmh(3000, 1.0, 3.9, radius))
    print(test_speed)
    print(rpm_at_speed(100, 0.8, 3.9, radius))
    print(rpm_at_speed(test_speed, 0.8, 3.9, radius))
