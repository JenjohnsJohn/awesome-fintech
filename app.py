def post(entries, event_id, cents):
    if not event_id or type(cents) is not int:
        raise ValueError("event id and integer cents required")
    if any(row["id"] == event_id for row in entries):
        return entries
    return entries + [{"id": event_id, "cents": cents}]

def balance(entries):
    return sum(row["cents"] for row in entries)
