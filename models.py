from logic import calculate_days_late, calculate_late_fee, list_unpaid_months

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


class KostSystem:
    """Runs the whole kost. It holds all the rooms and the payment history."""

    def __init__(self):
        """Start with no rooms and no payments."""
        self.rooms = {}  # room id -> Room, so we can find a room by its id
        self.payments = []  # tuples of (room id, name, month, rent, late fee)

    def add_room(self, room_id, rent):
        """Add a new room. Return False if the id is already used."""
        # without this check the old room and its tenant would get replaced
        if room_id in self.rooms:
            return False
        self.rooms[room_id] = Room(room_id, rent)
        return True

    def check_in(self, room_id, name, phone, date_in):
        """Move a new tenant in. Return False if the room can't be used."""
        if room_id not in self.rooms:
            return False
        room = self.rooms[room_id]
        if not room.is_vacant():
            return False

        room.assign_tenant(Tenant(name, phone, date_in))
        month = (date_in.year, date_in.month)
        self.payments.append((room_id, name, month, room.rent, 0))
        return True

    def check_out(self, room_id, today):
        """Move a tenant out. Return False if empty or rent is still unpaid."""
        if room_id not in self.rooms:
            return False
        room = self.rooms[room_id]
        if room.is_vacant():
            return False

        tenant = room.tenant
        # we check this first because the paid months are gone after they leave
        if list_unpaid_months(tenant.check_in, tenant.paid_months, today):
            return False

        room.release_tenant()
        return True

    def pay_rent(self, room_id, today):
        """Pay the oldest unpaid month. Return the payment, or None."""
        if room_id not in self.rooms:
            return None
        room = self.rooms[room_id]
        if room.is_vacant():
            return None

        tenant = room.tenant
        unpaid = list_unpaid_months(tenant.check_in, tenant.paid_months, today)
        if not unpaid:
            return None

        month = unpaid[0]  # the list goes from oldest to newest
        days_late = calculate_days_late(month, today)
        late_fee = calculate_late_fee(days_late, room.rent)
        tenant.mark_paid(month)
        payment = (room_id, tenant.name, month, room.rent, late_fee)
        self.payments.append(payment)
        return payment

    def get_arrears(self, today):
        """Return a list of (room id, name, days late, rent owed, late fee)."""
        arrears = []
        for room in self.rooms.values():
            if room.is_vacant():
                continue

            tenant = room.tenant
            most_days = 0
            rent_owed = 0
            total_fee = 0
            for month in list_unpaid_months(
                tenant.check_in, tenant.paid_months, today
            ):
                days_late = calculate_days_late(month, today)
                # this month can be unpaid but not late yet, so we skip it
                if days_late > 0:
                    most_days = max(most_days, days_late)
                    rent_owed += room.rent
                    total_fee += calculate_late_fee(days_late, room.rent)

            if most_days > 0:
                arrears.append(
                    (room.room_id, tenant.name, most_days, rent_owed, total_fee)
                )
        return arrears

    def monthly_recap(self, month):
        """Return (number of payments, total rent, total fee) for one month."""
        count = 0
        total_rent = 0
        total_fee = 0
        for _, _, paid_month, rent, late_fee in self.payments:
            if paid_month == month:
                count += 1
                total_rent += rent
                total_fee += late_fee
        return (count, total_rent, total_fee)