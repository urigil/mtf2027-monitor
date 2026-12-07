def sync_assignments(assignments):

    for assignment in assignments:

        attendee = assignment["attendee"]
        classes = assignment["classes"]

        assign_classes(
            attendee.id,
            classes
        )
