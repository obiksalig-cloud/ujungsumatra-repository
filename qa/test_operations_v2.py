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
    assert "price floor per guest" in text.lower()

def test_team_roles_and_trip_capacity():
    text = read("operations/MASTER_HPP_TEAM_V2.md")
    for token in ["Obik", "Datok", "Assistant guide", "Driver", "Cleaner", "Helper", "one complex trip at a time"]:
        assert token.lower() in text.lower()

def test_labour_controls_are_not_legal_shortcuts():
    text = read("operations/MASTER_HPP_TEAM_V2.md")
    for token in ["4,197,134", "167,885", "199,864", "PKWTT", "Do not call a person a vendor"]:
        assert token.lower() in text.lower()

def test_v3_folder_structure_and_owner_controls():
    start = read("00_START_HERE/START_HERE.md")
    owner = read("01_OWNER_CONTROL/OBIK_COMMAND_CENTER_V3.md")
    for token in ["Obik Cockpit", "Manual Quote Queue", "Supplier Quote Log", "Folder Map"]:
        assert token.lower() in start.lower()
    for token in ["3 active priorities", "5 supplier contacts", "one complex trip", "day 2", "day 5"]:
        assert token.lower() in owner.lower()

def test_v3_rfqs_are_separated_and_anti_double_counted():
    rfq = read("02_SUPPLIER_RFQ/QUOTATION_PLAYBOOK_V3.md")
    for token in ["PB-BOAT-001", "4H3M", "Singkil", "Dylan", "Kita", "7D6N", "Sabang", "Datok", "quote validity"]:
        assert token.lower() in rfq.lower()
    hpp = read("04_FINANCE_HPP/HPP_AND_QUOTE_CONTROL_V3.md")
    for token in ["blank = unknown", "local guide", "skipper", "commission", "counted once"]:
        assert token.lower() in hpp.lower()

def test_v4_kbli_compliance_gate_is_explicit():
    text = read("07_LEGAL_SAFETY/KBLI_79121_COMPLIANCE_V4.md")
    for token in ["medium-high risk", "more than five", "at least three self-developed", "seller of record", "Standard Certificate", "NOT VERIFIED"]:
        assert token.lower() in text.lower()

def test_v4_trip_release_blocks_unverified_legal_and_safety_items():
    text = read("07_LEGAL_SAFETY/TRIP_RELEASE_GATE_V3.md")
    for token in ["KBLI 2025", "live OSS", "seller of record", "do not accept deposits", "NOT VERIFIED", "insurance"]:
        assert token.lower() in text.lower()
