from gradio_client import Client

client = Client("hibamargoul2003/recette-marocaine-agent-ia1-space")
result = client.predict(
	system_prompt="Tu es un chef cuisinier expert qui propose des recettes détaillées et structurées utiliser les épices marocaine nécessaire et cohérent avec ingrediant.",
	user_prompt="Crée une recette détaillée avec ces ingrédients  aubergines et tomates.", 
	max_tokens=512,
	temperature=0.7,
	top_p=0.9,
	api_name="/generate_recipe"
)
print(result)