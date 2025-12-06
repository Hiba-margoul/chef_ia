import json
import time
import re
from typing import Dict, List, Tuple
# Assure-toi d'importer Client de gradio_client
from gradio_client import Client 
from gemini_client import GeminiClient

class RecipeGeneratorAgent:
    def __init__(self, gemini_api_key: str, 
                 hf_space_name: str = "hibamargoul2003/recette-marocaine-agent-ia1-space",
                 gemini_api_url: str = "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent"):
        
        # Initialisation de Gemini pour l'extraction d'ingrédients
        self.gemini_client = GeminiClient(
            api_key=gemini_api_key,
            api_url=gemini_api_url,
            timeout=30
        )
        
        # Initialisation du client Gradio (Hugging Face)
        print(f"🔄 Connexion au Space Hugging Face : {hf_space_name}...")
        self.hf_client = Client(hf_space_name)
        print("✅ Connecté au Space.")

    def extract_ingredients_with_gemini(self, user_input: str) -> Tuple[List[str], List[str]]:
        try:
            prompt = self.gemini_client.build_prompt(user_input)
            gemini_response = self.gemini_client.call_gemini(prompt)
            
            if not gemini_response.get('success', False):
                print(f"⚠️ Erreur Gemini: {gemini_response.get('error', 'Erreur inconnue')}")
                return self._fallback_extraction(user_input), []
            
            extracted_text = gemini_response.get('message', '').strip()
            # Nettoyage de la réponse
            raw_ingredients = self._clean_gemini_response(extracted_text)
            
            return raw_ingredients
            
        except Exception as e:
            print(f"❌ Erreur Gemini: {e}")
            return self._fallback_extraction(user_input), []

    def _clean_gemini_response(self, response_text: str) -> List[str]:
        # Supprime les numéros, puces et caractères spéciaux
        cleaned = re.sub(r'^\d+\.\s*', '', response_text)
        cleaned = re.sub(r'[-•*]\s*', '', cleaned)
        cleaned = re.sub(r'["\']', '', cleaned)
        
        ingredients = []
        for ing in cleaned.split(','):
            ing_clean = ing.strip().lower()
            if ing_clean and len(ing_clean) > 2:
                ing_clean = self._normalize_ingredient(ing_clean)
                ingredients.append(ing_clean)
        return ingredients

    def _normalize_ingredient(self, ingredient: str) -> str:
        normalization_map = {
            'œuf': 'oeuf', 'œufs': 'oeuf',
            'pommes de terre': 'pomme de terre', 'pdt': 'pomme de terre',
            'crème fraîche': 'creme', 'beurre doux': 'beurre',
            'huile d olive': 'huile olive', "huile d'olive": "huile olive",
            'jus de citron': 'citron'
        }
        return normalization_map.get(ingredient, ingredient)

    def _fallback_extraction(self, user_input: str) -> List[str]:
        # Extraction simple si Gemini échoue
        words = re.findall(r'[a-zA-ZÀ-ÿ]{3,}', user_input.lower())
        return list(set(words)) # Retourne juste les mots uniques pour l'instant

    def reformulate_for_api(self, user_input: str) -> Dict:
        print(f"📝 Requête originale: {user_input}")
        
        validated_ingredients = self.extract_ingredients_with_gemini(user_input)
        
        if not validated_ingredients:
            print("⚠️ Aucun ingrédient validé, utilisation du fallback")
            validated_ingredients = self._fallback_extraction(user_input)
        
        ingredients_string = ", ".join(validated_ingredients)
        print(f"🥗 Ingrédients identifiés: {ingredients_string}")
        
        return {
            "original_query": user_input,
            "validated_ingredients": validated_ingredients,
            "api_format": ingredients_string
        }

    def generate_recipe(self, user_input: str) -> Dict:
        start_time = time.time()
        
        try:
            # Étape 1: Extraction des ingrédients
            reformulation_result = self.reformulate_for_api(user_input)
            ingredients_clean = reformulation_result["api_format"]

            # Si aucun ingrédient n'est trouvé, on utilise l'input brut
            ingredients_to_send = ingredients_clean if ingredients_clean else user_input

            print("🚀 Envoi vers l'API Gradio...")
            
            # Étape 2: Appel via Gradio Client (Ton code modifié est ici)
            result = self.hf_client.predict(
                system_prompt="Tu es un chef cuisinier expert qui propose des recettes détaillées et structurées utiliser les épices marocaine nécessaire et cohérent avec ingrediant.",
                user_prompt=f"Crée une recette détaillée avec ces ingrédients : {ingredients_to_send}.", 
                max_tokens=512,
                temperature=0.7,
                top_p=0.9,
                api_name="/generate_recipe"
            )
            
            response_time = time.time() - start_time
            print(f"✅ Recette reçue en {response_time:.1f}s")

            # Le résultat de predict est généralement directement la string (ou un tuple selon l'API)
            # On assume ici que c'est la string de réponse
            return {
                "success": True,
                "reformulation": reformulation_result,
                "recipe": result,
                "response_time": response_time
            }

        except Exception as e:
            print(f"❌ Erreur lors de la génération: {e}")
            return {
                "success": False,
                "error": str(e),
                "reformulation": reformulation_result if 'reformulation_result' in locals() else None
            }

    def process_user_request(self, user_input: str) -> str:
        result = self.generate_recipe(user_input)
        
        if result["success"]:
            response = f"""
🍳 **RECETTE GÉNÉRÉE**

📋 **Ingrédients détectés:** {', '.join(result['reformulation']['validated_ingredients'])}

👨‍🍳 **Recette:**
{result['recipe']}

⏱  **Temps de génération:** {result['response_time']:.1f}s
"""
        else:
            response = f"""
❌ **ERREUR**
Impossible de générer la recette.
Détail: {result.get('error')}
"""
        return response