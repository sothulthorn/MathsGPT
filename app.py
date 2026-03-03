# Imports
import streamlit as st
from langchain_groq import ChatGroq
from langchain_classic.chains import LLMMathChain, LLMChain
from langchain_core.prompts import PromptTemplate
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_classic.agents.agent_types import AgentType
from langchain_classic.agents import Tool, initialize_agent
from langchain_community.callbacks.streamlit import StreamlitCallbackHandler

# Page configuration and title
st.set_page_config(page_title="Text To MAth Problem Solver And Data Serach Assistant", page_icon="🧮")
st.title("Text To Math Problem Solver")

# Sidebar input for Groq API key
groq_api_key = st.sidebar.text_input(label="Groq API Key",type="password")

# Stop execution if no API key is provided
if not groq_api_key:
    st.info("Please add your Groq APPI key to continue")
    st.stop()

# Initialize the LLM (Groq with Llama 3.1)
llm=ChatGroq(model="llama-3.1-8b-instant", groq_api_key=groq_api_key)

# Wikipedia search tool
wikipedia_wrapper = WikipediaAPIWrapper()
wikipedia_tool = Tool(
    name="Wikipedia",
    func=wikipedia_wrapper.run,
    description="A tool for searching the Internet to find the vatious information on the topics mentioned"
)

# Calculator tool for solving math expressions
# Wrapped to catch ValueError when LLMMathChain can't parse the LLM's response format
math_chain = LLMMathChain.from_llm(llm=llm)

def safe_calculator(question: str) -> str:
    try:
        return math_chain.run(question)
    except ValueError:
        return llm.invoke(f"Solve this math problem and give only the final numeric answer: {question}").content

calculator = Tool(
    name="Calculator",
    func=safe_calculator,
    description="A tool for answering math related questions. Only input mathematical expressions need to be provided"
)

# Prompt template for the reasoning tool
prompt = """
Your a agent tasked for solving users mathemtical question. Logically arrive at the solution and provide a detailed explanation
and display it point wise for the question below
Question:{question}
Answer:
"""

prompt_template = PromptTemplate(
    input_variables=["question"],
    template=prompt
)

# Reasoning tool — uses the LLM with the prompt template to solve logic-based questions
chain = LLMChain(llm=llm, prompt=prompt_template)

reasoning_tool = Tool(
    name="Reasoning tool",
    func=chain.run,
    description="A tool for answering logic-based and reasoning questions."
)

# Initialize the agent with all three tools (Wikipedia, Calculator, Reasoning)
# Uses ZERO_SHOT_REACT_DESCRIPTION so the agent decides which tool to use based on the question
assistant_agent = initialize_agent(
    tools=[wikipedia_tool,calculator,reasoning_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=False,
    handle_parsing_errors=True
)

# Initialize chat history with a welcome message if this is a fresh session
if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role":"assistant","content":"Hi, I'm a Math chatbot who can answer all your maths questions"}
    ]

# Display all previous messages in the chat UI
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg['content'])

# Text input area for the user's math question (with a sample question as default)
question = st.text_area("Enter youe question:","I have 5 bananas and 7 grapes. I eat 2 bananas and give away 3 grapes. Then I buy a dozen apples and 2 packs of blueberries. Each pack of blueberries contains 25 berries. How many total pieces of fruit do I have at the end?")

# When the button is clicked, run the agent and display the response
if st.button("Find Answer"):
    if question:
        with st.spinner("Generate response.."):
            # Append the user's question to chat history and display it
            st.session_state.messages.append({"role":"user", "content":question})
            st.chat_message("user").write(question)

            # Run the agent with a Streamlit callback handler to show intermediate steps
            st_cb = StreamlitCallbackHandler(st.container(), expand_new_thoughts=False)
            response = assistant_agent.run(st.session_state.messages, callbacks=[st_cb]
                                         )
            # Save the agent's response to chat history and display it
            st.session_state.messages.append({'role':'assistant', "content":response})
            st.write('### Response:')
            st.success(response)
    else:
        st.warning("Please enter the question")









