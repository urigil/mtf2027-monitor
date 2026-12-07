from humanitix.attendees import parse_attendee


def get_attendees():

    sample = [
        {
            "_id": "1",
            "firstName": "Test",
            "lastName": "User",
            "email": "test@example.com",
            "ticketTypeName": "Full Pass",
        }
    ]

    return [parse_attendee(a) for a in sample]
