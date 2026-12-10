import pytest
from src import storage
from pathlib import Path
from src.models import EntryType

@pytest.fixture
def get_file_path():
    return Path(__file__).parent / "test_ledger_entries.json"

def test_returns_list_of_ledger_entries_from_json():
    file_path = Path(__file__).parent / "test_empty_ledger_entries.json"
    
    ledger_entries = storage.get_ledger_entries(file_path)
    
    assert len(ledger_entries) == 0

def test_all_fields_are_mapped_correctly(get_file_path):
    ledger_entries = storage.get_ledger_entries(get_file_path)
    
    assert ledger_entries[0].id == "E001"
    assert ledger_entries[0].account_id == "ACC001"
    assert ledger_entries[0].amount == 1000.00

def test_entry_type_is_mapped_to_enum(get_file_path):
    ledger_entries = storage.get_ledger_entries(get_file_path)
    
    assert ledger_entries[0].entry_type == EntryType.CREDIT
    assert ledger_entries[1].entry_type == EntryType.DEBIT

