# movie_booking.py

def book_seat(booked_seats, seat_number, total_seats):
    if seat_number < 1 or seat_number > total_seats:
        print("Invalid seat number.")
    elif seat_number in booked_seats:
        print("Seat already booked.")
    else:
        booked_seats.append(seat_number)
    return booked_seats


def cancel_seat(booked_seats, seat_number):
    if seat_number in booked_seats:
        booked_seats.remove(seat_number)
    else:
        print("Seat not booked.")
    return booked_seats


def available_seats(total_seats, booked_seats):
    seats = []
    for i in range(1, total_seats + 1):
        if i not in booked_seats:
            seats.append(i)
    return seats


total_seats = 10
booked_seats = [2, 5, 7]

booked_seats = book_seat(booked_seats, 3, total_seats)
booked_seats = cancel_seat(booked_seats, 5)

print("Available seats:", available_seats(total_seats, booked_seats))