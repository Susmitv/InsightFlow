import os
from fastapi import APIRouter, UploadFile, File, Form
from app.Tools.detector import detect
from app.Tools.ocr import imagetotext
from app.Tools.pdf import pdftotext
from app.Tools.audio import audiototext
from app.Agent.Plan import intent
from app.Services.llm import airesponse
from app.Agent.followup import followup
from app.utils.logs import step
from app.Rag.rag import search
from app.Tools.yt import ytlink
router = APIRouter()
@router.get("/health")
async def check():
    return {
        "status": "running"
    }

@router.post("/upload")
async def uploadedfile(
    prompt: str = Form(None),
    file: UploadFile = File(None)
):
    detect_Type = None
    if file:
        detect_Type = detect(file)
    workflow = intent(prompt)
    youtube_result = None
    steps = []
    step(steps, "Youtube transcript fetched")
    
    step(steps, f"Detected {detect_Type} file")
    response = {
        "message": "Successful",
        "prompt": prompt,
        "file_type": detect_Type,
        "workflow": workflow
    }
    if prompt and ("youtube.com" in prompt or "youtu.be" in prompt):
        youtube_result = ytlink(prompt)
        print(youtube_result)
        response["youtube_result"] = youtube_result
        response["workflow"] = "summary"
    if file:
        response["filename"] = file.filename
        response["content_type"] = file.content_type
    
    if detect_Type=="image":
        temporary=f"temp_{file.filename}"
        with open(temporary,"wb") as temp:
            temp.write(await file.read())
        ocr_result = imagetotext(temporary)
        step(steps, "OCR extraction completed")
        response["ocr_result"]=ocr_result
        os.remove(temporary)
    
    if detect_Type=="pdf":
        temporary=f"temp_{file.filename}"
        with open(temporary,"wb") as temp:
            temp.write(await file.read())
        pdf_result=pdftotext(temporary)
        step(steps, "PDF text extraction completed")
        response["pdf_result"]=pdf_result
        os.remove(temporary)
    
    if detect_Type=="audio":
        temporary=f"temp_{file.filename}"
        with open(temporary,"wb") as temp:
            temp.write(await file.read())
        audio_result=audiototext(temporary)
        step(steps, "Audio transcription completed")
        response["audio_result"]=audio_result
        os.remove(temporary)

    extracted = ""    
    if "ocr_result" in response:
        extracted = response["ocr_result"].get("ExtractedText", "")
    if "pdf_result" in response:
        extracted = response["pdf_result"].get("text", "")
    if "audio_result" in response:
        extracted = response["audio_result"].get("text", "")
    if "youtube_result" in response:
        extracted = response["youtube_result"].get("text", "")
    if followup(prompt):
        return {
            "followup":"Please tell me if you want summary,analysis or code explanation"
        }
    if workflow == "summary" and extracted:
        prompt1 = f"""You are a document summarizer. Read the content below and provide:1. One-line summary
2. Three bullet points
3. Five sentence detailed summary
Document Content:
{extracted}"""
        summary = airesponse(prompt1)
        response["summary"] = summary
        step(steps, "Summary generated")
    if workflow == "sentiment" and extracted:
        prompt2 = f"""Analyze the sentiment and tell me whether is it is positive negative or neutral with short esplanation Content:
         {extracted}"""
        result = airesponse(prompt2)
        response["sentiment"] = result
        step(steps, "Sentiment analysis completed")
        
    if workflow == "qa" and extracted:
        relevant_chunks = search(extracted, prompt)
        combined_context = "\n".join(relevant_chunks)
        qa_prompt = f"""Answer the user's question using the context. Context:{combined_context} Question:{prompt}"""
        answer = airesponse(qa_prompt)
        response["answer"] = answer
        step(steps, "RAG retrieval completed")
         
    response["steps"] = steps
    return response
    