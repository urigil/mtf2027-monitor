from .rules import has_full_access

def generate_assignments(attendees, all_classes):

    assignments = []

    for attendee in attendees:

        if has_full_access(attendee):
            assignments.append(
                {
                    "attendee": attendee,
                    "classes": all_classes
                }
            )

    return assignments
