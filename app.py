import streamlit as st

st.title("微量散剤・賦形計算アプリ")
st.write("体重2,000g前後の小児処方などを想定した計算ツールです。")

# 1. 入力画面（ユーザーが数字を入れる部分）
daily_dose = st.number_input("1日量 (g)", value=0.010, format="%.3f")
days = st.number_input("処方日数 (日)", value=7, step=1)
packet_weight = st.number_input("1包あたりの設定重量 (g)", value=0.30, format="%.2f")

# 「計算する」ボタンが押されたら以下の処理を行う
if st.button("計算する"):
    # 2. 裏側の計算
    total_prescribed = daily_dose * days
    target_total = packet_weight * 3 * days # 1日3回を想定
    
    st.write("---")
    st.subheader("【計算結果】")
    st.write(f"処方総量: **{total_prescribed:.3f} g**")
    
    # 3. 条件分岐（0.2g未満かどうかの判定）
    if total_prescribed < 0.2:
        st.error("⚠️ 最小秤量値(0.2g)未満です。10倍散を使用してください。")
        actual_drug = total_prescribed * 10
        st.write(f"・10倍散の必要量: **{actual_drug:.3f} g**")
    else:
        st.success("✅ そのまま秤量可能です。")
        actual_drug = total_prescribed
        
    # 賦形剤の計算
    excipient = target_total - actual_drug
    st.write(f"・追加する賦形剤(乳糖など): **{excipient:.3f} g**")
    st.write(f"・最終総重量: **{target_total:.2f} g**")
