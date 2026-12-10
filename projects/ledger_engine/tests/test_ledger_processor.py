import pytest

from src.models import LedgerEntry, EntryType
from src import ledger_processor

@pytest.fixture
def sample_ledger_entries():
    return [
        LedgerEntry("E001", "ACC001", EntryType.CREDIT, 1000.00),
        LedgerEntry("E002", "ACC002", EntryType.CREDIT, 500.00),
        LedgerEntry("E003", "ACC001", EntryType.DEBIT, 200.00),
        LedgerEntry("E004", "ACC002", EntryType.DEBIT, 700.00),
        LedgerEntry("E005", "ACC001", EntryType.CREDIT, 300.00)
    ]

def test_returns_empty_dict_for_no_entries():
    accounts_balance = ledger_processor.compute_balances([])
    assert len(accounts_balance) == 0

def test_single_credit_increases_account_balance():

    ledger_credit_entries = [
        LedgerEntry("E001", "ACC001", EntryType.CREDIT, 1000.00), 
        LedgerEntry("E002", "ACC001", EntryType.CREDIT, 500.00)]

    accounts_balance = ledger_processor.compute_balances(ledger_credit_entries)
    
    assert accounts_balance["ACC001"] == 1500.00

def test_single_debit_decreases_account_balance():
    ledger_debit_entries = [
        LedgerEntry("E001", "ACC001", EntryType.CREDIT, 1000.00), 
        LedgerEntry("E002", "ACC001", EntryType.DEBIT, 500.00)]

    accounts_balance = ledger_processor.compute_balances(ledger_debit_entries)
    
    assert accounts_balance["ACC001"] == 500.00

def test_multiple_credits_and_debits_return_correct_balance():
    ledger_entries = [
    LedgerEntry("E001", "ACC001", EntryType.CREDIT, 1000.00),
    LedgerEntry("E002", "ACC002", EntryType.CREDIT, 500.00),
    LedgerEntry("E003", "ACC001", EntryType.DEBIT, 200.00),
    LedgerEntry("E004", "ACC002", EntryType.DEBIT, 100.00),
    LedgerEntry("E005", "ACC001", EntryType.CREDIT, 300.00)]

    accounts_balance = ledger_processor.compute_balances(ledger_entries)
    
    assert accounts_balance["ACC001"] == 1100.00
    assert accounts_balance["ACC002"] == 400.00

def test_insufficient_funds_returns_error_for_account():
    ledger_entries = [
    LedgerEntry("E001", "ACC001", EntryType.CREDIT, 1000.00),
    LedgerEntry("E002", "ACC002", EntryType.CREDIT, 500.00),
    LedgerEntry("E003", "ACC001", EntryType.DEBIT, 200.00),
    LedgerEntry("E004", "ACC002", EntryType.DEBIT, 700.00),
    LedgerEntry("E005", "ACC001", EntryType.CREDIT, 300.00)]

    accounts_balance = ledger_processor.compute_balances(ledger_entries)
    
    assert accounts_balance["ACC001"] == 1100.00
    assert accounts_balance["ACC002"] == "error - insufficient funds (entry E004)"

def test_negative_amount_returns_error_for_account():
    ledger_entries = [
    LedgerEntry("E001", "ACC001", EntryType.CREDIT, 1000.00),
    LedgerEntry("E002", "ACC002", EntryType.CREDIT, 500.00),
    LedgerEntry("E003", "ACC001", EntryType.DEBIT, 200.00),
    LedgerEntry("E004", "ACC002", EntryType.DEBIT, -100.00),
    LedgerEntry("E005", "ACC001", EntryType.CREDIT, 300.00)]

    accounts_balance = ledger_processor.compute_balances(ledger_entries)
    
    assert accounts_balance["ACC001"] == 1100.00
    assert accounts_balance["ACC002"] == "error - amount must be positive (entry E004)"

def test_zero_amount_returns_error_for_account():
    ledger_entries = [
    LedgerEntry("E001", "ACC001", EntryType.CREDIT, 1000.00),
    LedgerEntry("E002", "ACC002", EntryType.CREDIT, 500.00),
    LedgerEntry("E003", "ACC001", EntryType.DEBIT, 200.00),
    LedgerEntry("E004", "ACC002", EntryType.DEBIT, 0.00),
    LedgerEntry("E005", "ACC001", EntryType.CREDIT, 300.00)]

    accounts_balance = ledger_processor.compute_balances(ledger_entries)
    
    assert accounts_balance["ACC001"] == 1100.00
    assert accounts_balance["ACC002"] == "error - amount must be positive (entry E004)"

def test_unknown_entry_type_returns_error_for_account():
    ledger_entries = [
    LedgerEntry("E001", "ACC001", EntryType.CREDIT, 1000.00),
    LedgerEntry("E002", "ACC002", EntryType.CREDIT, 500.00),
    LedgerEntry("E003", "ACC001", EntryType.DEBIT, 200.00),
    LedgerEntry("E004", "ACC002", "banana", 100.00),
    LedgerEntry("E005", "ACC001", EntryType.CREDIT, 300.00)]

    accounts_balance = ledger_processor.compute_balances(ledger_entries)
    
    assert accounts_balance["ACC001"] == 1100.00
    assert accounts_balance["ACC002"] == "error - unknown entry type (entry E004)"

def test_failed_account_does_not_stop_other_accounts_processing():
    ledger_entries = [
    LedgerEntry("E001", "ACC001", EntryType.CREDIT, 1000.00),
    LedgerEntry("E002", "ACC002", EntryType.CREDIT, 500.00),
    LedgerEntry("E003", "ACC001", EntryType.DEBIT, 200.00),
    LedgerEntry("E004", "ACC002", EntryType.DEBIT, -100.00),
    LedgerEntry("E005", "ACC003", EntryType.CREDIT, 300.00),
    LedgerEntry("E006", "ACC003", EntryType.CREDIT, 300.00)]

    accounts_balance = ledger_processor.compute_balances(ledger_entries)
    
    assert accounts_balance["ACC001"] == 800.00
    assert accounts_balance["ACC002"] == "error - amount must be positive (entry E004)"
    assert accounts_balance["ACC003"] == 600.00