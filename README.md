# 🏭 반도체 식각 공정 이상 탐지 및 불량 예측 시스템
> **Semiconductor Etching Process Anomaly Detection & Defect Prediction**

화학공학적 도메인 지식과 머신러닝 기술을 결합하여, 식각(Etching) 공정 중 발생하는 센서 데이터를 분석하고 웨이퍼의 불량 여부를 실시간으로 예측하는 프로젝트입니다.

## 📌 1. 프로젝트 개요
- **배경**: 반도체 공정 내 방대한 로그 데이터에서 핵심 변수를 추출하여 수율 저하를 방지하고자 함.
- **목표**: 리눅스(WSL) 환경에서 데이터 파이프라인을 구축하고, AI 모델을 통해 공정 불량 원인을 파악함.

## 🛠️ 2. 기술 스택 (Tech Stack)
- **Environment**: Linux (Ubuntu/WSL2), Git
- **Language**: Python 3.x
- **Libraries**: Pandas, Scikit-learn, Matplotlib, Seaborn, Streamlit
- **Model**: Random Forest Classifier

## 📊 3. 주요 분석 내용
- **ETL 파이프라인**: 리눅스 CLI를 활용한 대용량 로그 데이터 전처리 및 정제.
- **AI 모델링**: 99% 이상의 정확도로 웨이퍼 불량 여부 분류.
- **도메인 해석**: 변수 중요도(Feature Importance) 분석 결과, **Plasma Density**가 불량의 핵심 인자임을 규명.

## 🖥️ 4. 대시보드 미리보기
- **Streamlit**을 활용하여 공정 엔지니어가 실시간으로 센서 수치를 조정하며 불량 확률을 시뮬레이션할 수 있는 웹 UI 구현.

---
**Contact**: [본인 이메일 주소]