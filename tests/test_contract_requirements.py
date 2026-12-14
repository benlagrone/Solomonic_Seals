import json
import pytest
from pathlib import Path

def test_extract_normative_requirements():
    """Test that normative requirements are correctly extracted from source contracts"""

    # Read the source contracts file
    contracts_path = Path("src/contracts/source_contracts.json")
    assert contracts_path.exists(), "Source contracts file must exist"

    with open(contracts_path, 'r') as f:
        contracts_data = json.load(f)

    # Extract all normative requirements
    all_requirements = []
    for contract in contracts_data.get('contracts', []):
        contract_requirements = contract.get('normative_requirements', [])
        all_requirements.extend(contract_requirements)

    # Verify we have the expected number of requirements
    assert len(all_requirements) == 4, f"Expected 4 requirements, got {len(all_requirements)}"

    # Verify specific requirements are present
    requirement_ids = [req['id'] for req in all_requirements]
    assert 'req-001' in requirement_ids
    assert 'req-002' in requirement_ids
    assert 'req-003' in requirement_ids
    assert 'req-004' in requirement_ids

    # Verify categories are correctly assigned
    categories = [req['category'] for req in all_requirements]
    assert 'structure' in categories
    assert 'resource' in categories

def test_categorize_requirements():
    """Test that requirements are properly categorized"""

    contracts_path = Path("src/contracts/source_contracts.json")
    with open(contracts_path, 'r') as f:
        contracts_data = json.load(f)

    # Extract and categorize requirements
    categorized_requirements = {}
    for contract in contracts_data.get('contracts', []):
        contract_name = contract['name']
        categorized_requirements[contract_name] = {}

        for req in contract.get('normative_requirements', []):
            category = req['category']
            if category not in categorized_requirements[contract_name]:
                categorized_requirements[contract_name][category] = []
            categorized_requirements[contract_name][category].append(req)

    # Verify structure
    assert 'Clock Hierachy Contract' in categorized_requirements
    assert 'Clock Consumption Contract' in categorized_requirements

    # Verify categories exist
    hierarchy_contract = categorized_requirements['Clock Hierachy Contract']
    consumption_contract = categorized_requirements['Clock Consumption Contract']

    assert 'structure' in hierarchy_contract
    assert 'resource' in consumption_contract

if __name__ == "__main__":
    pytest.main([__file__, "-v"])