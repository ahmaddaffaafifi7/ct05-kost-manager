# Contributions
 
This file shows who added and is responsible for each part of Kost Manager. It follows the commit history of this repository.

| File | Member |
|---|---|
| models.py | Adila Rafa Oktodio and Ahmad Daffa Afifi |
| main.py | Ahmad Daffa Afifi |
| storage.py | Ahmad Daffa Afifi |
| logic.py | Razan Nazhif Izary |
| README.md | Adila Rafa Oktodio |

## Adila Rafa Oktodio (2606777830)
 
| File | Class or function | Feature |
|---|---|---|
| models.py | Tenant with has_paid() and mark_paid() | Tenant data and which months are paid |
| models.py | Room with is_vacant(), assign_tenant() and release_tenant() | Room data and who lives in it |
| models.py | KostSystem with add_room(), check_in() and check_out() | Adding rooms, check-in and check-out |
| README.md | | Project description and the table of required elements |

## Ahmad Daffa Afifi (2606897545)
 
| File | Class or function | Feature |
|---|---|---|
| ⁠ models.py ⁠ | ⁠ pay_rent() ⁠, ⁠ get_arrears() ⁠ and ⁠ monthly_recap() ⁠ in ⁠ KostSystem ⁠ | Rent payment, arrears list and monthly recap |
| ⁠ main.py ⁠ | ⁠ main() ⁠ and ⁠ print_menu() ⁠ | Menu with ⁠ match/case ⁠ |
| ⁠ main.py ⁠ | ⁠ read_int() ⁠, ⁠ read_text() ⁠, ⁠ read_phone() ⁠, ⁠ read_date() ⁠ and ⁠ read_room_id() ⁠ | Input validation |
| ⁠ main.py ⁠ | ⁠ format_rupiah() ⁠ and ⁠ format_month() ⁠ | Output formatting |
| ⁠ main.py ⁠ | ⁠ show_rooms() ⁠, ⁠ show_arrears() ⁠ and ⁠ show_recap() ⁠ | Output tables and the recap |
| ⁠ main.py ⁠ | ⁠ check_in_tenant() ⁠, ⁠ pay_rent() ⁠ and ⁠ check_out_tenant() ⁠ | Menu options that change the data |
| ⁠ storage.py ⁠ | ⁠ create_default_system() ⁠, ⁠ save_data() ⁠ and ⁠ load_data() ⁠ | Saving and loading the JSON file |
| | | GitHub repository setup |

## Razan Nazhif Izary (2606730202)
 
| File | Class or function | Feature |
|---|---|---|
| logic.py | calculate_days_late() | Days past the due date |
| logic.py | calculate_late_fee() | Late fee tiers |
| logic.py | get_payment_status() | PAID, DUE or LATE status |
| logic.py | list_unpaid_months() | Finding the unpaid months |
| tests/test_logic.py | TestDaysLate, TestLateFee, TestPaymentStatus and TestUnpaidMonths | 13 unit tests for logic.py |
