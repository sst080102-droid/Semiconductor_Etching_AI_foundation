import pandas as pd
import matplotlib.pyplot as plt

# 1. 정규식 경고 해결: 문자열 앞에 r 을 붙여줍니다 (r' \| ')
df = pd.read_csv('error_only.txt', sep=r' \| ', engine='python', header=None, 
                 names=['Time', 'Equipment', 'Status', 'Variable'])

print("🚨 [1단계] 불량 데이터 불러오기 완료")

# 2. 화학공학적 데이터 가공
df['Density_Value'] = df['Variable'].str.replace('Plasma_Density: ', '').astype(float)
print("📊 [2단계] 플라즈마 밀도 수치 추출 완료")

# 3. 간단한 통계 분석
avg_density = df['Density_Value'].mean()
print(f"⚠️ 식각 공정(ETCH-01) 불량 발생 시 플라즈마 밀도 평균: {avg_density}")

# 4. 시각화 및 이미지 파일로 저장하기 (한글 깨짐 방지를 위해 영어로 작성)
plt.figure(figsize=(8, 5))
plt.bar(df['Time'], df['Density_Value'], color='tomato')

# 제목과 축 이름을 영어로 변경했습니다.
plt.title('Plasma Density Trend during ETCH-01 Fault', fontsize=14)
plt.xlabel('Time', fontsize=12)
plt.ylabel('Plasma Density', fontsize=12)

# 다시 저장!
plt.savefig('error_trend.png')
print("📈 [완료] 그래프가 'error_trend.png' 파일로 무사히 저장되었습니다!")