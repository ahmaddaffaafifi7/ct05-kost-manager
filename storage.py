import json
from datetime import date

from models import KostSystem, Tenant

# the rooms we start with when there is no save file yet (room id, rent)
DEFAULT_ROOMS = (
    ("A01", 1500000),
    ("A02", 1500000),
    ("B01", 1800000),
    ("B02", 2000000),
)


def create_default_system():
    """Return a new KostSystem with the default rooms, all of them empty."""
    system = KostSystem()
    for room_id, rent in DEFAULT_ROOMS:
        system.add_room(room_id, rent)
    return system


def save_data(system, path):
    """Save the rooms and payments to a JSON file. Return False if it fails."""
    rooms = []
    for room in system.rooms.values():
        tenant_data = None
        if not room.is_vacant():
            tenant_data = {
                "name": room.tenant.name,
                "phone": room.tenant.phone,
                # JSON can't store a date so we save it as text
                "check_in": room.tenant.check_in.isoformat(),
                "paid_months": room.tenant.paid_months,
            }
        rooms.append({
            "room_id": room.room_id,
            "rent": room.rent,
            "tenant": tenant_data,
        })

    try:
        with open(path, "w", encoding="utf-8") as file:
            json.dump({"rooms": rooms, "payments": system.payments}, file, indent=2)
    except OSError:
        return False
    return True


def load_data(path):
    """Return the saved KostSystem, or the default one if we can't read the file."""
    try:
        with open(path, encoding="utf-8") as file:
            data = json.load(file)

        system = KostSystem()
        for item in data["rooms"]:
            system.add_room(item["room_id"], item["rent"])
            saved = item["tenant"]
            if saved is not None:
                tenant = Tenant(
                    saved["name"],
                    saved["phone"],
                    date.fromisoformat(saved["check_in"]),
                )
                # JSON gives the tuples back as lists, so without this
                # has_paid() would say every month is unpaid
                tenant.paid_months = [tuple(month) for month in saved["paid_months"]]
                system.rooms[item["room_id"]].assign_tenant(tenant)

        for room_id, name, month, rent, late_fee in data["payments"]:
            system.payments.append((room_id, name, tuple(month), rent, late_fee))
        return system
    except (OSError, ValueError, KeyError, TypeError):
        # the file is missing or broken, so we start over with empty rooms
        return create_default_system()