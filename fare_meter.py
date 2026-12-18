MIN_FARE = 30      # covers first 1.5 km
MIN_KM = 1.5
PER_KM = 15        # after 1.5 km

def day_fare(km):
    if km <= MIN_KM:
        return MIN_FARE
    return MIN_FARE + (km - MIN_KM) * PER_KM

def is_night(hour):
    # night = 10 PM (22) to 5 AM
    return hour >= 22 or hour <= 5

def final_fare(km, hour):
    fare = day_fare(km)
    if is_night(hour):
        fare = fare * 1.5
    return round(fare)
