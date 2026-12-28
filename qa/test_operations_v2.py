from pathlib import Path
import re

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
    text = read("operations/PULAU_BANYAK_RFQ_V2.md").lower()
    for token in ["4h3m", "5h4m", "7h6m", "lifejacket", "duration", "leads only"]:
        assert token in text

def test_simeulue_rate_card_separates_partner_costs():
    text = read("operations/SIMEULUE_PARTNERSHIP_V2.md").lower()
    for token in ["dylan", "kita", "5h4m", "7d6n", "surf guide", "boat surf", "board", "commission", "cancellation"]:
        assert token in text

def test_own_bpw_economics_are_accountant_reviewed():
    text = read("04_FINANCE_HPP/OWN_BPW_CASHFLOW_REVENUE_MODEL_V4.md").lower()
    for token in ["dedicated account", "customer advances", "supplier advances", "principal-versus-agent assessment"]:
        assert token in text
    assert "agency-commission-only" in text

def test_team_roles_and_trip_capacity():
    text = read("operations/MASTER_HPP_TEAM_V2.md").lower()
    for token in ["obik", "datok", "assistant guide", "driver", "cleaner", "helper", "one complex trip at a time"]:
        assert token in text

def test_labour_controls_not_legal_shortcuts():
    text = read("operations/MASTER_HPP_TEAM_V2.md").lower()
    assert "independent vendor" in text
    assert "hr/legal review" in text

def test_v3_folder_structure_and_owner_controls():
    start = read("00_START_HERE/START_HERE.md").lower()
    owner = read("01_OWNER_CONTROL/OBIK_COMMAND_CENTER_V3.md").lower()
    for token in ["obik cockpit", "manual quote queue", "supplier quote log", "folder map"]:
        assert token in start
    for token in ["3 active priorities", "5 supplier contacts", "one complex trip at a time"]:
        assert token in owner
    assert re.search(r"\\bday 2\\b", owner)
    assert re.search(r"\\bday 5\\b", owner)

def test_v3_rfqs_are_separated_and_anti_double_counted():
    rfq = read("02_SUPPLIER_RFQ/QUOTATION_PLAYBOOK_V3.md").lower()
    for token in ["pb-boat-001", "4h3m", "singkil", "dylan", "kita", "7d6n", "sabang", "datok", "quote validity"]:
        assert token in rfq
    hpp = read("04_FINANCE_HPP/HPP_AND_QUOTE_CONTROL_V3.md").lower()
    for token in ["blank = unknown", "local guide", "skipper", "included/excluded", "cost component once"]:
        assert token in hpp

def test_v4_own_bpw_kbli_and_cv_notary_gates():
    model = read("01_OWNER_CONTROL/OWN_BPW_OPERATING_MODEL_V4.md").lower()
    legal = read("07_LEGAL_SAFETY/KBLI_79121_COMPLIANCE_V4.md").lower()
    notary = read("07_LEGAL_SAFETY/CV_NOTARY_APPROVAL_CHECKLIST_V4.md").lower()
    assert "kbli 2025 79121" in model
    assert "seller of record" in model
    assert "medium-high risk" in legal
    assert "more than five" in legal
    assert "sekutu komplementer" in notary
    assert "60 calendar days" in notary
    assert "30 calendar days" in notary

def test_v4_product_catalogue_does_not_claim_compliance_already_passed():
    text = read("05_PEOPLE_CREW/PRODUCT_CATALOG_COMPLIANCE_V4.md").lower()
    required_disclaimer = (
        "do not claim the count is compliant until the written interpretation "
        "and complete package evidence exist."
    )
    assert required_disclaimer in text
    assert "proposal / owner and regulator validation required" in text

def test_v4_automation_requires_human_control_and_fallback():
    text = read("01_OWNER_CONTROL/WORKFLOW_CALIBRATION_V4.md").lower()
    for token in ["idempotency", "append-only audit log", "manual fallback", "human confirmation", "no customer-facing email"]:
        assert token in text
    assert "no ai or automation may override" in text

def test_v4_brand_asset_policy_is_read_only():
    text = read("01_OWNER_CONTROL/BRAND_ASSET_CUSTODY_V4.md").lower()
    assert "read-only" in text
    assert "v15 primary mountain crown" in text
    assert "raw v8" in text
    assert "full binary-level sha-256 verification" in text

def test_v4_trip_release_blocks_unverified_own_bpw():
    text = read("07_LEGAL_SAFETY/TRIP_RELEASE_GATE_V3.md").lower()
    assert "kbli 2025 79121" in text
    assert "own bpw" in text
    assert "do not accept a deposit" in text
    assert "not verified" in text
