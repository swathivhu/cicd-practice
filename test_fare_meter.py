from fare_meter import final_fare

def test_short_ride_pays_minimum():
    assert final_fare(1, 14) == 30      # 1 km at 2 PM

def test_day_ride():
    assert final_fare(5.5, 14) == 90    # 5.5 km at 2 PM

def test_night_ride():
    assert final_fare(5.5, 23) == 135   # 5.5 km at 11 PM

def test_5am_is_day_again():
    assert final_fare(5.5, 5) == 90     # 5 AM = day fare
