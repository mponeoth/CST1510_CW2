import pandas as pd
from groq import Groq


def ask_ai(question, df, api_key, model):

    mag = pd.to_numeric(
        df["mag"], errors="coerce"
    )

    depth = pd.to_numeric(
        df["depth_km"], errors="coerce"
    )

    context = f"""
    Total earthquakes: {len(df)}
    Average magnitude: {mag.mean():.2f}
    Maximum magnitude: {mag.max()}
    Minimum magnitude: {mag.min()}
    Average depth: {depth.mean():.2f} km
    Magnitude 5 or higher: {(mag >= 5).sum()}
    """

    client = Groq(api_key=api_key)

    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an earthquake data assistant. "
                    "Answer using the supplied statistics. "
                    "Do not invent information or predict earthquakes."
                )
            },
            {
                "role": "user",
                "content": f"Data:\n{context}\nQuestion:\n{question}"
            }
        ],
        max_completion_tokens=1000
    )

    return response.choices[0].message.content