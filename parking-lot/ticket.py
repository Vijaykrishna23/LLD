from datetime import datetime

class Ticket:

    floor_id: int
    slot_id: int
    start_time: datetime

    def __init__(self, floor_id: int, slot_id: int):
        self.floor_id = floor_id
        self.slot_id = slot_id
        self.start_time = datetime.now()

    def __str__(self):
        return f'Ticket in floor {self.floor_id} and slot {self.slot_id}'
    