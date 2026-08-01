"""텍스트 카운트 관련 API 엔드포인트."""

from fastapi import APIRouter

from app.schemas.count import CountRequest, CountResponse
from app.services.count import count_text

router = APIRouter(prefix="/api", tags=["count"])


@router.post("/count", response_model=CountResponse)
def count(request: CountRequest) -> CountResponse:
    """입력받은 텍스트의 글자수/문장수를 계산해서 반환한다."""

    return count_text(request.text)
