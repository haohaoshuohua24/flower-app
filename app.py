import streamlit as st

# 这里直接把数据写在代码里，方便手机访问
# 如果以后要改，就改这里
flower_data = {
    "红玫瑰": ["张三", "李四"],
    "白百合": ["李四", "王五"],
    "小雏菊": ["赵六"],
    "白海豚": ["赵大"],
    "郁金香": ["钱七", "张三"],
    "粉海豚": ["赵大"],
    "蓝海豚": ["赵大"],
}

st.set_page_config(page_title="工会花品查询", page_icon="🌸")

st.title("🌸 工会成员花品册")
st.write("输入花名关键词，即可查询拥有者。")

# 搜索框
search_term = st.text_input("请输入鲜花名称（例如：海豚）", "")

if search_term:
    found = False
    for name, owners in flower_data.items():
        if search_term in name:
            # 网页上的美化显示
            st.success(f"✨ **{name}**")
            st.write(f"拥有者：{', '.join(owners)}")
            st.divider()
            found = True
    
    if not found:
        st.warning(f"⚠️ 未找到包含【{search_term}】的花品。")

st.caption("由 Gemini 助手支持制作")