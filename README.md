# Kost Manager
 
Kost Manager is a Python program for the owner of a small boarding house (kost). It runs in the terminal and keeps track of the rooms, the tenants, the monthly rent and the late fees.
 
Case Study 2, Computational Thinking, Faculty of Engineering, Universitas Indonesia, 2026.
 
> We are still building this, so some parts of this README describe the plan and not finished code. <!-- TODO: delete this line when the code is finished -->
 
## Team
 
Group number: `TODO`
 
| Full name | Student ID (NPM) | Role |
|---|---|---|
| Adila Rafa Oktodio | 2606777830 | Interface & Integration Lead |
| Ahmad Daffa Afifi | 2606897545 | Data & Classes Lead|
| Razan Nazhif Izary | 2606730202 | Logic Lead |
 
All three of us write code. Who wrote which class, function and feature is in [CONTRIBUTIONS.md](CONTRIBUTIONS.md).
 
## Links
 
- Repository: https://github.com/ahmaddaffaafifi7/ct05-kost-manager
- Demo video (max. 10 minutes): `TODO`
 
## The problem
 
A lot of kost owners write the rent down in a notebook or just scroll back through their chats. That works with two tenants but with more it gets hard to see who hasn't paid, for which month, and how much the late fee is. Kost Manager keeps everything in one place and calculates the fee the same way for every tenant.
 
We made it for an owner or caretaker who looks after one building.
 
## Features
 
- See every room with its rent, tenant and payment status
- Check a tenant in to a vacant room
- Pay rent, and the oldest unpaid month always gets paid first
- See who is behind on rent, how many days late they are and what the fee is
- See how much money came in for a month you pick
- Check a tenant out, but only if all their rent is paid
- Save everything to a JSON file so the data is still there next time
 
## How to run
 
- Python version we used: `TODO` <!-- run: python --version -->
- Oldest version that works: Python 3.10, because the menu uses `match/case`
 
We only used the standard library so there is nothing else to install.
 
```bash
git clone https://github.com/ahmaddaffaafifi7/ct05-kost-manager.git
cd ct05-kost-manager
python main.py
```
 
To run the unit tests, stay in the same folder and use:
 
```bash
python -m unittest tests.test_billing
```
 
## Menu
 
```text
===== KOST MANAGER =====
1. View rooms
2. Check in tenant
3. Pay rent
4. View arrears
5. Monthly recap
6. Check out tenant
0. Save and exit
Choose a menu:
```
 
This is what View rooms looks like on 16 December 2026:
 
```text
Room  Rent         Tenant          Status  Days late     Late fee
A01   Rp1.500.000  Budi Santoso    LATE            6     Rp90.000
A02   Rp1.500.000  -               VACANT          -            -
B01   Rp1.800.000  Sari Dewi       PAID            0          Rp0
B02   Rp2.000.000  Andi Wijaya     LATE           36    Rp420.000
```
 
Andi has two unpaid months. November is 36 days late so the fee is Rp300.000, and December is 6 days late so the fee is Rp120.000. Together that is Rp420.000. The "Days late" column only shows the oldest unpaid month, which is why it says 36.
 
## Billing rules
 
The tenant pays the first month at check-in. After that the rent is due on the 10th of every month.
 
| Days late | Late fee for that month |
|---|---|
| 0 to 3 | None (grace period) |
| 4 to 14 | 1% of the monthly rent for each day late |
| 15 or more | 15% of the monthly rent (maximum) |
 
The 1% counts from the first day late, so paying 4 days late costs 4% and not 1%. We stop at 15% because without a limit the fee could end up bigger than the rent.
 
A tenant is `PAID` when every month is paid. They are `DUE` when this month isn't paid yet but the 10th hasn't passed, and `LATE` when any unpaid month is past its due date.
 
## Project structure
 
```text
ct05-kost-manager/
├── main.py              Menu loop and program entry point
├── models.py            Room and Tenant classes
├── kost_system.py       KostSystem class
├── billing.py           Due date, late fee and payment status functions
├── helpers.py           Input validation and output formatting
├── storage.py           Load and save JSON data
├── kost_data.json       Saved data, created by the program
├── tests/
│   └── test_billing.py  Unit tests for the billing functions
├── CONTRIBUTIONS.md
└── README.md
```
 
## Classes
 
| Class | Attributes | Methods |
|---|---|---|
| `Tenant` | `name`, `phone`, `check_in`, `paid_months` | `has_paid()`, `mark_paid()` |
| `Room` | `room_id`, `rent`, `tenant` | `is_vacant()`, `assign_tenant()`, `release_tenant()` |
| `KostSystem` | `rooms`, `payments` | `add_room()`, `check_in()`, `pay_rent()`, `get_arrears()`, `monthly_recap()`, `check_out()` |
 
```mermaid
classDiagram
    KostSystem "1" o-- "many" Room : manages
    Room "1" o-- "0..1" Tenant : occupied by
    KostSystem ..> Tenant : creates at check-in
```
 
## Where the required elements are
 
| Element | Location | Purpose |
|---|---|---|
| `if/elif/else` | `billing.py`, `calculate_late_fee()` and `get_payment_status()` | Choose the fee tier and the payment status |
| `match/case` | `main.py`, `main()` | Run the menu option the user picked |
| Dictionary | `kost_system.py`, `KostSystem.rooms` | Find a room directly by its ID, such as `"A01"` |
| List | `kost_system.py`, `KostSystem.payments` | Keep the payments in order, and the list grows with every payment |
| Tuple | Each record inside `KostSystem.payments` | A payment that already happened shouldn't change |
| `for` loop | `kost_system.py`, `get_arrears()` and `monthly_recap()` | Go through every room or payment |
| `while` loop | `main.py`, `main()` | Repeat the menu until the user chooses 0 |
| `while` loop | `billing.py`, `list_unpaid_months()` | Step from the check-in month to the current month |
| Functions | `billing.py`, `helpers.py`, `storage.py` | See the list below |
| OOP | `models.py`, `kost_system.py` | `KostSystem` creates and uses `Room` and `Tenant` objects |
 
These are the functions outside `main()` that take parameters and return a value:
 
| Function | Returns |
|---|---|
| `calculate_days_late(month, today)` | Days past the due date, never below 0 |
| `calculate_late_fee(days_late, rent)` | Late fee in rupiah |
| `get_payment_status(unpaid_count, days_late)` | `"PAID"`, `"DUE"` or `"LATE"` |
| `list_unpaid_months(check_in, paid_months, today)` | List of unpaid `(year, month)` tuples |
| `read_int(prompt, minimum, maximum)` | A valid integer from the user |
| `read_text(prompt)` | Text that is not empty |
| `format_rupiah(amount)` | Text such as `Rp1.500.000` |
| `load_data(path)` | A `KostSystem` filled from the file |
| `save_data(system, path)` | `True` if the file was saved |
 
We also added two optional features:
 
| Feature | Location |
|---|---|
| File persistence (JSON) | `storage.py`, `load_data()` and `save_data()` |
| Unit tests | `tests/test_billing.py` |
 
## Invalid input
 
Wrong input doesn't crash the program. It shows a message, then either asks again or goes back to the menu.
 
| Situation | Response |
|---|---|
| Letters typed where a number is needed | `ValueError` is caught with `try/except`, then the program asks again |
| Menu number outside 0 to 6 | Asks again |
| Empty tenant name | Asks again |
| Room ID does not exist | Shows a message and returns to the menu |
| Check-in to an occupied room | Rejected |
| Check-out with unpaid rent | Rejected |
| Data file is missing or damaged | Starts with the default rooms |
 
## Limitations
 
- It handles one building and one user at a time, and there is no login
- A month has to be paid in full, so paying in instalments doesn't work
- The due date and the fee percentages are written in the code, so you can't change them from the menu
