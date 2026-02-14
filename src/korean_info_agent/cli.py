"""CLI 인터페이스 - 대화형 한인 정보 에이전트"""

import os
import sys

from dotenv import load_dotenv

from korean_info_agent.agent import KoreanInfoAgent

WELCOME_MESSAGE = """
╔══════════════════════════════════════════════════════════════╗
║          미국 거주 한인 필수 정보 안내 에이전트                ║
║      Korean American Essential Information Agent             ║
╚══════════════════════════════════════════════════════════════╝

안녕하세요! 미국에 거주하는 한인을 위한 정보 안내 에이전트입니다.

다음 카테고리에 대해 질문하실 수 있습니다:
  1. 건강보험 (Health Insurance)
  2. 정부 혜택 (Government Benefits)
  3. 세금 (Tax)
  4. 이민/비자 (Immigration)

명령어:
  /categories  - 카테고리 목록 보기
  /reset       - 대화 초기화
  /quit        - 종료

예시 질문:
  "메디케이드 자격 조건이 어떻게 되나요?"
  "ITIN이 뭔가요? SSN이 없어도 세금 신고할 수 있나요?"
  "E-2 비자로 영주권 신청이 가능한가요?"
  "SNAP 혜택을 받으면 영주권 심사에 영향이 있나요?"

※ 이 에이전트의 정보는 일반 안내 목적이며, 전문가 상담을 대체하지 않습니다.
"""

CATEGORY_DETAILS = """
카테고리 목록:
  1. 건강보험 (Health Insurance)
     - Marketplace/오바마케어, Medicaid, Medicare, CHIP
  2. 정부 혜택 (Government Benefits)
     - SNAP, WIC, SSI, TANF, Section 8, LIHEAP
  3. 세금 (Tax)
     - 소득세, ITIN, EITC, FBAR/FATCA, 자영업세
  4. 이민/비자 (Immigration)
     - 비이민비자(H-1B, E-2, F-1 등), 영주권, 시민권, DACA
"""


def main() -> None:
    """CLI 메인 진입점"""
    load_dotenv()

    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        print("오류: ANTHROPIC_API_KEY 환경 변수가 설정되지 않았습니다.")
        print("  export ANTHROPIC_API_KEY='your-api-key'")
        print("  또는 .env 파일에 ANTHROPIC_API_KEY=your-api-key 추가")
        sys.exit(1)

    agent = KoreanInfoAgent(api_key=api_key)

    print(WELCOME_MESSAGE)

    while True:
        try:
            user_input = input("\n🗨️  질문: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\n\n감사합니다. 안녕히 가세요! 👋")
            break

        if not user_input:
            continue

        if user_input.lower() in ("/quit", "/exit", "/q"):
            print("\n감사합니다. 안녕히 가세요! 👋")
            break

        if user_input.lower() == "/reset":
            agent.reset_conversation()
            print("대화가 초기화되었습니다.")
            continue

        if user_input.lower() == "/categories":
            print(CATEGORY_DETAILS)
            continue

        try:
            print("\n⏳ 답변을 생성하고 있습니다...\n")
            response = agent.chat(user_input)
            print(f"📋 답변:\n{response}")
        except Exception as e:
            print(f"\n❌ 오류가 발생했습니다: {e}")
            print("   네트워크 연결 또는 API 키를 확인해 주세요.")


if __name__ == "__main__":
    main()
