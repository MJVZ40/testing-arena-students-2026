
"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""
import pytest
from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)


def test_parse_time_regular_time():
    assert parse_time("14:21") == 861
    
def test_david_macht():
    with pytest.raises(ValueError):
        parse_time("24:00")

def test_max_sein_text():
    with pytest.raises(ValueError):
        parse_time("1421")

@pytest.mark.parametrize("zahl, erwartet", [("14:21", 861),("00:5", 5),("23:59", 1439)])
def test_parse_time_regular_time(zahl, erwartet):
    assert parse_time(zahl) == erwartet 

@pytest.mark.parametrize("erwartet", [("24:00"),("23:60"),("-1:00")])
def test_parse_time_regular_time_parametrize_valueerror(erwartet):
    with pytest.raises(ValueError):
            parse_time(erwartet)

#----------------------------------------------------------------------------

def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)

def test_parse_measurement_regular_line_space():
    assert parse_measurement(" Köln ; 14:21 ; 21.7 ") == ("Köln", 861, 21.7)

def test_parse_measurement_regular_line_true():
    result = parse_measurement("Köln;14:21;21.7")
    assert isinstance(result[2], float)

def test_parse_measurement_regular_line_LEN():
    result = parse_measurement("Köln;14:21;21.7")
    assert len(result)==3

def test_parse_measurement_raiseerror():
    with pytest.raises(ValueError):
        parse_measurement((123))

def test_parse_measurement_raiseerror_1():
    with pytest.raises(ValueError):
        parse_measurement(("Köln;14:21"))


def test_parse_measurement_raiseerror_2():
    with pytest.raises(ValueError):
        parse_measurement(("Köln;14:21;MLEM"))


@pytest.mark.parametrize("zahl, erwartet", [(("Köln;14:21;21.7"),("Köln", 861, 21.7)),(("Düsseldorf;23:59;33.7"),("Düsseldorf", 1439, 33.7))])
def tets_parse_measurement_parametrize(zahl,erwartet):
    assert parse_measurement(zahl) == erwartet 

#-------------------------------------------------------------------------------------

def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5)
    ]

    def test_filterbt_raiseerror():
        with pytest.raises(ValueError):
            measurements = [
                ("Köln", 600, 600),
                ("Düsseldorf", 720, 18.5),
                ("Bonn", 900, 25.0),
            ]
            filter_by_temperature()



def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
    ]
    assert average_temperature(measurements, "Köln") == 15.0


def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)

def test_hottest_measurement_with_unique_maximum1():
    measurements = [
        ("Düsseldorf", 720, 25.0)
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)

def test_hottest_measurement_with_unique_maximum2():
    measurements = [
        ("Köln", 600, 25.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 25.0),
    ]

    assert hottest_measurement(measurements) == ("Köln", 600, 25.0)

def test_hottest_measurement_with_unique_maximum3():
    measurements = [
        ("Köln", 600, 25.0),
        ("Düsseldorf", 600, 25.0),
        ("Bonn", 600, 25.0),
    ]

    assert hottest_measurement(measurements) == ("Köln", 600, 25.0)
