"""텍스트 글자수/문장수 계산 비즈니스 로직."""

import re

from app.schemas.count import CountResponse

# 마침표, 물음표, 느낌표를 문장 종결부호로 간주한다.
_SENTENCE_END_PATTERN = re.compile(r"[.!?]+")


def count_text(text: str) -> CountResponse:
    """입력 텍스트의 글자수와 문장수를 계산한다."""

    char_count = len(text)
    char_count_no_space = len(re.sub(r"\s", "", text))

    stripped = text.strip()
    if not stripped:
        sentence_count = 0
    else:
        # 종결부호로 텍스트를 나눈 뒤, 빈 조각을 제외하고 문장 수를 센다.
        fragments = [
            fragment
            for fragment in _SENTENCE_END_PATTERN.split(stripped)
            if fragment.strip()
        ]
        # 종결부호가 하나도 없으면 텍스트 전체를 한 문장으로 취급한다.
        sentence_count = len(fragments) if fragments else 1

    return CountResponse(
        char_count=char_count,
        char_count_no_space=char_count_no_space,
        sentence_count=sentence_count,
    )
