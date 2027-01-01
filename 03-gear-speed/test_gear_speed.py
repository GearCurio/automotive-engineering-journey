import pytest
from gear_speed import (
    tyre_radius_m,
    speed_kmh,
    rpm_at_speed,
    real_speed_when_speedo_reads
)
radius = tyre_radius_m("205/55R16")


def test_tyre_radius_m():
    assert tyre_radius_m("205/55R16") == pytest.approx(0.31595)


@pytest.mark.parametrize("code", ["abc", "205-55-16", "0/55R16", ""])
def test_tyre_radius_m_bad_input(code):
    with pytest.raises(ValueError):
        tyre_radius_m(code)


def test_speed_kmh():
    assert speed_kmh(3000, 1.0, 3.9, radius) == pytest.approx(
        91.6233, abs=0.001)


@pytest.mark.parametrize("rpm, gear_ratio_, final_drive_, radius_m", [
    (-1,   1.0, 3.9, 0.3),
    (3000, 0,   3.9, 0.3),
    (3000, 1.0, 0,   0.3),
    (3000, 1.0, 3.9, 0)])
def test_speed_kmh_bad_input(rpm, gear_ratio_, final_drive_, radius_m):
    with pytest.raises(ValueError):
        speed_kmh(rpm, gear_ratio_, final_drive_, radius_m)


def test_rpm_at_speed():
    assert rpm_at_speed(100, 0.8, 3.9, radius) == pytest.approx(
        2619.42, abs=0.001)


@pytest.mark.parametrize("speed_in_kmh, gear_ratio_, final_drive_, radius_m", [
    (-1,   1.0, 3.9, 0.3),
    (100,  0,   3.9, 0.3),
    (100,  1.0, 0,   0.3),
    (100,  1.0, 3.9, 0),
])
def test_rpm_at_speed_bad_input(speed_in_kmh, gear_ratio_, final_drive_, radius_m):
    with pytest.raises(ValueError):
        rpm_at_speed(speed_in_kmh, gear_ratio_, final_drive_, radius_m)


def test_real_speed_when_speedo_reads():
    assert real_speed_when_speedo_reads(
        100, "205/55R16", "215/60R16") == pytest.approx(105.1432, abs=0.001)


@pytest.mark.parametrize("indicated_speed, stock_code, fitted_code", [
    (-1, "205/55R16", "215/60R16"),
    (100, "abc", "215/60R16"),
    (100, "205/55R16", "abc"),
])
def test_real_speed_when_speedo_reads_bad_input(indicated_speed, stock_code, fitted_code):
    with pytest.raises(ValueError):
        real_speed_when_speedo_reads(indicated_speed, stock_code, fitted_code)


def test_round_trip():

    speed = speed_kmh(3000, 1.0, 3.9, radius)
    calculated_rpm = rpm_at_speed(speed, 1.0, 3.9, radius)

    assert calculated_rpm == pytest.approx(3000, abs=0.001)
