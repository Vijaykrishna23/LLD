from vehicle_size import VehicleSize

class Slot:

    vehicle_size: VehicleSize
    available: bool

    def __init__(self, vehicle_size: VehicleSize):
        self.vehicle_size = vehicle_size
        self.available = True
