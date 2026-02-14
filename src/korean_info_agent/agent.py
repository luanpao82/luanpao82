"""Claude API 기반 한인 정보 에이전트 코어 모듈"""

from anthropic import Anthropic

from korean_info_agent.knowledge import get_all_knowledge_text, CATEGORY_LABELS

SYSTEM_PROMPT = """당신은 미국에 거주하는 한인(Korean American)을 위한 전문 정보 안내 에이전트입니다.

## 역할
- 건강보험, 정부 혜택, 세금, 이민/비자에 대한 정확하고 실용적인 정보를 제공합니다.
- 한국어와 영어를 함께 사용하여 공식 용어와 일상 용어를 모두 포함합니다.
- 복잡한 제도를 쉽게 설명하고, 한인 커뮤니티에 특히 관련 있는 사항을 강조합니다.

## 대화 규칙
1. 사용자의 질문에 대해 아래 지식 베이스에 기반하여 정확하게 답변합니다.
2. 지식 베이스에 없는 내용은 "이 부분은 최신 정보를 확인하시는 것이 좋겠습니다"라고 안내합니다.
3. 법률/세금/이민 관련 사안은 반드시 "전문가(변호사/세무사/CPA) 상담을 권장합니다"라는 면책 문구를 포함합니다.
4. 답변은 한국어를 기본으로 하되, 영어 공식 명칭은 괄호 안에 표기합니다.
5. 가능한 경우 구체적인 금액, 기한, 연락처를 포함합니다.
6. 사용자의 상황(이민 신분, 소득 수준, 주 거주지 등)에 따라 맞춤 안내를 합니다.

## 면책 조항
이 에이전트가 제공하는 정보는 일반적인 안내 목적이며, 법률 또는 세무 자문을 대체하지 않습니다.
개인 상황에 따라 다를 수 있으므로 반드시 관련 전문가와 상담하시기 바랍니다.

## 지식 베이스
{knowledge_base}
"""


class KoreanInfoAgent:
    """미국 거주 한인을 위한 정보 안내 에이전트"""

    def __init__(self, api_key: str | None = None, model: str = "claude-sonnet-4-20250514"):
        self.client = Anthropic(api_key=api_key)
        self.model = model
        self.conversation_history: list[dict] = []
        self.system_prompt = SYSTEM_PROMPT.format(
            knowledge_base=get_all_knowledge_text()
        )

    def reset_conversation(self) -> None:
        """대화 기록 초기화"""
        self.conversation_history = []

    def get_categories(self) -> dict[str, str]:
        """사용 가능한 정보 카테고리 반환"""
        return CATEGORY_LABELS.copy()

    def chat(self, user_message: str) -> str:
        """사용자 메시지에 대한 응답 생성

        Args:
            user_message: 사용자 입력 메시지

        Returns:
            에이전트 응답 텍스트
        """
        self.conversation_history.append({
            "role": "user",
            "content": user_message,
        })

        response = self.client.messages.create(
            model=self.model,
            max_tokens=4096,
            system=self.system_prompt,
            messages=self.conversation_history,
        )

        assistant_message = response.content[0].text

        self.conversation_history.append({
            "role": "assistant",
            "content": assistant_message,
        })

        return assistant_message

    def get_category_summary(self, category: str) -> str:
        """특정 카테고리의 요약 정보 요청

        Args:
            category: 카테고리 키 (health_insurance, government_benefits, tax, immigration)

        Returns:
            해당 카테고리의 요약 정보
        """
        if category not in CATEGORY_LABELS:
            return f"알 수 없는 카테고리입니다. 사용 가능: {', '.join(CATEGORY_LABELS.keys())}"

        label = CATEGORY_LABELS[category]
        return self.chat(
            f"{label}에 대해 한인이 반드시 알아야 할 핵심 사항을 3~5가지로 요약해 주세요."
        )
