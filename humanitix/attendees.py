from models import Attendee


def parse_attendee(record):

    return Attendee(
        id=record.get("_id", ""),
        first_name=record.get("firstName", ""),
        last_name=record.get("lastName", ""),
        email=record.get("email", ""),
        ticket_name=record.get("ticketTypeName", ""),
    )
