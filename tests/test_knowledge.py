"""지식 베이스 모듈 테스트"""

from korean_info_agent.knowledge import (
    ALL_KNOWLEDGE,
    CATEGORY_LABELS,
    get_all_knowledge_text,
    get_category_knowledge,
)


def test_all_knowledge_has_four_categories():
    assert len(ALL_KNOWLEDGE) == 4
    expected_keys = {"health_insurance", "government_benefits", "tax", "immigration"}
    assert set(ALL_KNOWLEDGE.keys()) == expected_keys


def test_category_labels_match_knowledge_keys():
    assert set(CATEGORY_LABELS.keys()) == set(ALL_KNOWLEDGE.keys())


def test_each_knowledge_base_is_non_empty():
    for key, content in ALL_KNOWLEDGE.items():
        assert len(content.strip()) > 100, f"{key} 지식 베이스가 비어있거나 너무 짧습니다"


def test_health_insurance_contains_key_terms():
    kb = ALL_KNOWLEDGE["health_insurance"]
    assert "Medicaid" in kb
    assert "Medicare" in kb
    assert "Marketplace" in kb
    assert "CHIP" in kb


def test_government_benefits_contains_key_terms():
    kb = ALL_KNOWLEDGE["government_benefits"]
    assert "SNAP" in kb
    assert "WIC" in kb
    assert "SSI" in kb
    assert "Section 8" in kb


def test_tax_contains_key_terms():
    kb = ALL_KNOWLEDGE["tax"]
    assert "ITIN" in kb
    assert "EITC" in kb
    assert "FBAR" in kb
    assert "FATCA" in kb


def test_immigration_contains_key_terms():
    kb = ALL_KNOWLEDGE["immigration"]
    assert "H-1B" in kb
    assert "E-2" in kb
    assert "EB-5" in kb
    assert "DACA" in kb


def test_get_all_knowledge_text_combines_all():
    combined = get_all_knowledge_text()
    for label in CATEGORY_LABELS.values():
        assert label in combined


def test_get_category_knowledge_valid():
    result = get_category_knowledge("tax")
    assert result is not None
    assert "ITIN" in result


def test_get_category_knowledge_invalid():
    result = get_category_knowledge("nonexistent")
    assert result is None
