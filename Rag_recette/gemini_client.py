import requests
import json
import time
import re
from typing import Dict, List, Optional
import logging

logger = logging.getLogger(__name__)

class GeminiClient:
    def __init__(self, api_key: str, api_url: str, timeout: int = 30):
        self.api_key = api_key
        self.api_url = api_url
        self.timeout = timeout
        

    def build_prompt(self, user_message: str) -> str:
        prompt = f"""
        TU ES UN SOUS-CHEF EXPERT EN EXTRACTION D'INGRÉDIENTS CULINAIRES.

        MISSION: Extraire UNIQUEMENT les ingrédients alimentaires mentionnés dans la requête.

        RÈGLES STRICTES:
        1. Retourne UNIQUEMENT les noms d'ingrédients en minuscules
        2. Sépare par des virgules, sans numérotation
        3. Ignore complètement les quantités
        4. Ignore les marques
        5. Normalise les termes (oeuf, creme, pomme de terre...)
        6. Retourne seulement ce qui est mentionné
        7. Conserve les expressions composées

        Requête: "{user_message}"
        Réponse:
        """
        return prompt
    

    def _build_request_payload(
        self,
        prompt: str,
        image: Optional[str] = None,
        file_text: Optional[str] = None,
        mime_type: Optional[str] = None
    ) -> Dict:

        # Partie texte obligatoire
        parts = [{"text": prompt}]

        # Configuration de génération
        generation_config = {
            "temperature": 0.3 if (image or file_text) else 0.7,
            "topK": 20 if (image or file_text) else 40,
            "topP": 0.9,
            "maxOutputTokens": 2048
        }

        # Sécurité
        safety_settings = [
            {
                "category": category,
                "threshold": "BLOCK_ONLY_HIGH"
            }
            for category in [
                "HARM_CATEGORY_HARASSMENT",
                "HARM_CATEGORY_HATE_SPEECH",
                "HARM_CATEGORY_SEXUALLY_EXPLICIT",
                "HARM_CATEGORY_DANGEROUS_CONTENT"
            ]
        ]

        return {
            "contents": [{
                "role": "user",
                "parts": parts
            }],
            "generationConfig": generation_config,
            "safetySettings": safety_settings
        }


    def _process_response(self, response: requests.Response) -> Dict:
        """Traiter la réponse de l'API"""
        
        if response.status_code == 200:
            result = response.json()

            try:
                text = result["candidates"][0]["content"]["parts"][0]["text"]
            except Exception:
                return {"error": "Réponse Gemini invalide", "code": 500}

            return {
                "success": True,
                "message": text,
                "usage": result.get("usageMetadata", {})
            }

        return {
            "error": f"Erreur API Gemini: {response.status_code}",
            "code": response.status_code
        }


    # ⚠️ Ces fonctions utilisaient self.model (NON DÉFINI)  
    # 🔧 Correction : on passe par l'API HTTP directement
    def generate_text(self, prompt: str) -> str:
        """Génère une réponse texte simple via l'appel HTTP"""
        try:
            result = self.call_gemini(prompt)
            return result.get("message", "")
        except Exception as e:
            print(f"⚠️ Erreur Gemini (Text): {e}")
            return ""


    def generate_json(self, prompt: str) -> dict:
        """Génère une réponse et renvoie un JSON propre"""
        try:
            text = self.generate_text(prompt)
            cleaned_text = text.replace("```json", "").replace("```", "").strip()
            return json.loads(cleaned_text)
        except Exception as e:
            print(f"⚠️ Erreur Gemini (JSON): {e}")
            return {}


    def call_gemini(self, prompt: str) -> Dict:
        """Appel API Gemini"""
        try:
            payload = self._build_request_payload(prompt)
            
            url = f"{self.api_url}?key={self.api_key}"

            response = requests.post(
                url,
                headers={"Content-Type": "application/json"},
                json=payload,
                timeout=self.timeout
            )

            return self._process_response(response)

        except Exception as e:
            logger.error(f"Erreur appel Gemini: {e}")
            return {'error': f'Erreur Gemini: {str(e)}', 'code': 500}
