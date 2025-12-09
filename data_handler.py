import os
import uuid
from fastapi import APIRouter, UploadFile, File, HTTPException, Query
from dotenv import load_dotenv
import google.generativeai as genai


# Load .env
load_dotenv()

# Gemini API key       
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

# POST — Upload Document
@router.post("/documents")
async def upload_document(file: UploadFile = File(...)):
    uid = str(uuid.uuid4())
    file_path = os.path.join(UPLOAD_DIR, f"{uid}_{file.filename}")
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())
    return {"uuid": uid, "filename": file.filename}

# GET — Ask Question
@router.get("/documents/{uuid}/question")
async def ask_question(uuid: str, question: str = Query(...)):
    # Find file
    file_name = next((f for f in os.listdir(UPLOAD_DIR) if f.startswith(uuid)), None)
    if not file_name:
        raise HTTPException(status_code=404, detail="Document not found.")
    file_path = os.path.join(UPLOAD_DIR, file_name)
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        document_text = f.read()

    # Call Gemini
    model = genai.GenerativeModel("gemini-2.5-flash")
    response = model.generate_content([document_text, question])
    return {"answer": response.text.strip()}

# PUT — Update Document
@router.put("/documents/{uuid}")
async def update_document(uuid: str, file: UploadFile = File(...)):
    old_file = next((f for f in os.listdir(UPLOAD_DIR) if f.startswith(uuid)), None)
    if not old_file:
        raise HTTPException(status_code=404, detail="Document not found.")
    os.remove(os.path.join(UPLOAD_DIR, old_file))
    file_path = os.path.join(UPLOAD_DIR, f"{uuid}_{file.filename}")
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())
    return {"message": "Document updated successfully."}

# DELETE — Delete Document
@router.delete("/documents/{uuid}")
async def delete_document(uuid: str):
    file_name = next((f for f in os.listdir(UPLOAD_DIR) if f.startswith(uuid)), None)
    if not file_name:
        raise HTTPException(status_code=404, detail="Document not found.")
    os.remove(os.path.join(UPLOAD_DIR, file_name))
    return {"message": "Document deleted successfully."}






