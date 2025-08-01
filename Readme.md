# Metric Comparator
> 한 눈에 실험 결과를 정리하고, 정확하게 비교할 수 있는 데이터 분석 도구 입니다.

## 제작 목적
경진 대회의 실험 결과물을 한눈에 비교하여 원활한 의사소통에 기여하고자 제작했습니다.

## 이럴 떄 사용하세요
- 경진대회에서 사용되는 평가 지표를 여러 개 보고 싶을 때
- 여러 개의 숫자로 된 데이터 결과를 한눈에 보고 싶을 때
- 데이터를 시각화한 결과를 활용하고 협업할 때 활용하고 싶을 때

## 사용 기술
| 항목 | 설명 |
|------|------|
| Python 3.9+ | 전체 앱 실행 |
| Streamlit | 인터랙티브 웹 대시보드 |
| Pandas | 실험 결과 데이터 처리 |
| Matplotlib | 그래프 시각화 |
| NanumGothic | 한글 시각화를 위한 폰트 적용 |

## 실행방법
- 해당 git을 clone합니다.
- 가상환경을 설치한 뒤, (python은 최소 3.9이상을 권장합니다.) 라이브러리를 설치합니다.
```
pip install -r requirements.txt
```
- 다음을 입력하여 streamlit을 실행합니다.
```
streamlit run graph_creator.py
```

## 코드 최적화 방법
사용자의 상황에 맞게 그래프를 비교하고 싶을 경우, main()함수에 있는 다음의 코드를 수정해 주세요.
```
metric_names = ['Accuracy', 'Exact_Match', 'ROUGE-1', 'bertscore', 'bleurt']
```
