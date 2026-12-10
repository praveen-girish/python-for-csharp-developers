from __future__ import annotations
from src.models import LedgerEntry, EntryType
from collections import defaultdict

def compute_balances(entries: list[LedgerEntry]) -> dict[str, float | str]:
    seen_ids = set()
    failed_accounts = set()
    balances = defaultdict(float)
    
    for entry in entries:
        if entry.account_id in failed_accounts:
            continue

        if entry.id in seen_ids:
            continue
        
        if entry.amount <= 0:
            failed_accounts.add(entry.account_id)
            balances[entry.account_id] = f"error - amount must be positive (entry {entry.id})"
            continue

        if entry.entry_type == EntryType.DEBIT:
            if entry.amount > balances[entry.account_id]:
                failed_accounts.add(entry.account_id)
                balances[entry.account_id] = f"error - insufficient funds (entry {entry.id})"
                continue

            balances[entry.account_id] -= entry.amount
        elif entry.entry_type == EntryType.CREDIT:
            balances[entry.account_id] += entry.amount
        else:
            failed_accounts.add(entry.account_id)
            balances[entry.account_id] = f"error - unknown entry type (entry {entry.id})"
            continue

        seen_ids.add(entry.id)
    
    return balances