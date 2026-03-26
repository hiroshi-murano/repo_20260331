import streamlit as st
import pandas as pd
import numpy as np

st.title("Streamlit サンプルアプリ")

# サイドバー
st.sidebar.header("設定")
num_points = st.sidebar.slider("データ点数", min_value=10, max_value=200, value=50)
chart_type = st.sidebar.selectbox("グラフの種類", ["折れ線グラフ", "棒グラフ", "散布図"])

# メインコンテンツ
st.header("ランダムデータの可視化")

# データ生成
np.random.seed(42)
data = pd.DataFrame({
    "x": range(num_points),
    "y1": np.random.randn(num_points).cumsum(),
    "y2": np.random.randn(num_points).cumsum(),
})

if chart_type == "折れ線グラフ":
    st.line_chart(data.set_index("x"))
elif chart_type == "棒グラフ":
    st.bar_chart(data.set_index("x"))
else:
    st.scatter_chart(data, x="x", y="y1")

# データテーブル
st.header("データテーブル")
if st.checkbox("テーブルを表示"):
    st.dataframe(data)

# インタラクティブな入力
st.header("テキスト入力")
name = st.text_input("あなたの名前を入力してください")
if name:
    st.success(f"こんにちは、{name} さん！")

# メトリクス表示
st.header("統計情報")
col1, col2, col3 = st.columns(3)
col1.metric("平均 (y1)", f"{data['y1'].mean():.2f}")
col2.metric("最大値 (y1)", f"{data['y1'].max():.2f}")
col3.metric("最小値 (y1)", f"{data['y1'].min():.2f}")
