# Korean American Info Agent (한인 필수 정보 안내 에이전트)

미국에 거주하는 한인을 위한 필수 정보 안내 AI 에이전트입니다. Claude API를 사용하여 건강보험, 정부 혜택, 세금, 이민/비자에 대한 정보를 한국어로 제공합니다.

## 정보 카테고리

| 카테고리 | 주요 내용 |
|---------|----------|
| 건강보험 (Health Insurance) | Marketplace/오바마케어, Medicaid, Medicare, CHIP |
| 정부 혜택 (Government Benefits) | SNAP, WIC, SSI, TANF, Section 8, LIHEAP |
| 세금 (Tax) | 소득세, ITIN, EITC, FBAR/FATCA, 자영업세, 한미 조세조약 |
| 이민/비자 (Immigration) | 비이민비자(H-1B, E-2, F-1), 영주권, 시민권, DACA |

## 설치

```bash
pip install -e .
```

## 설정

Anthropic API 키가 필요합니다.

```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

또는 프로젝트 루트에 `.env` 파일을 생성하세요:

```
ANTHROPIC_API_KEY=your-api-key-here
```

## 사용법

### CLI 실행

```bash
korean-info
```

또는:

```bash
python -m korean_info_agent.cli
```

### CLI 명령어

- `/categories` - 카테고리 목록 보기
- `/reset` - 대화 초기화
- `/quit` - 종료

### Python에서 사용

```python
from korean_info_agent.agent import KoreanInfoAgent

agent = KoreanInfoAgent()

# 대화
response = agent.chat("메디케이드 자격 조건이 어떻게 되나요?")
print(response)

# 카테고리 요약
summary = agent.get_category_summary("health_insurance")
print(summary)
```

## 테스트

```bash
pip install -e ".[dev]"
python -m pytest tests/ -v
```

## 면책 조항

이 에이전트가 제공하는 정보는 일반적인 안내 목적이며, 법률 또는 세무 자문을 대체하지 않습니다. 개인 상황에 따라 다를 수 있으므로 반드시 관련 전문가(변호사, 세무사, CPA)와 상담하시기 바랍니다.
