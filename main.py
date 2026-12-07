from humanitix.api import get_attendees
from assignment.generator import generate_assignments
from assignment.sync import sync_assignments

ALL_CLASSES = [
    "Lucas 1",
    "Lucas 2",
    "Naima 1",
    "Naima 2",
]

attendees = get_attendees()

assignments = generate_assignments(
    attendees,
    ALL_CLASSES
)

sync_assignments(assignments)
