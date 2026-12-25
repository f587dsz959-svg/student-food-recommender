
import streamlit as st

st.set_page_config(
    page_title="今天吃什麼？",
    page_icon="🍱",
    layout="centered"
)

# 網站外觀
st.markdown("""
<style>
.stApp {
    background-color: #f5f7f2;
}
h1 {
    color: #174b38;
}
</style>
""", unsafe_allow_html=True)

# 餐點資料
foods = [
    {"name": "滷肉飯", "price": 45, "type": "飯類"},
    {"name": "雞肉飯", "price": 60, "type": "飯類"},
    {"name": "排骨飯", "price": 90, "type": "飯類"},
    {"name": "牛肉麵", "price": 120, "type": "麵類"},
    {"name": "陽春麵", "price": 50, "type": "麵類"},
    {"name": "鍋燒意麵", "price": 85, "type": "麵類"},
    {"name": "水餃", "price": 70, "type": "小吃"},
    {"name": "蛋餅", "price": 35, "type": "小吃"},
    {"name": "蘿蔔糕", "price": 40, "type": "小吃"},
]

# 網站標題
st.title("🍱 今天吃什麼？")
st.write("大學生專屬餐點推薦系統")
st.write("輸入你的預算，幫你找到適合的餐點！")

st.divider()

# 預算輸入
budget = st.number_input(
    "💰 今天的用餐預算（元）",
    min_value=0,
    max_value=1000,
    value=100,
    step=10
)

# 餐點類型
food_type = st.selectbox(
    "🍜 選擇想吃的類型",
    ["全部", "飯類", "麵類", "小吃"]
)

# 開始推薦
if st.button("🔍 幫我推薦餐點", use_container_width=True):

    results = []

    # 依照預算和類型篩選
    for food in foods:
        if food["price"] <= budget:
            if food_type == "全部" or food["type"] == food_type:
                results.append(food)

    st.divider()
    st.subheader("🎉 為你找到的餐點")

    if len(results) > 0:

        st.success(f"一共找到 {len(results)} 種符合條件的餐點！")

        for food in results:
            remaining = budget - food["price"]

            with st.container(border=True):
                st.subheader("🍽️ " + food["name"])
                st.write("餐點類型：", food["type"])
                st.write("餐點價格：", f"${food['price']}")
                st.write("剩餘預算：", f"${remaining}")

    else:
        st.warning("目前沒有符合條件的餐點，試著提高預算吧！")
