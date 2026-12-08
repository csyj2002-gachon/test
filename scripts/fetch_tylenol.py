"""의약품개요정보(e약은요) API를 한 번 불러 '타이레놀' 결과를 data/tylenol.json에 저장한다.

- 인증키는 .env의 DATA_GO_KR_KEY에서 읽고, 화면·파일 어디에도 쓰지 않는다.
- 저장하는 JSON에는 요청 URL(키 포함)을 넣지 않는다.

실행: python3 scripts/fetch_tylenol.py
"""
import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = ROOT / ".env"
OUT_FILE = ROOT / "data" / "tylenol.json"

ENDPOINT = "https://apis.data.go.kr/1471000/DrbEasyDrugInfoService/getDrbEasyDrugList"
QUERY_NAME = "타이레놀"


def read_key():
    key = os.environ.get("DATA_GO_KR_KEY")
    if not key and ENV_FILE.exists():
        for line in ENV_FILE.read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line.startswith("DATA_GO_KR_KEY="):
                key = line.split("=", 1)[1].strip().strip('"').strip("'")
                break
    if not key:
        sys.exit("DATA_GO_KR_KEY를 .env에서 찾지 못했습니다.")
    return key


def main():
    key = read_key()
    # 포털의 '인코딩' 키(%가 들어 있음)는 그대로, '디코딩' 키는 인코딩해서 붙인다.
    encoded_key = key if "%" in key else urllib.parse.quote(key, safe="")
    params = urllib.parse.urlencode(
        {"itemName": QUERY_NAME, "type": "json", "pageNo": 1, "numOfRows": 100}
    )
    url = f"{ENDPOINT}?serviceKey={encoded_key}&{params}"

    try:
        with urllib.request.urlopen(url, timeout=30) as resp:
            status = resp.status
            raw = resp.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        # 오류 메시지에 URL(키)이 섞이지 않도록 상태코드만 출력한다.
        sys.exit(f"HTTP 오류: {e.code}")
    except urllib.error.URLError as e:
        sys.exit(f"연결 오류: {type(e.reason).__name__}")

    try:
        data = json.loads(raw)
    except json.JSONDecodeError:
        # 키 오류 등은 XML로 오기도 한다. 응답 앞부분만 보여 준다(키는 응답에 없음).
        sys.exit(f"JSON이 아닌 응답(HTTP {status}): {raw[:300]}")

    data["_meta"] = {
        "source": "식품의약품안전처_의약품개요정보(e약은요), 공공데이터포털(data.go.kr)",
        "query": {"itemName": QUERY_NAME, "pageNo": 1, "numOfRows": 100},
        "fetchedAt": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    }

    OUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUT_FILE.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

    header = data.get("header", {})
    body = data.get("body", {})
    print(f"resultCode={header.get('resultCode')} resultMsg={header.get('resultMsg')}")
    print(f"totalCount={body.get('totalCount')} items={len(body.get('items') or [])}")
    print(f"저장: {OUT_FILE.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
