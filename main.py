from fastapi import FastAPI, Request, HTTPException
from pydantic import BaseModel

# Initialize FastAPI app
app = FastAPI()

# Fixed API Key
API_KEY = "aiq-12345"

# Define the expected JSON structure
class InputData(BaseModel):
    name: str
    age: int
    city: str

@app.post("/process")
async def process_data(data: InputData, request: Request):
    # Validate API Key from headers
    api_key = request.headers.get("x-api-key")
    if api_key != API_KEY:
        raise HTTPException(status_code=401, detail="Invalid or missing API key")

    # Process and return the data
    return {
        "status": "success",
        "received_data": data.dict()
    }
