# Document Embedding API

문서를 벡터화하여 PostgreSQL 데이터베이스에 저장하는 FastAPI 기반 임베딩 서비스입니다.

## 프로젝트 개요

이 프로젝트는 다양한 형식의 문서를 읽어 벡터 임베딩으로 변환하고, pgvector를 활용한 PostgreSQL 데이터베이스에 저장하는 API 서비스입니다. 문서의 의미론적 검색과 유사도 기반 검색을 위한 기반 시스템으로 활용할 수 있습니다.

## 주요 기능

- **다양한 문서 형식 지원**
  - PDF (.pdf)
  - Microsoft Word (.docx, .doc)
  - 텍스트 파일 (.txt, .md)
  - 한글 문서 (.hwp)

- **문서 처리**
  - 문서를 청크(chunk) 단위로 분할
  - Sentence Transformers를 이용한 텍스트 임베딩 생성
  - 벡터 데이터를 PostgreSQL에 저장

- **데이터베이스**
  - PostgreSQL with pgvector 확장
  - SQLAlchemy ORM 사용
  - 환경 변수를 통한 DB 설정 관리

## 기술 스택

### Backend Framework
- **FastAPI**: 고성능 웹 API 프레임워크
- **Uvicorn**: ASGI 서버

### Database
- **PostgreSQL**: 메인 데이터베이스
- **pgvector**: 벡터 데이터 저장 및 검색
- **SQLAlchemy**: ORM

### AI/ML
- **Sentence Transformers**: 문서 임베딩 생성 (all-MiniLM-L6-v2 모델)
- **LangChain**: 문서 처리 및 텍스트 분할

### Document Processing
- **PyPDF**: PDF 문서 처리
- **python-docx**: Word 문서 처리
- **olefile**: HWP 문서 처리

## 프로젝트 구조

```
FastAPI/
├── main.py                 # FastAPI 애플리케이션 진입점
├── database.py            # 데이터베이스 연결 설정
├── requirements.txt       # 프로젝트 의존성
├── .env                  # 환경 변수 (DB 설정)
├── models/              # 데이터베이스 모델
│   ├── model.py        # Model 테이블 정의
│   └── source.py       # Source 테이블 정의 (벡터 데이터)
├── routers/            # API 라우터
│   └── embedding.py    # 임베딩 관련 엔드포인트
├── service/            # 비즈니스 로직 서비스
```

## API 엔드포인트

### `GET /`
- 서버 상태 확인

### `POST /embed/save_embedding`
- `docu/` 디렉토리의 모든 문서를 읽어 벡터화
- 문서를 청크로 분할하여 임베딩 생성
- 생성된 벡터 데이터를 데이터베이스에 저장
