"""텍스트 카운트 API의 요청/응답 데이터 모델."""

from pydantic import BaseModel, Field


class CountRequest(BaseModel):
    """글자수/문장수 계산을 요청할 때 사용하는 모델."""

    text: str = Field(default="", description="카운트할 원본 텍스트")


class CountResponse(BaseModel):
    """글자수/문장수 계산 결과 모델."""

    char_count: int = Field(description="공백을 포함한 전체 글자수")
    char_count_no_space: int = Field(description="공백을 제외한 글자수")
    sentence_count: int = Field(description="문장 종결부호(.!?) 기준 문장수")
