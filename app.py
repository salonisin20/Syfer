from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import json
import asyncio
import os
from voice_assistant import VoiceAssistant

app = FastAPI(title="Syfer Voice Assistant")

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Initialize voice assistant
assistant = VoiceAssistant()

@app.get("/")
async def get():
    # Use absolute path to be safe
    static_path = os.path.join(os.path.dirname(__file__), "static", "index.html")
    with open(static_path, "r", encoding="utf-8") as f:
        return HTMLResponse(content=f.read())

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    print("🔌 Client connected")
    
    try:
        while True:
            # Receive message from client
            data = await websocket.receive_text()
            message = json.loads(data)
            
            if message["type"] == "start_listening":
                print("🎤 Starting voice recognition...")
                
                # Send processing status
                await websocket.send_text(json.dumps({
                    "type": "processing",
                    "text": "🎙️ Listening for your voice..."
                }))
                
                # Get voice input
                result = await assistant.listen_and_process()
                
                # Send response
                await websocket.send_text(json.dumps({
                    "type": "response", 
                    "text": result
                }))
                
            elif message["type"] == "text_input":
                print(f"📝 Processing text: {message['text']}")
                
                # Send processing status
                await websocket.send_text(json.dumps({
                    "type": "processing",
                    "text": "🧠 Processing your request..."
                }))
                
                # Process text input
                result = await assistant.process_text_input(
                    message["text"], 
                    voice_response=message.get("voice_response", False)
                )
                
                # Send response
                await websocket.send_text(json.dumps({
                    "type": "response",
                    "text": result
                }))
                
            elif message["type"] == "stop_processing":
                print("⏹️ Stop processing requested")
                assistant.stop_current_operation()
                
                await websocket.send_text(json.dumps({
                    "type": "response",
                    "text": "⏹️ Processing stopped"
                }))
                
    except WebSocketDisconnect:
        print("🔌 Client disconnected")
    except Exception as e:
        print(f"❌ WebSocket error: {e}")
        await websocket.send_text(json.dumps({
            "type": "response",
            "text": f"❌ Error: {e}"
        }))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)






