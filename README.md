# ChatKit 데모 페이지

OpenAI ChatKit을 임베드한 간단한 테스트 웹페이지입니다.

## 필요 사항

- Python 3.8 이상
- OpenAI API 키
- Agent Builder에서 생성한 Workflow ID

## 설정 방법

### 1. 환경 설정

```bash
# 가상환경 생성 (선택사항)
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 필요한 패키지 설치
pip install -r requirements.txt
```

### 2. 환경 변수 설정

`.env.example` 파일을 복사하여 `.env` 파일을 생성합니다:

```bash
cp .env.example .env
```

`.env` 파일을 열어서 다음 값들을 설정합니다:

```
OPENAI_API_KEY=sk-your-actual-api-key
CHATKIT_WORKFLOW_ID=wf_your-workflow-id
```

### 3. Workflow 생성

1. [OpenAI Agent Builder](https://platform.openai.com/agents)에 접속
2. 새로운 agent workflow를 생성
3. workflow ID를 복사하여 `.env` 파일에 설정

### 4. 서버 실행

```bash
python server.py
```

또는 환경 변수를 직접 전달:

```bash
OPENAI_API_KEY=your-api-key CHATKIT_WORKFLOW_ID=your-workflow-id python server.py
```

### 5. 브라우저에서 확인

브라우저에서 http://localhost:8000 을 열어 ChatKit 데모를 확인할 수 있습니다.

## 파일 구조

```
chatkit-demo/
├── index.html          # ChatKit이 임베드된 프론트엔드 페이지
├── server.py          # FastAPI 백엔드 서버
├── requirements.txt   # Python 의존성 패키지
├── .env.example       # 환경 변수 템플릿
└── README.md          # 이 파일
```

## 주요 기능

- ChatKit 세션 생성 및 관리
- 클라이언트 토큰 발급
- 세션 갱신 지원
- 반응형 UI 디자인

## API 엔드포인트

### POST /api/chatkit/session
새로운 ChatKit 세션을 생성합니다.

**응답:**
```json
{
  "client_secret": "cs_..."
}
```

### POST /api/chatkit/refresh
기존 ChatKit 세션을 갱신합니다.

**요청:**
```json
{
  "currentClientSecret": "cs_..."
}
```

**응답:**
```json
{
  "client_secret": "cs_..."
}
```

## 문제 해결

### ChatKit이 로드되지 않을 때
- 브라우저 콘솔에서 에러 메시지 확인
- 백엔드 서버가 실행 중인지 확인
- OPENAI_API_KEY와 CHATKIT_WORKFLOW_ID가 올바르게 설정되었는지 확인

### API 키 에러
- OpenAI API 키가 유효한지 확인
- API 키에 ChatKit 사용 권한이 있는지 확인

### Workflow 에러
- Agent Builder에서 workflow가 제대로 생성되었는지 확인
- Workflow ID가 올바르게 복사되었는지 확인

## 참고 자료

- [ChatKit 공식 문서](https://openai.github.io/chatkit-python)
- [ChatKit Python SDK](https://github.com/openai/chatkit-python)
- [ChatKit JS SDK](https://github.com/openai/chatkit-js)
- [Agent Builder 가이드](https://platform.openai.com/docs/guides/agent-builder)
- [ChatKit 플레이그라운드](https://chatkit.studio/playground)

## 라이선스

이 데모는 학습 및 테스트 목적으로 제공됩니다.
