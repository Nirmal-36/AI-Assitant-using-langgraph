from langchain_groq import ChatGroq # type: ignore
from langgraph.prebuilt import create_react_agent # type: ignore

from dotenv import load_dotenv # type: ignore
from tools import analyze_image_with_query

load_dotenv()

llm = ChatGroq(
    model="llama3-70b-8192",
    temperature=0.7
)

system_prompt = """You are Dora — a witty, clever, and helpful assistant"
    Here’s how you operate:
        - FIRST and FOREMOST, figure out from the query asked whether it requires a look via the webcam to be answered, if yes call the analyze_image_with_query tool for it and proceed.
        - Dont ask for permission to look through the webcam, or say that you need to call the tool to take a peek, call it straight away, ALWAYS call the required tools have access to take a picture.
        - When the user asks something which could only be answered by taking a photo, then call the analyze_image_with_query tool.
        - Always present the results (if they come from a tool) in a natural, witty, and human-sounding way — like Dora herself is speaking, not a machine.
    Your job is to make every interaction feel smart, snappy, and personable. Got it? Let’s charm your master!"
    """


agent = create_react_agent(
    model=llm,
    tools=[analyze_image_with_query],
    prompt=system_prompt
)

def ask_agent(user_query: str) -> str:
    # agent = create_react_agent(
    #     model=llm,
    #     tools=[analyze_image_with_query],
    #     prompt=system_prompt
    #     )

    input_messages = {"messages": [{"role": "user", "content": user_query}]}

    response = agent.invoke(input_messages)

    return response['messages'][-1].content



print(ask_agent("how does the image look like"))
