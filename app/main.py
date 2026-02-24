# app/main.py
"""
Simple ML model API using FastAPI.
We're using a pre-trained sentiment analysis model to keep this simple.
The MODEL itself doesn't matter - we're showcasing the infrastructure.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from transformers import pipeline
import uvicorn
import logging
from datetime import datetime

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="ML Model API",
    description="Production-ready ML model deployment with infrastructure automation",
    version="1.0.0"
)

# Load pre-trained model (this happens once when container starts)
# Using a tiny sentiment analysis model - fast to download and run
logger.info("Loading ML model...")
try:
    model = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
    logger.info("Model loaded successfully")
except Exception as e:
    logger.error(f"Failed to load model: {e}")
    model = None


# Request/Response models
class PredictionRequest(BaseModel):
    text: str
    
    class Config:
        schema_extra = {
            "example": {
                "text": "This product is amazing! I love it."
            }
        }


class PredictionResponse(BaseModel):
    prediction: str
    confidence: float
    timestamp: str


# Health check endpoint
@app.get("/health")
async def health_check():
    """
    Health check endpoint for load balancers and monitoring.
    Returns 200 if service is healthy.
    """
    if model is None:
        raise HTTPException(status_code=503, detail="Model not loaded")
    
    return {
        "status": "healthy",
        "model_loaded": True,
        "timestamp": datetime.utcnow().isoformat()
    }


# Prediction endpoint
@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    """
    Make a prediction using the ML model.
    
    Args:
        request: PredictionRequest with text to analyze
        
    Returns:
        PredictionResponse with prediction and confidence
    """
    if model is None:
        raise HTTPException(status_code=503, detail="Model not available")
    
    try:
        # Run prediction
        result = model(request.text)[0]
        
        # Log the request (in production this would go to database)
        logger.info(f"Prediction request: {request.text[:50]}... -> {result['label']}")
        
        return PredictionResponse(
            prediction=result['label'],
            confidence=round(result['score'], 4),
            timestamp=datetime.utcnow().isoformat()
        )
        
    except Exception as e:
        logger.error(f"Prediction failed: {e}")
        raise HTTPException(status_code=500, detail=f"Prediction failed: {str(e)}")


# Root endpoint
@app.get("/")
async def root():
    """
    Root endpoint with API info.
    """
    return {
        "message": "ML Model API",
        "version": "1.0.0",
        "endpoints": {
            "health": "/health",
            "predict": "/predict (POST)",
            "docs": "/docs"
        }
    }


if __name__ == "__main__":
    # Run with: python main.py
    uvicorn.run(app, host="0.0.0.0", port=8000)