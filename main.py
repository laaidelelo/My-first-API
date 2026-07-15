from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import json
import os

app = FastAPI(title="My First AI Tools API")

class AITool(BaseModel):
    id: int
    name: str
    category: str
    description: Optional[str] = None

# The path to our JSON file database
DB_FILE = "database.json"

# Helper function: Read data from the JSON file
def load_data() -> List[AITool]:
    if not os.path.exists(DB_FILE):
        # If file doesn't exist, start with some default tools
        default_tools = [
            AITool(id=1, name="ChatGPT", category="LLM", description="Conversational AI by OpenAI"),
            AITool(id=2, name="Midjourney", category="Image Generation", description="Text to image model")
        ]
        save_data(default_tools)
        return default_tools
    
    with open(DB_FILE, "r") as f:
        data = json.load(f)
        # Turn the raw JSON dictionaries back into Pydantic AITool objects
        return [AITool(**item) for item in data]

# Helper function: Write data to the JSON file
def save_data(tools: List[AITool]):
    with open(DB_FILE, "w") as f:
        # Convert our objects to list of dictionaries and save as JSON
        json.dump([tool.dict() for tool in tools], f, indent=4)


# 1. READ ALL (GET)
@app.get("/tools", response_model=List[AITool])
def get_all_tools():
    return load_data()


# 2. READ ONE (GET)
@app.get("/tools/{tool_id}", response_model=AITool)
def get_tool(tool_id: int):
    fake_db = load_data()
    for tool in fake_db:
        if tool.id == tool_id:
            return tool
    raise HTTPException(status_code=404, detail="AI Tool not found!")


# 3. CREATE (POST)
@app.post("/tools", response_model=AITool)
def create_tool(new_tool: AITool):
    fake_db = load_data()
    for tool in fake_db:
        if tool.id == new_tool.id:
            raise HTTPException(status_code=400, detail="An AI Tool with this ID already exists.")
    fake_db.append(new_tool)
    save_data(fake_db)  # Save the new tool to the file!
    return new_tool


# 4. UPDATE (PUT)
@app.put("/tools/{tool_id}", response_model=AITool)
def update_tool(tool_id: int, updated_tool: AITool):
    fake_db = load_data()
    for index, tool in enumerate(fake_db):
        if tool.id == tool_id:
            fake_db[index] = updated_tool
            save_data(fake_db)  # Save changes to the file!
            return updated_tool
    raise HTTPException(status_code=404, detail="AI Tool not found!")


# 5. DELETE (DELETE)
@app.delete("/tools/{tool_id}")
def delete_tool(tool_id: int):
    fake_db = load_data()
    for index, tool in enumerate(fake_db):
        if tool.id == tool_id:
            deleted_item = fake_db.pop(index)
            save_data(fake_db)  # Save the list without the deleted tool!
            return {"message": f"Successfully deleted {deleted_item.name}"}
    raise HTTPException(status_code=404, detail="AI Tool not found!")


# 6. AI SIMULATION (POST)
@app.post("/tools/generate-ai-description")
def generate_ai_description(tool_name: str):
    ai_brain = {
        "claude": "An advanced conversational model with strong coding capabilities built by Anthropic.",
        "dall-e": "An art-generation system that creates realistic images from text prompts.",
        "cursor": "An AI-powered code editor built on top of VS Code for rapid development.",
        "copilot": "Your AI pair programmer that suggests code lines and entire functions."
    }
    
    suggested_description = ai_brain.get(
        tool_name.lower().strip(), 
        f"A state-of-the-art AI tool designed to optimize workspace productivity for {tool_name}."
    )
    
    return {
        "tool_name": tool_name,
        "suggested_description": suggested_description,
        "generated_by": "Mock-LLM-v1"
    }