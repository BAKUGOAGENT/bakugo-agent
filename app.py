import os
from fastapi import FastAPI, BackgroundTasks
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from browser_use import Agent

app = FastAPI()

task_status = {"status": "idle", "last_result": ""}

class TaskRequest(BaseModel):
    prompt: str

async def run_browser_agent(user_prompt: str):
    global task_status
    task_status["status"] = "running"
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.0-flash",
            api_key=os.getenv("GEMINI_API_KEY")
        )
        agent = Agent(task=user_prompt, llm=llm)
        result = await agent.run()
        task_status["status"] = "completed"
        task_status["last_result"] = str(result)
    except Exception as e:
        task_status["status"] = "error"
        task_status["last_result"] = str(e)

@app.get("/health")
def health_check():
    return {"status": "alive"}

@app.post("/chat")
async def start_task(req: TaskRequest, background_tasks: BackgroundTasks):
    background_tasks.add_task(run_browser_agent, req.prompt)
    return {"message": "Agent started!", "task": req.prompt}

@app.get("/status")
def get_status():
    return task_status
