from humanitix.attendees import parse_attendee

attendees = load_attendees()     # your API call

parsed = [parse_attendee(a) for a in attendees]

print(f"Loaded {len(parsed)} attendees")
