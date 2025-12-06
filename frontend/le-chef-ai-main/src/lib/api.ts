const API_URL = "http://127.0.0.1:8000/generate";

export interface GenerateResponse {
  recipe: string;
}

export async function generateRecipe(prompt: string): Promise<GenerateResponse> {
  const response = await fetch(API_URL, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ prompt }),
  });

  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }

  return response.json();
}
