from src.tools.calculator import calculate
from src.tools.csv_lookup import search_csv
def test_calculator():
    assert calculate("25 * 4 + 10") == 110
def test_csv_lookup():
    results = search_csv(
        "data/demo_procurement/documents/spares_catalogue.csv",
        "Hydraulic"
    )
    assert len(results) == 1
    assert results[0]["part_id"] == "SP-101"
    assert results[0]["unit_price"] == "125"
