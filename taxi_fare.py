# taxi_fare.py

BASE_FARE = 50
RATE_PER_KM = 10


def calculate_fare(distance):
    return BASE_FARE + (RATE_PER_KM * distance)


trips = [5, 10, 3]

total = 0

for i in range(len(trips)):
    fare = calculate_fare(trips[i])
    total += fare
    print("Trip", i + 1, ":", "$" + str(fare))

print("Total Fare:", "$" + str(total))