import os
import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate  # Idi change ayyindi
from dotenv import load_dotenv
load_dotenv()

llm = ChatGoogleGenerativeAI(model="gemini-pro", google_api_key=os.getenv("GOOGLE_API_KEY"))

def extract_recipe_data(raw_text):
    prompt_template = """
    You are a professional chef and nutritionist. Extract structured data from this recipe text:
    {text}

    Return ONLY a JSON object with this exact structure:
    {{
        "title": "Recipe Title",
        "cuisine": "Cuisine Type",
        "prep_time": "mins",
        "cook_time": "mins",
        "total_time": "mins",
        "servings": 2,
        "difficulty": "easy/medium/hard",
        "ingredients": [{{ "quantity": "1", "unit": "cup", "item": "flour" }}],
        "instructions": ["Step 1", "Step 2"],
        "nutrition_estimate": {{ "calories": 0, "protein": "0g", "carbs": "0g", "fat": "0g" }},
        "substitutions": ["sub 1", "sub 2"],
        "shopping_list": {{ "dairy": [], "produce": [], "pantry": [] }},
        "related_recipes": ["recipe 1", "recipe 2"]
    }}
    """
    
    prompt = PromptTemplate(input_variables=["text"], template=prompt_template)
    chain = prompt | llm
    
    response = chain.invoke({{"text": raw_text}})
    # Clean output if Gemini adds ```json markdown
    content = response.content.replace("```json", "").replace("```", "").strip()
    return json.loads(content)