from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import os
# Import de ta classe (assure-toi que le fichier s'appelle agent.py)
from RecipeCodeAgent import RecipeGeneratorAgent 

# --- CONFIGURATION ---
app = FastAPI(
    title="API Chef Marocain IA",
    description="API pour générer des recettes marocaines via Gemini et Hugging Face",
    version="1.0"
)

# Initialisation de l'agent (Une seule fois au démarrage)
# Idéalement, mets ta clé dans une variable d'environnement
GEMINI_KEY = "AIzaSyA4r9u-pdSuAQsEb22eEgz2p1loK2lx5ms" 
HF_SPACE = "hibamargoul2003/recette-marocaine-agent-ia1-space"

try:
    recipe_agent = RecipeGeneratorAgent(
        gemini_api_key=GEMINI_KEY, 
        hf_space_name=HF_SPACE
    )
    print("✅ Agent IA chargé avec succès.")
except Exception as e:
    print(f"❌ Erreur lors du chargement de l'agent : {e}")

# --- MODÈLES DE DONNÉES (Pydantic) ---
class RecipeRequest(BaseModel):
    query: str  # Ex: "J'ai des tomates et de la viande hachée"

class RecipeResponse(BaseModel):
    success: bool
    ingredients_detected: List[str]
    recipe_text: str
    generation_time: float
    error: Optional[str] = None

# --- ROUTE API ---
@app.post("/generate", response_model=RecipeResponse)
async def generate_recipe_endpoint(request: RecipeRequest):
    """
    Route principale pour générer une recette.
    Prend en entrée une phrase utilisateur et retourne la recette structurée.
    """
    if not request.query:
        raise HTTPException(status_code=400, detail="La requête ne peut pas être vide.")

    # Appel de ton agent
    result = recipe_agent.generate_recipe(request.query)

    if result["success"]:
        return RecipeResponse(
            success=True,
            ingredients_detected=result["reformulation"]["validated_ingredients"],
            recipe_text=result["recipe"],
            generation_time=result["response_time"]
        )
    else:
        return RecipeResponse(
            success=False,
            ingredients_detected=[],
            recipe_text="",
            generation_time=0.0,
            error=result.get("error", "Erreur inconnue")
        )

# Route de santé (pour vérifier que l'API tourne)
@app.get("/")
def health_check():
    return {"status": "online", "message": "L'API Chef Marocain est prête 👨‍🍳"}