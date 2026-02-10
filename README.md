# Titanic Metric - Accuracy

타이타닉 생존 예측 모델의 정확도(Accuracy)를 계산하는 메트릭 평가 도구입니다.

## 📁 파일 설명

### acc.py
정확도를 계산하는 메인 스크립트입니다.
- `accuracy_score()` 함수: 실제값(y_true)과 예측값(y_pred)을 비교하여 정확도를 계산합니다.
- 명령줄 인터페이스를 통해 두 개의 CSV 파일을 입력받아 정확도를 출력합니다.
- CSV 파일의 두 번째 컬럼(Survived)을 사용하여 계산합니다.

### y_true.csv
실제 생존 여부 레이블 데이터입니다.
- 형식: `PassengerId,Survived`
- Survived: 0 (사망) 또는 1 (생존)
- 총 418개의 테스트 데이터

### y_prev.csv
모델의 예측 결과 데이터입니다.
- 형식: `PassengerId,Survived`
- Survived: 0 (사망 예측) 또는 1 (생존 예측)
- y_true.csv와 동일한 PassengerId 순서를 가짐

## 🚀 사용 방법

### 기본 사용법

```bash
python acc.py <ground_truth.csv> <prediction.csv>
```

### 예제

```bash
python acc.py y_true.csv y_prev.csv
```

**출력 결과:**
```
Accuracy: 0.973747
```

## 📊 검증 결과

이 저장소의 y_prev.csv 파일로 계산한 정확도와 실제 메트릭 계산 결과가 일치합니다:

| 항목 | 값 |
|------|------|
| 예상 정확도 | 0.973747 |
| 계산된 정확도 | 0.973747 |
| 상태 | ✅ 일치 |

### 검증 방법

```bash
# 메트릭 계산 실행
python acc.py y_true.csv y_prev.csv

# 출력: Accuracy: 0.973747
```

정확도 97.37%는 418개의 테스트 샘플 중 407개를 정확하게 예측했음을 의미합니다.

## 📋 요구사항

- Python 3.x
- pandas

### 설치

```bash
pip install pandas
```

## 🧮 정확도 계산 방식

정확도(Accuracy)는 다음과 같이 계산됩니다:

```
Accuracy = (올바르게 예측한 샘플 수) / (전체 샘플 수)
```

코드로 표현하면:
```python
correct = (y_true == y_pred).sum()
accuracy = correct / len(y_true)
```

## 📝 라이선스

이 프로젝트는 교육 목적으로 제공됩니다.

## 🔗 관련 링크

- [Kaggle Titanic Competition](https://www.kaggle.com/c/titanic)
