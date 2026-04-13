from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer, util
import json
import torch
import os

app = FastAPI(title="E-Commerce FAQ Chatbot")

# Load and prepare Data & Model
model = SentenceTransformer('all-MiniLM-L6-v2')

faq_data = []
faq_embeddings = None

def load_faq_data():
    global faq_data, faq_embeddings
    faq_file = 'faq_data.json'
    if not os.path.exists(faq_file):
        raise FileNotFoundError(f"FAQ dataset {faq_file} not found.")
        
    with open(faq_file, 'r', encoding='utf-8') as f:
        faq_data = json.load(f)
        
    print(f"Loaded {len(faq_data)} FAQs.")
    
    # Pre-compute embeddings for all FAQ questions
    questions = [item["question"] for item in faq_data]
    faq_embeddings = model.encode(questions, convert_to_tensor=True)
    print("Pre-computation of FAQ embeddings completed.")

# Use lifespan or on_event
@app.on_event("startup")
async def startup_event():
    load_faq_data()

# Make sure the 'static' directory exists
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_index():
    return FileResponse('static/index.html')

SHORT_SUGGESTIONS = [
    "Shipping Rates", "International", "Track Order", "Return Policy", "How to Return",
    "Exchanges", "Refund Time", "Payment Methods", "Secure Payment", "Payment Declined",
    "Create Account", "Reset Password", "Update Account", "Guest Checkout", "Item Stock",
    "Warranties", "Cancel Order", "Product Reviews", "Price Matching", "Promo Code",
    "Student Discount", "Missing Item", "Damaged Item", "Contact Support", "Phone Order",
    "Physical Stores", "Privacy Policy", "Unsubscribe Emails", "Gift Cards", "Store Credit"
]

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    answer: str
    confidence: float
    similar_question: str
    suggestions: list[str] = []

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    if not request.query.strip():
        raise HTTPException(status_code=400, detail="Query cannot be empty.")
        
    # Generate embedding for the user query
    query_embedding = model.encode(request.query, convert_to_tensor=True)
    
    # Compute Cosine Similarity between query embedding and all FAQ embeddings
    cosine_scores = util.cos_sim(query_embedding, faq_embeddings)[0]
    
    # Get top 4 matches
    top_results = torch.topk(cosine_scores, k=4)
    indices = top_results.indices.tolist()
    scores = top_results.values.tolist()
    
    best_match_index = indices[0]
    best_match_score = scores[0]
    
    # Collect suggestions from the 2nd, 3rd, and 4th best matches
    suggestions = [SHORT_SUGGESTIONS[i] for i in indices[1:4]]
    
    # Threshold for deciding if the question is matched
    CONFIDENCE_THRESHOLD = 0.50
    
    if best_match_score >= CONFIDENCE_THRESHOLD:
        best_faq = faq_data[best_match_index]
        return ChatResponse(
            answer=best_faq["answer"],
            confidence=round(best_match_score, 4),
            similar_question=best_faq["question"],
            suggestions=suggestions
        )
    else:
        # If low confidence, suggest top 3 regardless (since they are the 'best' we had)
        return ChatResponse(
            answer="I am sorry, I couldn't find a direct answer to your question in our current FAQ. You can reach out to our Customer Support at 1-800-123-4567 or support@ecommerce.example.",
            confidence=round(best_match_score, 4),
            similar_question="None (Low Confidence)",
            suggestions=suggestions
        )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
