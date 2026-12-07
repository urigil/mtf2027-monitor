def sync_assignments(assignments):

    print("\nAssignments:")

    for assignment in assignments:

        attendee = assignment["attendee"]
        classes = assignment["classes"]

        print(
            attendee.first_name,
            attendee.last_name,
            "->",
            classes
        )
