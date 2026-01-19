from enum import Enum
from vehicle_size import VehicleSize

class VehicleType(Enum):
    CAR = 'car'
    BIKE = 'bike'
    TRUCK = 'truck'


VEHICLE_TYPE_SIZE_MAPPING = {
    VehicleType.BIKE : VehicleSize.SMALL,
    VehicleType.CAR : VehicleSize.MEDIUM,
    VehicleType.TRUCK: VehicleSize.LARGE,
}
