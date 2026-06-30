import streamlit as st # 웹 화면을 그려주는 스트림릿 라이브러리
import FinanceDataReader as fdr # 주식 데이터를 가져오는 라이브러리
import pandas as pd # 데이터를 표 형태로 예쁘게 다루기 위한 라이브러리

# [1] 웹 페이지의 기본 설정 (브라우저 탭 이름, 넓은 화면 등)
st.set_page_config(page_title="글로벌 주식 Top 20", layout="wide")

# [2] 화면 최상단에 보여줄 큰 제목
st.title("📈 매일 업데이트되는 국내/해외 주식 Top 20")
st.write("한국(KRX)과 미국(NASDAQ)의 상위 20개 종목을 실시간으로 조회합니다.")

# [3] 데이터 불러오기 함수 만들기 (캐싱 기능 사용)
# @st.cache_data를 붙이면, 누군가 접속할 때마다 매번 주식 데이터를 새로 다운받지 않고
# 한 번 받아둔 데이터를 기억(캐싱)해서 화면을 훨씬 빠르게 띄워줍니다.
@st.cache_data(ttl=3600) # ttl=3600은 1시간(3600초)마다만 데이터를 새로고침하라는 뜻입니다.
def load_stock_data(market_name):
    # fdr.StockListing()은 해당 시장의 상장 종목 목록을 엑셀 표(데이터프레임)처럼 가져옵니다.
    df = fdr.StockListing(market_name)
    
    # 가져온 데이터가 너무 많으므로, 상위 20개(head(20))만 잘라냅니다.
    # (일반적으로 상장 목록은 시가총액이나 거래량 등 주요 순위대로 정렬되어 내려옵니다.)
    top_20_df = df.head(20)
    
    # 사용자에게 보여줄 핵심 열(기호, 이름, 현재가 등)만 선택합니다.
    # 시장(한국/미국)에 따라 제공되는 데이터 열 이름이 약간 다르므로 구분해 줍니다.
    if market_name == 'KRX':
        # 한국 주식: 종목코드, 종목명, 현재가, 등락률
        return top_20_df[['Code', 'Name', 'Close', 'ChagesRatio']]
    else:
        # 미국 주식: 종목기호, 종목명, 산업군
        return top_20_df[['Symbol', 'Name', 'Industry']]

# [4] 화면을 반으로 나누어 왼쪽엔 국내, 오른쪽엔 해외 주식을 보여줍니다.
# st.columns(2)를 쓰면 화면을 정확히 5:5 비율의 두 칸으로 나눕니다.
col1, col2 = st.columns(2)

# 왼쪽 칸(col1)에 내용 채우기
with col1:
    st.subheader("🇰🇷 국내 주식 (KRX)")
    with st.spinner('국내 주식 데이터를 불러오는 중...'): # 로딩 빙글빙글 효과
        krx_data = load_stock_data('KRX')
        # st.dataframe()을 쓰면 엑셀 표처럼 예쁘게 화면에 그려줍니다.
        st.dataframe(krx_data, use_container_width=True)

# 오른쪽 칸(col2)에 내용 채우기
with col2:
    st.subheader("🇺🇸 해외 주식 (NASDAQ)")
    with st.spinner('해외 주식 데이터를 불러오는 중...'):
        nasdaq_data = load_stock_data('NASDAQ')
        st.dataframe(nasdaq_data, use_container_width=True)