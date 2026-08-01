# 텍스트카운트웹
- 웹상에서입력받은텍스트글자수, 문장수카운트

## 기술스택
- Python 3.12 / Uvicorn / FastAPI 
- 패키지관리: uv (pip 사용안함)
- Frontend :  HTML5, Vanilla JavaScript, CSS3

## 프로젝트구조
- Frontend/           :  화면관련파일
- Backend             :  격리된파이썬환경
     app/main.py     :  FastAPI진입점
     app/routers/     :  API 엔드포인트(백엔드관문)
     app/schemas/   :  Pydantic데이터모델(요청전/응답후검증)
     app/services/    :  비즈니스로직
## 규칙
- 현재폴더에가상환경을만들고활성화한후개발환경을구성하고 가상환경적정성을확인후개발진행한다

## 모든설명과주석은한국어로작성한다