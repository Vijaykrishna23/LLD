from abc import ABC, abstractmethod
from floor import Floor
from vehicle_type import VehicleType
from typing import Optional
from ticket import Ticket

class ParkingStrategy(ABC):
    
    @abstractmethod
    def get_parking_ticket(self, floors: list[Floor], vehicle_type: VehicleType) -> int:
        pass


class FirstAvailableParkingStrategy(ParkingStrategy):
    
    def get_parking_ticket(self, floors: list[Floor], vehicle_type: VehicleType) -> Optional[Ticket]:
        for floor in floors:
            ticket = floor.park_if_available(vehicle_type)
            if ticket != None:
                return ticket
        
        return None

