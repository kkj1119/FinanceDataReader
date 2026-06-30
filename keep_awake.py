import requests

# 접속할 스트림릿 앱 주소 (배포 후 부여받은 주소로 수정 필수!)
TARGET_URL = "https://stock-finance.streamlit.app"

# 웹 브라우저처럼 위장하는 헤더
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/91.0.4472.124"
}

try:
    response = requests.get(TARGET_URL, headers=HEADERS)
    if response.status_code == 200:
        print("🟢 접속 성공! 주식 앱을 깨웠습니다.")
    else:
        print(f"🟡 접속 실패. (상태 코드: {response.status_code})")
except Exception as e:
    print(f"🔴 에러 발생: {e}")