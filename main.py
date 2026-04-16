from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db, engine
import models
from scraper import scrape_recipe_url
from llm_utils import extract_recipe_data
from fastapi.middleware.cors import CORSMiddleware # Import correct ga undాలి
from pydantic import BaseModel
from typing import List, Dict, Optional

 
models.Base.metadata.create_all(bind=engine)

class RecipeResponse(BaseModel):
    title: str
    cuisine: Optional[str]
    prep_time: Optional[str]
    cook_time: Optional[str]
    total_time: Optional[str]
    servings: Optional[int]
    difficulty: Optional[str]
    ingredients: List[Dict]
    instructions: List[str]
    nutrition_estimate: Optional[Dict]
    substitutions: Optional[List[str]]
    shopping_list: Optional[Dict]
    related_recipes: Optional[List[str]]

    class Config:
        from_attributes = True

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/extract")
def extract_recipe(url: str, db: Session = Depends(get_db)):
    existing = db.query(models.Recipe).filter(models.Recipe.url == url).first()
    if existing:
        return existing

    raw_text = scrape_recipe_url(url)
    if not raw_text:
        raise HTTPException(status_code=400, detail="Could not scrape the URL")

    try:
        recipe_json = extract_recipe_data(raw_text)
        
        new_recipe = models.Recipe(
            url=url,
            **recipe_json
        )
        db.add(new_recipe)
        db.commit()
        db.refresh(new_recipe)
        
        return new_recipe
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    return db.query(models.Recipe).all()