from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(title="My First AI Tools API")

class AITool(BaseModel):
    id: int
    name: str
    category: str
    description: Optional[str] = None

# This is our fake database list
fake_db: List[AITool] = [
    AITool(id=1, name="ChatGPT", category="LLM", description="Conversational AI by OpenAI"),
    AITool(id=2, name="Midjourney", category="Image Generation", description="Text to image model")
]

# 1. READ ALL (GET)
@app.get("/tools", response_model=List[AITool])
def get_all_tools():
    return fake_db

# 2. READ ONE (GET)
@app.get("/tools/{tool_id}", response_model=AITool)
def get_tool(tool_id: int):
    for tool in fake_db:
        if tool.id == tool_id:
            return tool
    raise HTTPException(status_code=404, detail="AI Tool not found!")

# 3. CREATE (POST)
@app.post("/tools", response_model=AITool)
def create_tool(new_tool: AITool):
    for tool in fake_db:
        if tool.id == new_tool.id:
            raise HTTPException(status_code=400, detail="An AI Tool with this ID already exists.")
    fake_db.append(new_tool)
    return new_tool

# 4. UPDATE (PUT)
@app.put("/tools/{tool_id}", response_model=AITool)
def update_tool(tool_id: int, updated_tool: AITool):
    for index, tool in enumerate(fake_db):
        if tool.id == tool_id:
            fake_db[index] = updated_tool
            return updated_tool
    raise HTTPException(status_code=404, detail="AI Tool not found!")

# 5. DELETE (DELETE)
@app.delete("/tools/{tool_id}")
def delete_tool(tool_id: int):
    for index, tool in enumerate(fake_db):
        if tool.id == tool_id:
            deleted_item = fake_db.pop(index)
            return {"message": f"Successfully deleted {deleted_item.name}"}
    raise HTTPException(status_code=404, detail="AI Tool not found!")
# 6. AI SIMULATION (POST)
@app.post("/tools/generate-ai-description")
def generate_ai_description(tool_name: str):
    """
    Simulates calling an LLM (like GPT or Claude) to auto-generate 
    a description for an AI tool.
    """
    # A simple Python dictionary acting as our "AI Brain"
    ai_brain = {
        "claude": "An advanced conversational model with strong coding capabilities built by Anthropic.",
        "dall-e": "An art-generation system that creates realistic images from text prompts.",
        "cursor": "An AI-powered code editor built on top of VS Code for rapid development.",
        "copilot": "Your AI pair programmer that suggests code lines and entire functions."
    }
    
    # Check if we know the tool; if not, give a generic AI answer
    suggested_description = ai_brain.get(
        tool_name.lower().strip(), 
        f"A state-of-the-art AI tool designed to optimize and revolutionize workspace productivity for {tool_name}."
    )
    
    return {
        "tool_name": tool_name,
        "suggested_description": suggested_description,
        "generated_by": "Mock-LLM-v1"
    }