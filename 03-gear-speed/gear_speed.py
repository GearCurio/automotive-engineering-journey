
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


if __name__ == "__main__":
    pass
