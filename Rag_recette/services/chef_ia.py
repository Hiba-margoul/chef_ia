from huggingface_hub import InferenceClient
from config import settings
from gemini_client import GeminiClient


class MoroccanChefAgent:
    def __init__(
        self,
        gemini_api_key: str,
        gemini_api_url: str = (
            "https://generativelanguage.googleapis.com/v1beta/models/"
            "gemini-2.0-flash:generateContent"
        )
    ):
        print("🤖 Initialisation de l'Agent Chef...")

        # Client Gemini
        self.gemini = GeminiClient(
            api_key=gemini_api_key,
            api_url=gemini_api_url,
            timeout=30
        )

        # Client HuggingFace (Qwen)
        self.hf_client = InferenceClient(
            model=settings.REPO_ID,
            token=settings.HF_TOKEN
        )

    # -----------------------
    # RÔLE 1 : ANALYSTE
    # -----------------------
    def _analyze_intent(self, user_input: str) -> dict:
        prompt = f"""
        Tu es un expert en cuisine marocaine.
        DEMANDE : "{user_input}"

        TA MISSION :
        1. Identifie le besoin (rapide, festif, économique…)
        2. Devine le plat marocain idéal
        3. Ajoute les ingrédients manquants

        Retourne un JSON strict :
        {{
          "besoin": "...",
          "plat": "...",
          "ingredients_base": "...",
          "ingredients_ajoutes": "..."
        }}
        """

        result = self.gemini.generate_json(prompt)

        if not result:
            return {
                "besoin": "Standard",
                "plat": "Plat Marocain Surprise",
                "ingredients_base": user_input,
                "ingredients_ajoutes": "Épices marocaines"
            }
        print("   ↳ Infos extraites :", result)
        return result

    # -----------------------
    # RÔLE 2 : CHEF CUISINIER
    # -----------------------
    def _cook_recipe(self, infos: dict) -> str:

        system_prompt = (
            "Tu es un grand chef marocain. "
            "Invente une recette originale et réalisable. "
            "Critères : saveur équilibrée, techniques marocaines, épices authentiques."
        )

        contexte = (
            f"\n\nMISSION :"
            f"\n- Plat : {infos['plat']}"
            f"\n- Besoin : {infos['besoin']}"
            f"\n- Ingrédients : {infos['ingredients_base']}"
            f"\n- Ajouts obligatoires : {infos['ingredients_ajoutes']}"
        )

        prompt_final = (
            f"<|im_start|>system\n{system_prompt + contexte}<|im_end|>"
            f"\n<|im_start|>user\nDonne la recette détaillée.<|im_end|>"
            f"\n<|im_start|>assistant\n"
        )

        try:
            print("   ↳ Génération de la recette avec Qwen...")
        
            return self.hf_client.text_generation(
                prompt_final,
                max_new_tokens=800,
                temperature=0.7,
                repetition_penalty=1.15,
                stop=["<|im_end|>", "# Conseils"],
                return_full_text=False
            )
        except Exception as e:
            return f"Erreur technique Qwen : {e}"

    # -----------------------
    # RÔLE 3 : ÉDITEUR
    # -----------------------
    def _polish_recipe(self, raw_text: str) -> str:
        if "Erreur" in raw_text:
            return raw_text

        prompt = f"""
        Tu es éditeur culinaire.
        Corrige le texte, nettoie-le, structure-le et formate-le en Markdown.

        RECETTE :
        {raw_text}
        """
        print("   ↳ Polissage de la recette avec Gemini...")
        return self.gemini.generate_text(prompt)

    # -----------------------
    # PIPELINE COMPLET
    # -----------------------
    def generate_full_recipe(self, user_input: str) -> str:
        print(f"🍳 Traitement de : {user_input}")

        infos = self._analyze_intent(user_input)
        print(f"   ↳ Analyse : {infos.get('plat', 'Inconnu')}")

        raw_recipe = self._cook_recipe(infos)
        final_recipe = self._polish_recipe(raw_recipe)

        return final_recipe


# === INSTANCE GLOBALE ===
chef_agent = MoroccanChefAgent(
    gemini_api_key=settings.GEMINI_API_KEY
)
