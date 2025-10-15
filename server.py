from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from openai import OpenAI
import os
from pathlib import Path
from dotenv import load_dotenv
import logging

# 로깅 설정
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# .env 파일 로드
load_dotenv()

app = FastAPI()

# CORS 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# OpenAI 클라이언트 초기화 with default headers for ChatKit Beta
openai_client = OpenAI(
    api_key=os.environ.get("OPENAI_API_KEY"),
    default_headers={"OpenAI-Beta": "chatkit_beta=v1"}
)

# Workflow ID (Agent Builder에서 생성한 workflow ID로 교체 필요)
WORKFLOW_ID = os.environ.get("CHATKIT_WORKFLOW_ID", "your-workflow-id-here")


class RefreshRequest(BaseModel):
    currentClientSecret: str


@app.post("/api/chatkit/session")
async def create_chatkit_session():
    """
    새로운 ChatKit 세션을 생성합니다.
    """
    import httpx

    try:
        logger.info(f"Creating ChatKit session with workflow ID: {WORKFLOW_ID}")

        api_key = os.environ.get("OPENAI_API_KEY")

        # 직접 HTTP 요청으로 ChatKit Beta API 호출 (문서의 TypeScript 예제 참고)
        async with httpx.AsyncClient() as client:
            response = await client.post(
                "https://api.openai.com/v1/chatkit/sessions",
                headers={
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json",
                    "OpenAI-Beta": "chatkit_beta=v1",
                },
                json={
                    "workflow": {"id": WORKFLOW_ID},
                    "user": "demo-user",
                },
                timeout=30.0,
            )

            logger.info(f"ChatKit API response status: {response.status_code}")

            if response.status_code != 200:
                error_text = response.text
                logger.error(f"ChatKit API error: {response.status_code} - {error_text}")
                raise HTTPException(
                    status_code=response.status_code,
                    detail=f"ChatKit API error: {error_text}"
                )

            result = response.json()
            logger.info("ChatKit session created successfully")
            return {"client_secret": result.get("client_secret")}

    except httpx.HTTPError as e:
        logger.error(f"HTTP Error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"HTTP error: {str(e)}")
    except Exception as e:
        logger.error(f"Error creating session: {type(e).__name__}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Failed to create session: {str(e)}")


@app.post("/api/chatkit/refresh")
async def refresh_chatkit_session(request: RefreshRequest):
    """
    기존 ChatKit 세션을 갱신합니다.
    """
    try:
        # 세션 갱신 로직
        # 실제로는 기존 세션을 검증하고 새 토큰을 발급해야 합니다
        session = openai_client.chatkit.sessions.create(
            workflow={"id": WORKFLOW_ID},
            user="demo-user",
        )

        return {"client_secret": session.client_secret}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to refresh session: {str(e)}")


# 정적 파일 제공
@app.get("/")
async def read_root():
    """
    index.html 페이지를 제공합니다.
    """
    return FileResponse("index.html")


if __name__ == "__main__":
    import uvicorn

    # 환경 변수 체크
    if not os.environ.get("OPENAI_API_KEY"):
        print("⚠️  경고: OPENAI_API_KEY 환경 변수가 설정되지 않았습니다.")
        print("   사용법: export OPENAI_API_KEY='your-api-key'")

    if WORKFLOW_ID == "your-workflow-id-here":
        print("⚠️  경고: CHATKIT_WORKFLOW_ID 환경 변수가 설정되지 않았습니다.")
        print("   사용법: export CHATKIT_WORKFLOW_ID='your-workflow-id'")

    print("\n🚀 서버를 시작합니다...")
    print("📍 http://localhost:8000 에서 ChatKit 데모를 확인할 수 있습니다.\n")

    uvicorn.run(app, host="0.0.0.0", port=8000)
