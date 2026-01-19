from parking_lot import ParkingLot
from vehicle_type import VehicleType

parking__lot = ParkingLot(floor_size=2, small_size=2, medium_size=2, large_size=2)


c1 = parking__lot.enter(VehicleType.CAR)
c2 = parking__lot.enter(VehicleType.CAR)
c3 = parking__lot.enter(VehicleType.CAR)
print(c1, c2, c3)

parking__lot.exit(c1)
parking__lot.exit(c2)

c3 = parking__lot.enter(VehicleType.CAR)

