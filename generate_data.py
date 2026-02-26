import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# 1. 생성할 데이터 개수 설정 (1만 개)
num_samples = 10000

# 2. 기준 시간 설정 (2026년 1월 1일부터 1분 간격으로 데이터 수집 가정)
start_time = datetime(2026, 1, 1, 8, 0, 0)
timestamps = [start_time + timedelta(minutes=i) for i in range(num_samples)]

# 3. 장비 ID 랜덤 배정
equipment_ids = np.random.choice(['ETCH-01', 'ETCH-02', 'ETCH-03'], num_samples)

# 4. 정상 공정 데이터 생성 (정규분포 활용)
# 화학공학 도메인: 식각 공정의 주요 변수들
np.random.seed(42) # 결과 고정을 위한 시드 설정
chamber_temp = np.random.normal(loc=40.0, scale=1.5, size=num_samples)     # 챔버 온도 (섭씨)
chamber_pressure = np.random.normal(loc=15.0, scale=0.5, size=num_samples) # 챔버 압력 (mTorr)
gas_flow_rate = np.random.normal(loc=100.0, scale=2.0, size=num_samples)   # 반응 가스 유량 (sccm)
rf_power = np.random.normal(loc=500.0, scale=5.0, size=num_samples)        # RF 파워 (W)

# 5. 불량(Defect) 시나리오 주입 및 플라즈마 밀도 계산
# 가설: RF 파워가 비정상적으로 높고 가스 유량이 부족하면 플라즈마가 불안정해져 불량이 발생함
plasma_density = np.zeros(num_samples)
defect_label = np.zeros(num_samples, dtype=int)

for i in range(num_samples):
    # 인위적으로 5% 확률로 설비 이상(Anomaly) 상황 발생
    if np.random.rand() < 0.05:
        rf_power[i] += np.random.uniform(20, 40)       # 파워 급증
        gas_flow_rate[i] -= np.random.uniform(10, 20)  # 가스 유량 감소
        
    # 플라즈마 밀도는 RF 파워와 가스 유량에 영향을 받는다고 수식화 (화공 지식 반영)
    # 정상일 땐 약 9.0 ~ 10.0 사이, 이상이 생기면 수치가 크게 튐
    plasma_density[i] = (rf_power[i] * 0.015) + (gas_flow_rate[i] * 0.02) + np.random.normal(0, 0.2)
    
    # 플라즈마 밀도가 10.0을 초과하거나 8.5 미만으로 떨어지면 웨이퍼 불량(1) 처리
    if plasma_density[i] > 10.0 or plasma_density[i] < 8.5:
        defect_label[i] = 1

# 6. 데이터프레임 조립
data = {
    'Timestamp': timestamps,
    'Equipment_ID': equipment_ids,
    'Chamber_Temp': np.round(chamber_temp, 2),
    'Chamber_Pressure': np.round(chamber_pressure, 2),
    'Gas_Flow_Rate': np.round(gas_flow_rate, 2),
    'RF_Power': np.round(rf_power, 2),
    'Plasma_Density': np.round(plasma_density, 2),
    'Defect': defect_label
}

df = pd.DataFrame(data)

# 7. CSV 파일로 저장
file_name = 'etching_process_data.csv'
df.to_csv(file_name, index=False)

print(f"✅ 총 {num_samples}개의 가상 공정 데이터가 '{file_name}'로 무사히 생성되었습니다!")
print("-" * 50)
print("상위 5개 데이터 미리보기:")
print(df.head())
print("-" * 50)
print(f"불량(Defect=1) 데이터 개수: {df['Defect'].sum()}개")