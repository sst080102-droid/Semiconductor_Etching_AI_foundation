import streamlit as st
import pandas as pd
import joblib
import numpy as np

# 1. 저장된 모델과 데이터 불러오기
model = joblib.load('model.joblib')
df = pd.read_csv('etching_process_data.csv')

# 2. 대시보드 제목 및 레이아웃
st.set_page_config(page_title="반도체 식각 공정 모니터링", layout="wide")
st.title("🏭 반도체 식각(Etching) 공정 실시간 불량 예측 시스템")
st.markdown("---")

# 3. 사이드바: 실시간 센서 수치 입력 (시뮬레이션)
st.sidebar.header("📊 실시간 센서 수치 조정")
temp = st.sidebar.slider("챔버 온도 (Chamber Temp)", 30.0, 50.0, 40.0)
pressure = st.sidebar.slider("챔버 압력 (Pressure)", 10.0, 20.0, 15.0)
gas = st.sidebar.slider("가스 유량 (Gas Flow)", 80.0, 120.0, 100.0)
power = st.sidebar.slider("RF 파워 (RF Power)", 450.0, 550.0, 500.0)
density = st.sidebar.slider("플라즈마 밀도 (Plasma Density)", 8.0, 11.0, 9.5)

# 4. 메인 화면 구성
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("🔍 실시간 불량 예측 결과")
    # 입력받은 수치로 예측 수행
    input_data = np.array([[temp, pressure, gas, power, density]])
    prediction = model.predict(input_data)[0]
    prob = model.predict_proba(input_data)[0][1] # 불량(1)일 확률

    if prediction == 1:
        st.error(f"🚨 위협 감지: 불량 발생 위험도가 매우 높습니다! (확률: {prob*100:.1f}%)")
    else:
        st.success(f"✅ 정상 작동: 현재 공정 상태가 안정적입니다. (불량 확률: {prob*100:.1f}%)")
    
    st.metric("예측된 플라즈마 상태", "Normal" if prediction == 0 else "Anomaly")

with col2:
    st.subheader("📈 주요 공정 변수 중요도")
    st.image('feature_importance.png', use_container_width=True)

# 5. 하단: 전체 공정 데이터 로그 보기
st.markdown("---")
st.subheader("📋 최근 공정 로그 데이터 (Top 10)")
st.dataframe(df.head(10), use_container_width=True)