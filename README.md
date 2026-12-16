

README
 · MD
# Kost Manager
 
A text-based Python program that helps the owner of a small boarding house (kost) keep track of rooms, tenants, monthly rent and late fees.
 
Case Study 2, Computational Thinking, Faculty of Engineering, Universitas Indonesia, 2026.
 
> **Status:** in development. This README describes the agreed design. <!-- TODO: delete this line when the code is finished -->
 
## Team
 
Group number: `TODO`
 
| Full name | Student ID (NPM) | Role |
|---|---|---|
| Adila Rafa Oktodio | 2606777830 | Data & Classes Lead |
| Ahmad Daffa Afifi | `TODO` | Logic Lead |
| Razan Nazhif Izary | `TODO` | Interface & Integration Lead |
 
All three members write code. The classes, functions and features written by each person are listed in [CONTRIBUTIONS.md](CONTRIBUTIONS.md).
 
## Links
 
- Repository: https://github.com/ahmaddaffaafifi7/ct05-kost-manager
- Demo video (max. 10 minutes): `TODO`
 
## The problem
 
Many kost owners record rent in a notebook or a chat history. With several tenants, it becomes hard to see who has not paid, for which month, and how much the late fee should be. Kost Manager keeps those records in one place and calculates the fee the same way for every tenant.
 
It is intended for an owner or caretaker managing one building.
 
## Features
 
- View all rooms with their rent, tenant and payment status
- Check a tenant in to a vacant room
- Record a rent payment, starting from the oldest unpaid month
- List tenants in arrears with days late and late fees
- Show a recap of the income received in a chosen month
- Check a tenant out, only after all rent is paid
- Save data to a JSON file so it is still there on the next run
 
## How to run
 
- **Python version used:** `TODO` <!-- run: python --version -->
- **Minimum version:** Python 3.10, because the menu uses `match/case`
 
The program uses only the standard library, so there is nothing to install.
 
```bash
git clone https://github.com/ahmaddaffaafifi7/ct05-kost-manager.git
cd ct05-kost-manager
python main.py
```
 
Run the unit tests from the same folder:
 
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
 
Example of **View rooms** on 16 December 2026:
 
```text
Room  Rent         Tenant          Status  Days late     Late fee
A01   Rp1.500.000  Budi Santoso    LATE            6     Rp90.000
A02   Rp1.500.000  -               VACANT          -            -
B01   Rp1.800.000  Sari Dewi       PAID            0          Rp0
B02   Rp2.000.000  Andi Wijaya     LATE           36    Rp420.000
```
 
Andi has two unpaid months. November is 36 days late (Rp300.000) and December is 6 days late (Rp120.000), so his total fee is Rp420.000. The "Days late" column shows the oldest unpaid month.
 
## Billing rules
 
The first month is paid at check-in. After that, rent is due on the 10th of each month.
 
| Days late | Late fee for that month |
|---|---|
| 0 to 3 | None (grace period) |
| 4 to 14 | 1% of the monthly rent for each day late |
| 15 or more | 15% of the monthly rent (maximum) |
 
The 1% is counted from the first day late, so a payment that is 4 days late is charged 4%. The maximum stops the fee from growing without limit.
 
A tenant's status is `PAID` when no month is unpaid, `DUE` when the current month is unpaid but not past the 10th, and `LATE` when any unpaid month is past its due date.
 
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
| List | `kost_system.py`, `KostSystem.payments` | Keep payment history, which grows over time, in order |
| Tuple | Each record inside `KostSystem.payments` | A finished payment should not be changed |
| `for` loop | `kost_system.py`, `get_arrears()` and `monthly_recap()` | Go through every room or payment |
| `while` loop | `main.py`, `main()` | Repeat the menu until the user chooses 0 |
| `while` loop | `billing.py`, `list_unpaid_months()` | Step from the check-in month to the current month |
| Functions | `billing.py`, `helpers.py`, `storage.py` | See the list below |
| OOP | `models.py`, `kost_system.py` | `KostSystem` creates and uses `Room` and `Tenant` objects |
 
Functions outside `main()` that take parameters and return a value:
 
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
 
Optional features for extra credit:
 
| Feature | Location |
|---|---|
| File persistence (JSON) | `storage.py`, `load_data()` and `save_data()` |
| Unit tests | `tests/test_billing.py` |
 
## Invalid input
 
The program shows a message and asks again, or returns to the menu, instead of crashing.
 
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
 
- One building and one user at a time, with no login
- A month must be paid in full, so instalments are not supported
- The due date and fee percentages are set in the code and cannot be changed from the menu
 
## AI and tools used
 
- **Claude (Anthropic):** helped with the program design and wrote the first draft of this README.
- `TODO`: add any other AI tool, tutorial or website used, and what it was used for.
