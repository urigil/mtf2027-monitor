from dataclasses import dataclass


@dataclass
class Attendee:
    id: str
    first_name: str
    last_name: str
    email: str
    ticket_name: str
