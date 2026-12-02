import math
from datetime import datetime

# Which spot sizes each vehicle type can use, smallest first,
# so a vehicle takes the smallest spot that fits
FITS = {
    "motorcycle": ["small", "medium", "large"],
    "car": ["medium", "large"],
    "van": ["large"],
}

HOURLY_RATE = 2  # euro per hour, any part of an hour counts as a full hour


# A vehicle: its registration plate and what type it is
class Vehicle:
    def __init__(self, plate, kind):
        self.plate = plate
        self.kind = kind


# One parking space: an id, a size and whichever vehicle is in it (None if empty)
class ParkingSpot:
    def __init__(self, spot_id, size):
        self.spot_id = spot_id
        self.size = size
        self.vehicle = None

    def is_free(self):
        return self.vehicle is None


# Handed out on entry: records who parked, where and when
class Ticket:
    def __init__(self, vehicle, spot, entry_time):
        self.vehicle = vehicle
        self.spot = spot
        self.entry_time = entry_time


# The car park itself: holds the spots and the tickets for vehicles currently inside
class ParkingLot:
    def __init__(self, spots):
        self.spots = spots
        self.tickets = {}  # hash map: plate -> ticket

    # Find the smallest free spot that fits, park the vehicle and return a ticket.
    # Returns None if there is no suitable space.
    def park(self, vehicle, entry_time):
        if vehicle.plate in self.tickets:
            raise ValueError(f"{vehicle.plate} is already parked")

        for size in FITS[vehicle.kind]:
            for spot in self.spots:
                if spot.size == size and spot.is_free():
                    spot.vehicle = vehicle
                    ticket = Ticket(vehicle, spot, entry_time)
                    self.tickets[vehicle.plate] = ticket
                    return ticket
        return None

    # Free the vehicle's spot and return the fee in euro
    def leave(self, plate, exit_time):
        if plate not in self.tickets:
            raise ValueError(f"{plate} is not parked here")

        ticket = self.tickets.pop(plate)
        ticket.spot.vehicle = None

        hours = math.ceil((exit_time - ticket.entry_time).total_seconds() / 3600)
        hours = max(hours, 1)  # minimum charge of 1 hour
        return hours * HOURLY_RATE

    # Count free spots by size
    def free_spots(self):
        counts = {"small": 0, "medium": 0, "large": 0}
        for spot in self.spots:
            if spot.is_free():
                counts[spot.size] += 1
        return counts


def main():
    # Build a small car park: 1 small, 2 medium, 1 large
    lot = ParkingLot([
        ParkingSpot("S1", "small"),
        ParkingSpot("M1", "medium"),
        ParkingSpot("M2", "medium"),
        ParkingSpot("L1", "large"),
    ])

    morning = datetime(2026, 11, 19, 9, 0)
    print("Free:", lot.free_spots())

    # Park a few vehicles
    for plate, kind in [("26-D-1234", "car"), ("25-C-5678", "car"),
                        ("24-G-999", "motorcycle"), ("23-KY-42", "van")]:
        ticket = lot.park(Vehicle(plate, kind), morning)
        print(f"{plate} ({kind}) -> {ticket.spot.spot_id}")

    print("Free:", lot.free_spots())

    # A third car: both medium spots and the large one are taken
    ticket = lot.park(Vehicle("22-L-111", "car"), morning)
    print("22-L-111 (car) ->", "no space" if ticket is None else ticket.spot.spot_id)

    # First car leaves after 2 hours 10 minutes, so it pays for 3 hours
    fee = lot.leave("26-D-1234", datetime(2026, 11, 19, 11, 10))
    print(f"26-D-1234 pays €{fee}")
    print("Free:", lot.free_spots())


if __name__ == "__main__":
    main()
