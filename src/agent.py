from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from src.config import OLLAMA_API_BASE, OLLAMA_MODEL_NAME
from src.tools.web_search import search_web
from src.tools.email_ops import send_email, check_recent_emails

# 1. 建立 LLM 連線 (透過 OpenAI 相容套件連線 Ollama)
llm = ChatOpenAI(
    base_url=OLLAMA_API_BASE,
    api_key="ollama", # Ollama 不需要真實 API Key
    model=OLLAMA_MODEL_NAME,
    temperature=0.3, # 較低的 temperature 幫助 Agent 維持格式輸出穩定
)

# 2. 註冊可用的 Tools
tools = [search_web, send_email, check_recent_emails]

# 3. 定義 ReAct Prompt 模板 (引導模型進行 推理->行動)
template = '''Answer the following questions as best you can. You have access to the following tools:

{tools}

Use the following format:

Question: the input question you must answer
Thought: you should always think about what to do
Action: the action to take, should be one of [{tool_names}]
Action Input: the input to the action
Observation: the result of the action
... (this Thought/Action/Action Input/Observation can repeat N times)
Thought: I now know the final answer
Final Answer: the final answer to the original input question

Always reply in Traditional Chinese for Final Answer.

Begin!

Question: {input}
Thought:{agent_scratchpad}'''

prompt = PromptTemplate.from_template(template)

# 4. 建立 Agent 與 Executor
agent = create_react_agent(llm, tools, prompt)
agent_executor = AgentExecutor(
    agent=agent, 
    tools=tools, 
    verbose=True, # 可以在終端機看到 Agent 的思考過程
    handle_parsing_errors=True, # 如果模型輸出格式錯誤，自動提醒它修正
    max_iterations=5
)

def ask_agent(query: str) -> str:
    """提供給外部呼叫的介面"""
    try:
        result = agent_executor.invoke({"input": query})
        return result["output"]
    except Exception as e:
        return f"Agent 發生錯誤: {str(e)}"

# 測試用
if __name__ == "__main__":
    print(ask_agent("請問今天台灣的氣溫大概幾度？"))
