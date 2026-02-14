"""미국 거주 한인을 위한 정보 지식 베이스"""

from korean_info_agent.knowledge.health_insurance import HEALTH_INSURANCE_KB
from korean_info_agent.knowledge.government_benefits import GOVERNMENT_BENEFITS_KB
from korean_info_agent.knowledge.tax import TAX_KB
from korean_info_agent.knowledge.immigration import IMMIGRATION_KB

ALL_KNOWLEDGE = {
    "health_insurance": HEALTH_INSURANCE_KB,
    "government_benefits": GOVERNMENT_BENEFITS_KB,
    "tax": TAX_KB,
    "immigration": IMMIGRATION_KB,
}

CATEGORY_LABELS = {
    "health_insurance": "건강보험 (Health Insurance)",
    "government_benefits": "정부 혜택 (Government Benefits)",
    "tax": "세금 (Tax)",
    "immigration": "이민/비자 (Immigration)",
}


def get_all_knowledge_text() -> str:
    """모든 카테고리의 지식 베이스를 하나의 텍스트로 결합"""
    sections = []
    for key, label in CATEGORY_LABELS.items():
        sections.append(f"## {label}\n\n{ALL_KNOWLEDGE[key]}")
    return "\n\n---\n\n".join(sections)


def get_category_knowledge(category: str) -> str | None:
    """특정 카테고리의 지식 베이스 반환"""
    return ALL_KNOWLEDGE.get(category)
