# Ledger Engine

A command-line application that processes ledger entries for multiple accounts and computes the final balance for each account.

## Design

Balance is never stored directly. It is computed by replaying all ledger entries for an account. The ledger is the source of truth.

## Requirements

- Python 3.9+
- No third-party dependencies (standard library only)
- pytest for tests

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
```

## Run

```bash
python3 main.py
```

Input is read from `data/entries.json`. Output is printed to stdout:

```
ACC001 1100.0
ACC002 error - insufficient funds (entry E004)
```

## Run Tests

```bash
pytest -v
```

## Project Structure

```
ledger_engine/
├── src/
│   ├── models.py           # LedgerEntry, Account, EntryType, AccountType
│   ├── ledger_processor.py # compute_balances() — core business logic
│   ├── storage.py          # load entries from JSON
│   └── exceptions.py       # custom exceptions
├── tests/
│   ├── test_ledger_processor.py
│   └── test_storage.py
├── data/
│   └── entries.json
├── main.py
└── requirements.txt
```

## Business Rules

1. A credit increases the account balance
2. A debit decreases the account balance
3. A debit that would make the balance negative is rejected with an error
4. Duplicate entry IDs are skipped — only the first occurrence is processed
5. Each account starts with a balance of zero
6. Accounts are created automatically on first entry
7. A failed account does not stop processing for other accounts
