from pathlib import Path
from src import ledger_processor
from src import storage

if __name__ == "__main__":
    path = Path(__file__).parent / "data" / "entries.json"

    ledger_entries = storage.get_ledger_entries(path)
    
    account_balances = ledger_processor.compute_balances(ledger_entries)
    
    for account_id, balance  in account_balances.items():
        print(account_id, balance)