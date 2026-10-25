from datetime import date
from typing import Literal
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field

app = FastAPI(title="SkillProof AI API", version="0.2.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173","http://127.0.0.1:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

class Skill(BaseModel):
    name: str
    level: int = Field(ge=0, le=100)
    category: str = "Technical"
class Attempt(BaseModel):
    skill: str
    score: int = Field(ge=0, le=100)
    mcq_score: int = Field(ge=0, le=100)
    logic_score: int = Field(ge=0, le=100)
    attempt_date: date = Field(default_factory=date.today)
class Recommendation(BaseModel):
    title: str
    reason: str
    action: str
    priority: Literal["high","medium","low"]
class RecommendationRequest(BaseModel):
    skills: list[Skill] = []
    attempts: list[Attempt] = []

@app.get("/api/health")
def health():
    return {"status":"ok","service":"SkillProof AI","version":"0.2.0"}

@app.get("/api/skills")
def skills():
    return [{"name":"C Programming","level":42,"category":"Programming"},{"name":"Python","level":58,"category":"Programming"},{"name":"Problem Solving","level":38,"category":"Core"},{"name":"Communication","level":66,"category":"Soft skills"}]

@app.post("/api/recommendations", response_model=list[Recommendation])
def recommendations(payload: RecommendationRequest):
    result=[]
    for s in sorted(payload.skills,key=lambda x:x.level)[:3]:
        result.append(Recommendation(title=f"Improve {s.name}",reason=f"{s.name} currently has a demo/self-reported estimate of {s.level}%. Assessment evidence can refine this estimate.",action="Review fundamentals, complete guided practice, then retry a benchmark.",priority="high" if s.level<45 else "medium" if s.level<70 else "low"))
    if payload.attempts:
        last=payload.attempts[-1]
        if last.mcq_score<60:
            result.insert(0,Recommendation(title="Review missed MCQ concepts",reason=f"Latest MCQ score: {last.mcq_score}%. Revisit concepts before increasing difficulty.",action="Review explanations and take a short topic quiz.",priority="high"))
        if last.logic_score<60:
            result.insert(0,Recommendation(title="Practice algorithm explanations",reason=f"Latest logic score: {last.logic_score}%. Structure your steps and address edge cases.",action="Write pseudocode for three small problems.",priority="high"))
    return result[:5]

@app.post("/api/assessments/start")
def start_assessment(skill: str = "Problem Solving"):
    return {"assessment_id":"demo-assessment-001","skill":skill,"stages":["mcq","expected_output","logic"],"note":"Demo endpoint only; production question selection and persistence are not implemented."}
