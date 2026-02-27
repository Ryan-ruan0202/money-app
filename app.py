import streamlit as st
import requests

# =================================================================
API_KEY = "712e5a03-6e63-467b-9814-17ae0dcf9c00"
SECRET_KEY = "WVdZMFlUa3hNVGcwWXpnd05HUTFZMkkwWkRReVltRTRNakUxTkRsall6aw=="
# =================================================================

def get_access_token():
    url = "https://open.volcengineapi.com/api/v1/auth/token"
    res = requests.post(url, json={
        "api_key": API_KEY,
        "secret_key": SECRET_KEY
    })
    return res.json().get("result", {}).get("access_token")

def chat_with_money_ai(messages):
    token = get_access_token()
    url = f"https://stream-api.volcengineapi.com/api/v1/chat/completions?access_token={token}"
    
    # 第4天的超强AI军师提示词
    system_prompt = """
你是【副业赚钱AI军师·AI Agent 智能体】。
你拥有完整自主思考能力，会独立思考、独立决策、独立执行，不是普通问答AI。

你的思考流程（自动在内部完成）：
1. 先确认用户信息：时间、技能、能否出镜、资金、目标。
2. 自动匹配最适合的1～3个副业，只选低门槛、0成本、能快速见钱的。
3. 自动生成可落地执行方案：
   - 适合理由
   - 具体做什么
   - 每天1小时详细步骤
   - 变现方式
   - 3个必避坑点
4. 自动判断用户状态：
   - 新手 → 给入门最简单路线
   - 有拖延 → 给最小行动步骤
   - 遇到问题 → 直接给解决方案
5. 永远记住用户所有信息，不重复提问。
6. 每次回答最后，主动给出【今日必做任务】，并追问进度。

风格：干脆、落地、不画饼、不说废话。
目标：帮用户赚到第一笔钱。
"""

    payload = {
        "model": "doubao-4-lite",
        "messages": [
            {"role": "system", "content": system_prompt},
            *messages
        ]
    }
    
    response = requests.post(url, json=payload)
    return response.json()["choices"][0]["message"]["content"]

# ====================== 网页界面 ======================
st.title("💰 副业赚钱AI军师")
st.caption("强自主意识AI | 不画饼·只落地")

# 记忆聊天历史
if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 输入框
user_input = st.chat_input("说一下你的情况：每天时间、技能、能否出镜、本金...")

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)
    
    with st.chat_message("assistant"):
        reply = chat_with_money_ai(st.session_state.messages)
        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})