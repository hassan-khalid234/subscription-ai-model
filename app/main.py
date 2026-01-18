from fastapi import FastAPI, HTTPException
from app.schemas import Subscription
from app.database import get_connection
from datetime import datetime, date
import requests

app = FastAPI(title="AI Subscription Intelligence System")

# -----------------------------
# HOME
# -----------------------------
@app.get("/")
def home():
    return {"status": "Subscription AI System is running"}

# -----------------------------
# ADD SUBSCRIPTION
# -----------------------------
@app.post("/subscriptions")
def add_subscription(subscription: Subscription):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO subscriptions (name, cost, last_used, frequency, category)
    VALUES (?, ?, ?, ?, ?)
    """, (
        subscription.name,
        subscription.cost,
        subscription.last_used.strftime("%Y-%m-%d"),
        subscription.frequency,
        subscription.category
    ))

    conn.commit()
    conn.close()

    return {"message": "Subscription added successfully"}

# -----------------------------
# SEND DATA TO n8n AI
# -----------------------------
@app.get("/subscription-ai")
def subscription_ai():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT name, cost, frequency, last_used, category
        FROM subscriptions
    """)
    rows = cursor.fetchall()
    conn.close()

    if not rows:
        raise HTTPException(status_code=404, detail="No subscriptions found")

    data = [
        {
            "name": r[0],
            "cost": r[1],
            "frequency": r[2],
            "last_used": r[3],
            "category": r[4]
        }
        for r in rows
    ]

    # 🔴 Replace with your n8n Cloud webhook URL
    N8N_WEBHOOK_URL = "https://hassanx.app.n8n.cloud/webhook/subscription-ai"

    try:
        response = requests.post(N8N_WEBHOOK_URL, json=data)
        return response.json()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))