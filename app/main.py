# app/main.py
"""
Simple ML model API using FastAPI.
We're using a pre-trained sentiment analysis model to keep this simple.
The MODEL itself doesn't matter - we're showcasing the infrastructure.
"""

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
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

# Mock model - no download needed
logger.info("Initializing mock model...")
model = "mock"  # Placeholder, we'll use mock predictions
logger.info("Mock model ready")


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
    return {
        "status": "healthy",
        "model_loaded": True,  # Always true for mock model
        "timestamp": datetime.utcnow().isoformat()
    }


# Prediction endpoint
@app.post("/predict", response_model=PredictionResponse)
async def predict(request: PredictionRequest):
    """
    Make a prediction using mock model (no actual ML).
    
    Args:
        request: PredictionRequest with text to analyze
        
    Returns:
        PredictionResponse with prediction and confidence
    """
    try:
        # Mock prediction logic - just returns POSITIVE for demo purposes
        # In production, this would call the real model
        result = {
            'label': 'POSITIVE' if len(request.text) > 10 else 'NEGATIVE',
            'score': 0.95
        }
        
        # Log the request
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