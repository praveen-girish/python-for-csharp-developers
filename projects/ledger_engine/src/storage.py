import json
from src.models import LedgerEntry, EntryType

def get_ledger_entries(file_path: str) -> list[LedgerEntry]:
    with open(file_path, "r") as file:
        data = json.load(file)
        return [LedgerEntry(
            id=item["id"],
            account_id=item["account_id"],
            entry_type=EntryType(item["entry_type"]),
            amount=item["amount"]
        ) for item in data]