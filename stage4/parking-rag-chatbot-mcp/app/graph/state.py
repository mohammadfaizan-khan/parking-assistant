from typing import TypedDict, Optional, Literal

class ParkingState(TypedDict):
    user_id: str
    user_message: str
    response: str
    intent: Optional[Literal["info", "reserve", "status"]]
    is_safe: bool
    name: Optional[str]
    vehicle_number: Optional[str]
    reservation_date: Optional[str]
    reservation_time: Optional[str]
    reservation_step: int
    reservation_id: Optional[int]
    admin_decision: Optional[Literal["approved", "rejected"]]
    is_complete: bool