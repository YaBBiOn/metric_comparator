import streamlit as st
import pandas as pd
import numpy as np
import matplotlib
import matplotlib.pyplot as plt
import matplotlib.font_manager as fm


def set_font():
    """한글 깨짐 방지를 위한 폰트 설정"""
    font_path = "./NanumGothic.otf"
    fontprop = fm.FontProperties(fname=font_path)
    matplotlib.rc('font', family=fontprop.get_name())
    matplotlib.rcParams['axes.unicode_minus'] = False


def draw_bar_chart(df, metric_names, ymin=None, ymax=None):
    """입력된 데이터프레임을 바탕으로 막대그래프를 그리는 함수"""
    fig, ax = plt.subplots(figsize=(10, 5))
    bar_width = 0.15
    x = np.arange(len(metric_names))

    for idx in range(len(df)):
        offset = (idx - (len(df) - 1) / 2) * bar_width
        ax.bar(x + offset, df.iloc[idx], width=bar_width, label=df.index[idx])

    if ymin is not None and ymax is not None:
        ax.set_ylim(ymin, ymax)
    elif ymin is not None:
        ax.set_ylim(bottom=ymin)
    elif ymax is not None:
        ax.set_ylim(top=ymax)

    ax.set_title("Metric Comparison")
    ax.set_ylabel("Score")
    ax.set_xticks(x)
    ax.set_xticklabels(metric_names)
    ax.legend()
    ax.grid(True, axis='y')

    st.pyplot(fig)


def main():
    '''streamlit 실행을 위한 메인함수'''
    st.set_page_config(page_title="Graph Creator", layout="centered")
    set_font()

    st.title("한눈에 경진대회 결과 보기 앱")
    st.markdown("동일한 평가지표에 대하여 최대 3개의 내용까지 비교 가능합니다.")

    num_graphs = st.number_input("몇 개의 그래프를 띄울건지 골라주세요. (최대 3개)", min_value=1, max_value=3, value=1)
    metric_names = ['Accuracy', 'Exact_Match', 'ROUGE-1', 'bertscore', 'bleurt'] # 이곳을 수정해주세요. 
    graph_inputs = [{} for _ in range(num_graphs)]

    st.subheader("모든 항목에 값을 입력해주세요.")
    cols = st.columns(num_graphs)
    for i in range(num_graphs):
        with cols[i]:
            st.markdown(f"**그래프 {i+1}**")
            for metric in metric_names:
                key = f"{metric}_{i}"
                val = st.number_input(metric, format="%.6f", key=key)
                graph_inputs[i][metric] = val

    use_ymin = st.checkbox("Y축 최소값 수동 설정")
    ymin = st.number_input("Y축 최소값", format="%.1f", step=1.0) if use_ymin else None

    use_ymax = st.checkbox("Y축 최대값 수동 설정")
    ymax = st.number_input("Y축 최대값", format="%.1f", step=1.0) if use_ymax else None

    if st.button("그래프 그리기"):
        all_filled = all(all(value != 0.0 for value in g.values()) for g in graph_inputs)

        if not all_filled:
            st.error("작동 불가: 모든 그래프의 모든 값을 입력해야 합니다.")
        else:
            df_list = [pd.DataFrame([g]) for g in graph_inputs]
            df = pd.concat(df_list, ignore_index=True)
            df.index = [f"Graph {i+1}" for i in range(len(df_list))]

            st.subheader("그래프 시각화")
            draw_bar_chart(df, metric_names, ymin, ymax)


if __name__ == "__main__":
    main()
