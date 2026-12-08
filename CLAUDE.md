# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

# 6조 P실무프로젝트: [주제]

## 이 프로젝트
- 공공데이터포털(data.go.kr) API를 한 번 불러 `data/`에 JSON으로 저장하고,
  `index.html`은 그 파일만 읽는다 (화면에서 API를 직접 부르지 않는다).
- 인증키는 `.env`의 `DATA_GO_KR_KEY`에 있다. `.env.example`은 변수 이름만 담은 틀이고, `.env`는 `.gitignore`에 들어 있다.
- 아직 빌드·린트·테스트 도구는 없다. 그런 도구가 생기면 이 파일에 명령을 적는다.

## 꼭 지킬 것
- `.env`는 열지 않는다. 키는 코드가 실행될 때 환경변수로만 읽는다. 인증키를 코드·화면·`data/`의 JSON에 쓰지 않는다. JSON에 저장할 때 요청 URL처럼 키가 든 값은 빼고 저장한다.
- git commit, push는 하지 않는다 (GitHub Desktop에서 사람이 한다).
- API 테스트 호출은 한 번만 한다. 그 결과를 `data/`에 저장한 뒤에는 저장된 파일로 작업한다.
- 화면 아래에 데이터 출처(공공데이터포털, API 이름)를 적는다.
- 확인할 때는 결과코드가 `00`인지 보고, 화면 첫 줄을 원본 JSON의 첫 항목과 대조한다.
