class Tenant:
    """A person who rents a room."""

    def __init__(self, name, phone, check_in):
        """Save the tenant's info and the date they moved in."""
        self.name = name
        self.phone = phone
        self.check_in = check_in
        # they pay the first month when they move in, so it starts as paid
        self.paid_months = [(check_in.year, check_in.month)]

    def has_paid(self, month):
        """Return True if this month is paid. month is (year, month)."""
        return month in self.paid_months

    def mark_paid(self, month):
        """Add a month to the paid list. month is (year, month)."""
        self.paid_months.append(month)


class Room:
    """One room in the kost, with its price and who lives in it."""

    def __init__(self, room_id, rent):
        """Make an empty room."""
        self.room_id = room_id
        self.rent = rent
        self.tenant = None  # None means nobody lives here yet

    def is_vacant(self):
        """Return True if the room is empty."""
        return self.tenant is None

    def assign_tenant(self, tenant):
        """Put a tenant in this room."""
        self.tenant = tenant

    def release_tenant(self):
        """Make the room empty again."""
        self.tenant = None