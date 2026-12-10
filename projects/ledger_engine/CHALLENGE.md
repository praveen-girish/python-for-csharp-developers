# Ledger Engine: Challenge

## The Challenge — Ledger Engine

Build a command-line application that maintains a ledger for multiple accounts and computes the balance for each account from its entries.

## Input

Your application should read from `entries.json`:

```json
[
  {"id": "E001", "account_id": "ACC001", "type": "credit", "amount": 1000.00},
  {"id": "E002", "account_id": "ACC002", "type": "credit", "amount": 500.00},
  {"id": "E003", "account_id": "ACC001", "type": "debit",  "amount": 200.00},
  {"id": "E004", "account_id": "ACC002", "type": "debit",  "amount": 700.00},
  {"id": "E005", "account_id": "ACC001", "type": "credit", "amount": 300.00},
  {"id": "E001", "account_id": "ACC001", "type": "credit", "amount": 999.00}
]
```

## Output

```
ACC001: 1100.00
ACC002: error - insufficient funds (entry E004)
```

## Business Rules

1. A credit increases the account balance
2. A debit decreases the account balance
3. A debit that would make the balance negative must be rejected
4. Duplicate entry IDs must be skipped — process only the first occurrence
5. Each account starts with a balance of zero
6. Accounts are created automatically on first entry
7. Balance must be computed from entries — do not store balance directly
