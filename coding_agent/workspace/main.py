from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import List, Optional

app = FastAPI(
    title="GenAI Learning & Budget Advisor",
    description="Custom recommendations and roadmap for learning Generative AI based on budget and goals.",
    version="1.0.0"
)

class UserProfile(BaseModel):
    name: str
    email: str
    interest: str
    budget: float

class RecommendationResponse(BaseModel):
    name: str
    email: str
    interest: str
    budget: float
    recommended_resources: List[dict]
    budget_breakdown: dict
    roadmap: List[str]

def generate_recommendations(profile: UserProfile) -> RecommendationResponse:
    budget = profile.budget
    interest_lower = profile.interest.lower()
    
    resources = []
    
    # Free/Low Cost Core Resources
    resources.append({
        "title": "Google Cloud - Introduction to Generative AI Course",
        "platform": "Google Cloud Skills Boost",
        "cost": 0,
        "type": "Course",
        "description": "Learn the basics of LLMs, GenAI principles, and Google Cloud AI tools."
    })
    
    resources.append({
        "title": "Hugging Face Audio, NLP & GenAI Course",
        "platform": "Hugging Face",
        "cost": 0,
        "type": "Interactive Course",
        "description": "Hands-on open-source models, transformers, and fine-tuning."
    })
    
    resources.append({
        "title": "DeepLearning.AI - Short Courses (Prompt Engineering, LangChain, RAG)",
        "platform": "DeepLearning.AI",
        "cost": 0,
        "type": "Short Courses",
        "description": "Free courses by Andrew Ng covering LLM application development, RAG, and agents."
    })
    
    # Paid allocations within budget
    api_budget = min(budget * 0.4, 2000.0) if budget > 0 else 0
    course_budget = min(budget * 0.6, 3000.0) if budget > 0 else 0
    
    if budget >= 1000:
        resources.append({
            "title": "Coursera - Generative AI for Everyone / Specializations",
            "platform": "Coursera",
            "cost": min(course_budget, 1500.0),
            "type": "Certificate Course",
            "description": "Structured certification covering GenAI fundamentals and industry applications."
        })
        
    if budget >= 500:
        resources.append({
            "title": "OpenAI & Anthropic API Credits for Hands-on Building",
            "platform": "OpenAI / Anthropic / Gemini API",
            "cost": api_budget,
            "type": "API Usage",
            "description": "Practical experience building RAG pipelines, agents, and custom GenAI applications."
        })
        
    roadmap = [
        "Phase 1: Master Python & Fundamentals of Machine Learning / LLM Architectures",
        "Phase 2: DeepLearning.AI & Google GenAI short courses (Prompt Engineering & Transformers)",
        "Phase 3: Build practical applications using LangChain, LlamaIndex, and OpenAI/Gemini APIs",
        "Phase 4: Implement Retrieval-Augmented Generation (RAG) and Autonomous AI Agents",
        "Phase 5: Deploy end-to-end GenAI web apps (FastAPI, Streamlit, Docker) to portfolio"
    ]
    
    budget_breakdown = {
        "learning_materials": course_budget,
        "api_experimentation": api_budget,
        "remaining_savings": max(0.0, budget - (course_budget + api_budget))
    }
    
    return RecommendationResponse(
        name=profile.name,
        email=profile.email,
        interest=profile.interest,
        budget=profile.budget,
        recommended_resources=resources,
        budget_breakdown=budget_breakdown,
        roadmap=roadmap
    )

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the GenAI Budget & Roadmap Advisor API!",
        "usage": "POST to /recommend with {name, email, interest, budget}"
    }

@app.post("/recommend", response_model=RecommendationResponse)
def get_recommendation(profile: UserProfile):
    if profile.budget < 0:
        raise HTTPException(status_code=400, detail="Budget cannot be negative.")
    return generate_recommendations(profile)
