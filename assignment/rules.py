def has_full_access(attendee):
    ticket = attendee.ticket_name.lower()

    return (
        "full pass" in ticket
        or "10 class" in ticket
    )
