import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

print("🔄 1. 공정 데이터를 불러오는 중...")
df = pd.read_csv('etching_process_data.csv')

# 분석에 사용할 공정 변수(X)와 맞출 정답(y: 불량 여부)을 분리합니다.
# Timestamp와 Equipment_ID는 단순 식별자이므로 학습에서 제외합니다.
features = ['Chamber_Temp', 'Chamber_Pressure', 'Gas_Flow_Rate', 'RF_Power', 'Plasma_Density']
X = df[features]
y = df['Defect']

print("✂️ 2. 데이터를 학습용(80%)과 테스트용(20%)으로 나누는 중...")
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("🤖 3. 랜덤 포레스트(Random Forest) AI 모델 학습 시작!")
# 100개의 의사결정 나무를 만들어 숲(Forest)을 구성합니다.
model = RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1)
model.fit(X_train, y_train)

# 학습되지 않은 테스트 데이터로 시험을 봅니다.
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)
print(f"🎯 [학습 완료] AI의 불량 예측 정확도: {accuracy * 100:.2f}%\n")

print("🔍 4. 공정 불량에 가장 큰 영향을 미친 핵심 변수(Feature Importance) 추출")
# AI가 어떤 변수를 가장 중요하게 보고 불량을 판단했는지 점수를 매깁니다.
importances = model.feature_importances_
importance_df = pd.DataFrame({'Feature': features, 'Importance': importances})
importance_df = importance_df.sort_values(by='Importance', ascending=False)

print(importance_df)
print("-" * 50)

# 5. 결과를 직관적으로 볼 수 있게 그래프로 그려서 파일로 저장합니다.
plt.figure(figsize=(10, 6))
sns.barplot(x='Importance', y='Feature', data=importance_df, palette='viridis')
plt.title('Feature Importance for Defect Prediction (Random Forest)', fontsize=15)
plt.xlabel('Importance Score', fontsize=12)
plt.ylabel('Process Variables', fontsize=12)
plt.tight_layout()

# 리눅스 환경이므로 이미지 파일로 저장
plt.savefig('feature_importance.png')
print("📈 [완료] 변수 중요도 분석 그래프가 'feature_importance.png'로 저장되었습니다!")
import joblib
# 학습된 모델을 파일로 저장합니다.
joblib.dump(model, 'model.joblib')
print("💾 [저장 완료] AI 모델이 'model.joblib'으로 저장되었습니다.")