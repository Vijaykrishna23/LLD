from slot import Slot
from vehicle_type import VehicleType, VEHICLE_TYPE_SIZE_MAPPING
from ticket import Ticket
from typing import Optional
from datetime import datetime
from math import ceil

HOURLY_CHARGE = 20

class Floor:
    
    slots: list[Slot]
    floor_id: int

    def __init__(self, floor_id: int, slots: list[Slot]):
        self.floor_id = floor_id
        self.slots = slots
        self.available_slots = len(slots)

    
    def park_if_available(self, vehicle_type: VehicleType) -> Optional[Ticket]:
        slot_index = self.find_available_spot(vehicle_type)
        if slot_index == None:
            return None
        return Ticket(floor_id=self.floor_id, slot_id=slot_index)
   

    def unpark(self, ticket: Ticket) -> Optional[int]:

        if ticket.floor_id != self.floor_id:
            raise Exception('Invalid floor')

        slot_id = ticket.slot_id
        if slot_id < 0 or slot_id > len(self.slots):
            raise Exception('Invalid Slot')
        
        cur_slot = self.slots[slot_id]
        if cur_slot.available:
            raise Exception('Invalid Slot')

        cur_slot.available = True
        self.available_slots += 1

        start_time = ticket.start_time
        end_time = datetime.now()

        seconds = (end_time - start_time).seconds
        hours = ceil(seconds / 3600) + 1
        # calculate fee
        fee = hours * HOURLY_CHARGE
        return fee
    

    def find_available_spot(self, vehicle_type: VehicleType) -> Optional[int]:
        if not self.available_slots:
            return None

        vehicle_size = VEHICLE_TYPE_SIZE_MAPPING[vehicle_type]
        for index, slot in enumerate(self.slots):
            if slot.available and slot.vehicle_size == vehicle_size:
                self.available_slots -= 1
                return index
        return None