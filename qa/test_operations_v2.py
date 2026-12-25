from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def read(path):
    return (ROOT / path).read_text(encoding="utf-8")

def test_locked_brand_and_priority():
    text = read("operations/EXECUTION_PACK_V2.md")
    assert "UJUNG SUMATRA" in text
    assert "WEST SIDES COASTAL" in text
    assert "Jungle Escape" in text
    assert "Pulau Banyak" in text and "Simeulue" in text

def test_pulau_banyak_duration_and_supplier_controls():
    text = read("operations/PULAU_BANYAK_RFQ_V2.md")
    for token in ["4H3M", "5H4M", "7H6M", "lifejacket", "duration", "LEADS ONLY"]:
        assert token.lower() in text.lower()

def test_simeulue_rate_card_separates_partner_costs():
    text = read("operations/SIMEULUE_PARTNERSHIP_V2.md")
    for token in ["Dylan", "Kita", "5H4M", "7D6N", "surf guide", "boat surf", "board", "commission", "cancellation"]:
        assert token.lower() in text.lower()

def test_agency_revenue_not_equal_to_gross_package_value():
    text = read("operations/MASTER_HPP_TEAM_V2.md")
    assert "gross package value" in text.lower()
    assert "commission" in text.lower()
    assert "Price floor per guest" in text

def test_team_roles_and_trip_capacity():
    text = read("operations/MASTER_HPP_TEAM_V2.md")
    for token in ["Obik", "Datok", "Assistant guide", "Driver", "Cleaner", "Helper", "one complex trip at a time"]:
        assert token.lower() in text.lower()

def test_labour_controls_are_not_legal_shortcuts():
    text = read("operations/MASTER_HPP_TEAM_V2.md")
    for token in ["4,197,134", "167,885", "199,864", "PKWTT", "Do not call a person a vendor"]:
        assert token.lower() in text.lower()
