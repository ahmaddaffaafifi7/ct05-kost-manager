from datetime import date

from logic import (
    calculate_days_late,
    calculate_late_fee,
    get_payment_status,
    list_unpaid_months,
)
from storage import load_data, save_data

DATA_FILE = "kost_data.json"


def read_int(prompt, minimum, maximum):
    """Keep asking until the user types a whole number in the range."""
    while True:
        try:
            number = int(input(prompt))
        except ValueError:
            print("Please type a whole number.")
            continue
        if minimum <= number <= maximum:
            return number
        print(f"Please type a number from {minimum} to {maximum}.")


def read_text(prompt):
    """Keep asking until the user types something that isn't empty."""
    while True:
        text = input(prompt).strip()
        if text:
            return text
        print("This can't be empty.")


def read_phone(prompt):
    """Keep asking until the phone number is 8 to 15 digits."""
    while True:
        phone = read_text(prompt)
        # it stays as text because int() would remove the 0 at the front
        if phone.isdigit() and 8 <= len(phone) <= 15:
            return phone
        print("Use 8 to 15 digits, without spaces or symbols.")


def read_date(prompt, today):
    """Keep asking for a date. Pressing Enter returns today."""
    while True:
        text = input(prompt).strip()
        if not text:
            return today
        try:
            chosen = date.fromisoformat(text)
        except ValueError:
            print("Use the format YYYY-MM-DD, for example 2026-12-01.")
            continue
        # a typo like 0202 would make hundreds of years of unpaid rent
        if date(2000, 1, 1) <= chosen <= today:
            return chosen
        print("The date must be between 2000-01-01 and today.")


def read_room_id(system):
    """Ask for a room id. Return None if that room doesn't exist."""
    room_id = read_text("Room ID: ").upper()
    if room_id not in system.rooms:
        print(f"Room {room_id} doesn't exist.")
        return None
    return room_id


def format_rupiah(amount):
    """Return the amount as text, like Rp1.500.000."""
    # Python uses commas for thousands but rupiah uses dots
    return "Rp" + f"{amount:,}".replace(",", ".")


def format_month(month):
    """Return a (year, month) tuple as text, like 2026-12."""
    return f"{month[0]}-{month[1]:02d}"


def show_rooms(system, today):
    """Print every room with its tenant and payment status."""
    print(
        f"{'Room':<6}{'Rent':<13}{'Tenant':<16}{'Status':<8}"
        f"{'Days late':>9}{'Late fee':>13}"
    )
    for room in system.rooms.values():
        start = f"{room.room_id:<6}{format_rupiah(room.rent):<13}"
        if room.is_vacant():
            print(f"{start}{'-':<16}{'VACANT':<8}{'-':>9}{'-':>13}")
            continue

        tenant = room.tenant
        unpaid = list_unpaid_months(tenant.check_in, tenant.paid_months, today)
        days_late = 0
        total_fee = 0
        if unpaid:
            # the first one is the oldest, so it has the most days late
            days_late = calculate_days_late(unpaid[0], today)
        for month in unpaid:
            total_fee += calculate_late_fee(
                calculate_days_late(month, today), room.rent
            )
        status = get_payment_status(len(unpaid), days_late)
        # a long name is cut so the columns stay straight
        print(
            f"{start}{tenant.name[:15]:<16}{status:<8}"
            f"{days_late:>9}{format_rupiah(total_fee):>13}"
        )


def check_in_tenant(system, today):
    """Ask for the tenant's info and move them in."""
    room_id = read_room_id(system)
    if room_id is None:
        return
    # checked here so the user doesn't fill everything in for nothing
    if not system.rooms[room_id].is_vacant():
        print(f"Room {room_id} is already occupied.")
        return

    name = read_text("Tenant name: ")
    phone = read_phone("Phone number: ")
    date_in = read_date("Check-in date (YYYY-MM-DD, Enter for today): ", today)
    if system.check_in(room_id, name, phone, date_in):
        rent = format_rupiah(system.rooms[room_id].rent)
        print(f"{name} is now in room {room_id}. First month paid: {rent}.")
    else:
        print("Check-in failed.")


def pay_rent(system, today):
    """Pay the oldest unpaid month of one room."""
    room_id = read_room_id(system)
    if room_id is None:
        return
    if system.rooms[room_id].is_vacant():
        print(f"Room {room_id} is empty.")
        return

    payment = system.pay_rent(room_id, today)
    if payment is None:
        print("All rent is already paid.")
        return
    _, name, month, rent, late_fee = payment
    print(f"{name} paid for {format_month(month)}.")
    print(f"Rent     : {format_rupiah(rent)}")
    print(f"Late fee : {format_rupiah(late_fee)}")
    print(f"Total    : {format_rupiah(rent + late_fee)}")


def show_arrears(system, today):
    """Print every tenant who is late with their rent."""
    arrears = system.get_arrears(today)
    if not arrears:
        print("Nobody is late.")
        return
    print(
        f"{'Room':<6}{'Tenant':<16}{'Days late':>9}"
        f"{'Rent owed':>14}{'Late fee':>13}"
    )
    for room_id, name, days_late, rent_owed, late_fee in arrears:
        print(
            f"{room_id:<6}{name[:15]:<16}{days_late:>9}"
            f"{format_rupiah(rent_owed):>14}{format_rupiah(late_fee):>13}"
        )


def show_recap(system, today):
    """Print the total rent and late fees for one month."""
    year = read_int("Year: ", 2000, today.year)
    month = read_int("Month (1-12): ", 1, 12)
    count, total_rent, total_fee = system.monthly_recap((year, month))
    if count == 0:
        print(f"No payments for {format_month((year, month))}.")
        return
    print(f"Recap for {format_month((year, month))}")
    print(f"Payments : {count}")
    print(f"Rent     : {format_rupiah(total_rent)}")
    print(f"Late fees: {format_rupiah(total_fee)}")
    print(f"Total    : {format_rupiah(total_rent + total_fee)}")


def check_out_tenant(system, today):
    """Move a tenant out if all their rent is paid."""
    room_id = read_room_id(system)
    if room_id is None:
        return
    room = system.rooms[room_id]
    if room.is_vacant():
        print(f"Room {room_id} is already empty.")
        return

    # saved first because the tenant is gone from the room after check-out
    name = room.tenant.name
    if system.check_out(room_id, today):
        print(f"{name} has checked out of room {room_id}.")
    else:
        print(f"{name} still has unpaid rent, so they can't check out yet.")


def print_menu():
    """Print the main menu."""
    print("\n===== KOST MANAGER =====")
    print("1. View rooms")
    print("2. Check in tenant")
    print("3. Pay rent")
    print("4. View arrears")
    print("5. Monthly recap")
    print("6. Check out tenant")
    print("0. Save and exit")


def main():
    """Load the data and run the menu until the user exits."""
    system = load_data(DATA_FILE)
    running = True
    while running:
        today = date.today()
        print_menu()
        choice = read_int("Choose a menu: ", 0, 6)
        print()
        match choice:
            case 1:
                show_rooms(system, today)
            case 2:
                check_in_tenant(system, today)
            case 3:
                pay_rent(system, today)
            case 4:
                show_arrears(system, today)
            case 5:
                show_recap(system, today)
            case 6:
                check_out_tenant(system, today)
            case 0:
                if save_data(system, DATA_FILE):
                    print("Data saved. Goodbye!")
                else:
                    print("The data could not be saved.")
                running = False


# this stops the menu from starting when a test imports this file
if __name__ == "__main__":
    main()