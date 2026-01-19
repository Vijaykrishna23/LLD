from floor import Floor
from slot import Slot
from vehicle_size import VehicleSize
from vehicle_type import VehicleType
from ticket import Ticket
from typing import Optional

class ParkingLot:
    floor_size: int
    slot_size: int
    floors: list[Floor]


    def __init__(self, floor_size, small_size, medium_size, large_size) -> None:
        self.floor_size = floor_size
        self.slot_size = small_size + medium_size + large_size
        self.floors = []

        for i in range(floor_size):
            slots = []
            for j in range(small_size):
                slots.append(Slot(VehicleSize.SMALL))
            for j in range(medium_size):
                slots.append(Slot(VehicleSize.MEDIUM))
            for j in range(large_size):
                slots.append(Slot(VehicleSize.LARGE))
            
            self.floors.append(Floor(i, slots))
            
    
    def enter(self, vehicle_type: VehicleType):
        print("Entering vehicle type", vehicle_type)
        for floor in self.floors:
            ticket = floor.park_if_available(vehicle_type)
            if not ticket:
                print(f'Floor {floor.floor_id} full next')
                continue
            return ticket
    
        print('All floors full')

    def exit(self, ticket: Optional[Ticket]) -> Optional[int]:
        if not ticket:
            print('Not valid ticket')
            return
        try:
            floor = self.floors[ticket.floor_id]
            fee = floor.unpark(ticket)
            print(f'Fees: {fee}')
            return fee
        except Exception as exc:
            print(exc)


    