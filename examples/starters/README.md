# Starter contracts

Choose a JSON file and copy it to a private directory. Edit its header names,
keys, bounds, date conventions and allowed categories to match your source.
These are examples, not industry standards. No external records are consulted.

Each adjacent `.case` file is JSON containing two synthetic CSV strings and
the expected issue counts for the second. Run `python -m unittest -v tests.test_starters`
from the project root to exercise the catalog.

| Contract | What the review example catches |
| --- | --- |
| [stock_levels](stock_levels.json) | Negative on-hand inventory |
| [purchase_lines](purchase_lines.json) | Repeated line number on one order |
| [reorder_points](reorder_points.json) | Minimum stock above target |
| [price_list](price_list.json) | Fractional cents in a two-decimal price |
| [discounts](discounts.json) | Discount beyond 100 percent |
| [fulfilment](fulfilment.json) | Shipment predates order |
| [returns](returns.json) | Returned units exceed shipped units |
| [product_labels](product_labels.json) | Barcode stripped of a leading zero |
| [pallets](pallets.json) | Wrong length on a logistics identifier |
| [warehouse_receipts](warehouse_receipts.json) | Damaged units exceed the delivery |
| [supplier_contacts](supplier_contacts.json) | Malformed contact address |
| [domestic_shipping](domestic_shipping.json) | Lost leading zero on a German postal code |
| [freight_bookings](freight_bookings.json) | Invalid container category |
| [flight_schedule](flight_schedule.json) | Invalid local departure minute |
| [fleet_register](fleet_register.json) | Ambiguous letter in a VIN |
| [odometer](odometer.json) | Odometer reading decreases |
| [invoices](invoices.json) | Due date precedes billing date |
| [payment_allocations](payment_allocations.json) | Payment exceeds outstanding balance |
| [ledger_entries](ledger_entries.json) | Unsupported transaction direction |
| [expense_claims](expense_claims.json) | Incorrect currency spelling |
| [monthly_budget](monthly_budget.json) | An invalid reporting month |
| [quarterly_targets](quarterly_targets.json) | An unknown quarter |
| [exchange_rates](exchange_rates.json) | Zero or negative reference rate |
| [subscriptions](subscriptions.json) | Expiry before activation |
| [room_bookings](room_bookings.json) | Inverted booking dates |
| [attendance](attendance.json) | Attendance above enrolment |
| [assessment_scores](assessment_scores.json) | Points exceed assessment maximum |
| [course_catalog](course_catalog.json) | A missing course title |
| [library_loans](library_loans.json) | A due date before checkout |
| [event_capacity](event_capacity.json) | Oversubscribed event |
| [support_queue](support_queue.json) | Unsupported priority |
| [release_inventory](release_inventory.json) | Incomplete version string |
| [hardware_inventory](hardware_inventory.json) | Duplicate hardware address |
| [media_assets](media_assets.json) | Unsupported file suffix spelling |
| [localizations](localizations.json) | Duplicate locale for the same key |
| [brand_colors](brand_colors.json) | Malformed RGB token |
| [test_results](test_results.json) | Unknown test outcome |
| [sensor_readings](sensor_readings.json) | Relative humidity out of range |
| [meter_readings](meter_readings.json) | Decreasing cumulative consumption |
| [quality_sampling](quality_sampling.json) | Defects exceed inspected units |
