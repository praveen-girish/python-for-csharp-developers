from __future__ import annotations
from dataclasses import dataclass
from enum import Enum

class AccountType(Enum):
    SAVINGS = "savings"
    CURRENT = "current"

class EntryType(Enum):
    DEBIT = "debit"
    CREDIT = "credit"

@dataclass
class Account:
    account_id: str
    account_type: AccountType
    owner: str

@dataclass
class LedgerEntry:
    id: str
    account_id: str
    entry_type: EntryType
    amount: float
