# Try Rowguard with the sample files

Run these commands from the repository root after [setup](../README.md).
The samples let you check your installation without using customer data.

## Inspect an unfamiliar file

```sh
python -m rowguard profile examples/profile.csv
```

Expect four records and four columns. The item IDs retain their leading
zeros as text. A quoted note spans two lines but belongs to one record.
Three columns tie at 75% filled, so the summary highlights the first of
those columns (column 2). See the [profile reference](../docs/profile.md)
for how missing values are counted.

## Compare two deliveries against the same contract

```sh
python -m rowguard check examples/orders.csv -c examples/orders.json
python -m rowguard check examples/review.csv -c examples/orders.json
```

The first delivery passes all three records. The second deliberately
returns REVIEW. Six findings affect just two records. Five apply to
record 2, including a duplicate key reported at column 0 because it
concerns the key as a whole. Record 3 lacks a required value in column 4.

Inspect the review file as plain text. It contains a formula warning.
A nonzero exit from the second command is expected, so run it separately
if your shell stops on errors.

## Check a semicolon export

```sh
python -m rowguard check examples/settlement.csv -d semicolon -c examples/settlement.json
```

Expect PASS with two records and two columns. If you see one column when
profiling this file, specify `-d semicolon` there too. The default is comma.

For your own data, choose a [starter contract](starters/README.md) and
review its headers and business rules before using it.
