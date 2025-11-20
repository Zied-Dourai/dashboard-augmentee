# backend/ai_client.py
import os
from typing import List, Dict, Optional

from dotenv import load_dotenv
from openai import OpenAI

# Charge les variables du .env
load_dotenv()

# Initialise le client OpenAI
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def ask_dashboard_ai(
    question: str,
    context: Optional[str] = None,
    history: Optional[List[Dict[str, str]]] = None,
) -> str:
    """
    Joue le rôle d'API interne :
    - construit le prompt
    - envoie la requête à OpenAI
    - renvoie la réponse (texte)
    """

    if history is None:
        history = []

    system_prompt = (
        "Tu es une IA embarquée dans un dashboard métier. "
        "Tu expliques clairement les chiffres, les tendances, les anomalies. "
        "Tu peux proposer des pistes d'analyse, mais reste concret et pratique."
    )

    messages: List[Dict[str, str]] = [
        {"role": "system", "content": system_prompt},
    ]

    if context:
        messages.append(
            {
                "role": "system",
                "content": f"Contexte des données du dashboard : {context}",
            }
        )

    # Ajout de l'historique (chat)
    messages.extend(history)

    # Dernière question utilisateur
    messages.append({"role": "user", "content": question})

    # Appel OpenAI (style chat classique)
    completion = client.chat.completions.create(
        model="gpt-4.1-mini",  # ou autre modèle compatible
        messages=messages,
        temperature=0.2,
    )

    return completion.choices[0].message.content
