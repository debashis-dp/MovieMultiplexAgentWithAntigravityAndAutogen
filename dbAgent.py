from google.antigravity import Agent,LocalAgentConfig
from dotenv import load_dotenv
import os
from crud import *
import asyncio
import streamlit as st
#Start reading from .env file
load_dotenv()

#LocalAgentConfig class is responsible for connecting llm and passing Python functions as a tool.
config = LocalAgentConfig(
    api_key=os.getenv("GEMINI_API_KEY"),
    model="gemini-3.5-flash-lite",
    tools=[getMovieDetails]
)
#list of tools for AI to execute
available_tools:dict ={
   "getMovieDetails":getMovieDetails
}
st.title("Movie BOT")
async def callAgent():
    #Chat Loop
    
    user_input = st.chat_input()
    if user_input:
        if user_input.lower()=='exit':
            st.write("Bye Bye")
            return
        #Grabing the response from Gemini.
        async with Agent(config) as agent:
            response = await agent.chat(user_input)
            #Now we must need to check whether AI is using Our defined tools or not.
            async for tool in response.tool_calls:
                print("Agent is using tool :",tool.name)
                toolArgs = dict(tool.args)
                print("Too Arguments :",toolArgs)
                result = available_tools.get(tool.name)(**toolArgs)
                st.write(result)

#MainScript from where Python will start to execute the Program.
if __name__ == "__main__":
    asyncio.run(main=callAgent())