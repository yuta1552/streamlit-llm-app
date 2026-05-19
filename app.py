from dotenv import load_dotenv
import streamlit as st
import os
from langchain_openai import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
from langchain.callbacks.base import BaseCallbackHandler
from typing import Dict, Any, List, Union, Sequence
from langchain.schema import BaseMessage, LLMResult, AgentAction, AgentFinish, Document
from langchain.callbacks.streaming_stdout import StreamingStdOutCallbackHandler

# ハンドラークラス オーバーライド
class CustomCallbackHandler(BaseCallbackHandler):

  # チャット開始時関数 定義
  def on_chat_model_start(self, serialized: dict[str, Any], messages: list[list[BaseMessage]], **kwargs: Any):
    """チャットモデルの処理開始時"""
    print("\n==========================\n")

  # LLM処理終了時関数 定義
  def on_llm_end(self, response: LLMResult, **kwargs: Any):
    """LLMの処理終了時"""
    print("\n==========================\n")

def chat(system_role: str, query: str) -> str:
    # チャットメッセージ作成
    messages = [
        SystemMessage(content=f"あなたは{system_role}に関する専門家です。"),
        HumanMessage(content=query)
    ]
    
    # APIリクエスト実行
    result = llm(messages)
    return result.content

error_message = ""

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

# インスタンス化
llm = ChatOpenAI(
  model_name="gpt-4o-mini", 
  temperature=0, 
  streaming=True,
  callbacks=[CustomCallbackHandler(), StreamingStdOutCallbackHandler()],
)

# アプリのタイトルを表示
st.title("生成AIアプリケーション")

# 動作モード1の説明を表示
st.write("##### 動作モード1: スーパーマーケットについての質問に回答")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで質問に回答できます。")

# 動作モード2の説明を表示
st.write("##### 動作モード2: 薬局についての質問に回答")
st.write("入力フォームにテキストを入力し、「実行」ボタンを押すことで質問に回答できます。")

# ユーザーが2つのモードから1つを選択できるラジオボタンを表示
selected_item = st.radio(
    "動作モードを選択してください。",
    ["スーパーマーケットの専門家", "薬局についての専門家"]
)

# 視覚的な区切り線を表示
st.divider()

# 選択されたモードに応じて異なるインプットフォームを表示
if selected_item == "スーパーマーケットの専門家":
    
    input_message = st.text_input(label="スーパーマーケットについての質問を入力してください。")

else:
    input_message = st.text_input(label="薬局についての質問を入力してください。")


# ユーザーが「実行」ボタンを押したときに処理を実行
if st.button("実行"):
    # 視覚的な区切り線を表示
    st.divider()

    if not input_message:
        error_message = "質問を入力してください。"

    if selected_item == "スーパーマーケットの専門家":
        system_role = "スーパーマーケットの専門家"
        result = chat(system_role, input_message)
        st.write(f"**質問:** {input_message}")
        st.write(f"**回答:** {result}")
    else:
        system_role = "薬局についての専門家"
        result = chat(system_role, input_message)
        st.write(f"**質問:** {input_message}")
        st.write(f"**回答:** {result}")

st.divider()
if error_message:
    st.error(error_message)
