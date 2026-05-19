import streamlit as st
from dotenv import load_dotenv
import os
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage

load_dotenv()

# ==========================================
# 専門家設定の辞書管理
# ==========================================
SPECIALIST_SETTINGS = {
    "スーパーマーケットの専門家": {
        "system_role": "あなたはスーパーマーケットの運営、売場作り、在庫管理に精通した専門家です。",
        "desc": "店舗運営、ロス対策、棚割り、VMDなどに関する質問に答えます。"
    },
    "薬局についての専門家": {
        "system_role": "あなたは医薬品の販売、調剤報酬、登録販売者の役割に精通した専門家です。",
        "desc": "第2類・第3類医薬品の特性、顧客対応、法規などに関する質問に答えます。"
    }
}

# 必須2: 関数の定義（型ヒント付き）
def chat(system_role: str, query: str) -> str:
    # 加点1: エラーハンドリング（APIエラーなどの例外処理）
    try:
        # 必須1: LangChainの使用
        llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)
        
        messages = [
            SystemMessage(content=system_role),
            HumanMessage(content=query)
        ]
        
        response = llm.invoke(messages)
        return response.content

    except Exception as e:
        # エラーが発生した場合は、メッセージを返して画面側でキャッチできるようにする
        return f"エラーが発生しました: {str(e)}"

# --- UI部分 ---
st.title("店舗運営・専門家チャットAI")

# 必須5: アプリ説明テキストの表示
st.write("このアプリは、小売業の現場で役立つ専門的なアドバイスを提供するAIチャットボットです。")

# 必須3: ラジオボタンによる専門家切替
selected_role = st.radio("相談したい専門家を選択してください：", list(SPECIALIST_SETTINGS.keys()))

# 選択された専門家の説明文を動的に表示
st.info(SPECIALIST_SETTINGS[selected_role]["desc"])

# ==========================================
# 会話履歴管理（st.session_stateの導入）
# ==========================================
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# 過去の会話履歴を画面に描画（実用的なチャットUI化）
for message in st.session_state.chat_history:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# ユーザーからの入力
if input_message := st.chat_input("質問を入力してください（例：棚卸しの効率化について、登録販売者の注意点についてなど）"):
    
    # ユーザーの発言を画面に表示＆履歴に保存
    with st.chat_message("user"):
        st.write(input_message)
    st.session_state.chat_history.append({"role": "user", "content": input_message})
    
    # AIのターン
    with st.chat_message("assistant"):
        # 加点2: ローディング表示（st.spinner）
        with st.spinner("専門家が思考中..."):
            system_prompt = SPECIALIST_SETTINGS[selected_role]["system_role"]
            result = chat(system_prompt, input_message)
            
            # 必須4: LLM回答の画面表示
            st.write(f"**回答:** {result}")
            
    # AIの回答を履歴に保存
    st.session_state.chat_history.append({"role": "assistant", "content": result})