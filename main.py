from humanitix.api import get_attendees
from assignment.generator import generate_assignments
from assignment.sync import sync_assignments

attendees = get_attendees()

assignments = generate_assignments(
    attendees,
    ALL_CLASSES
)

sync_assignments(assignments)
