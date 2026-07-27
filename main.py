from fastapi import FastAPI, HTTPException
from datetime import datetime, date
import requests

from app.schemas import Subscription
from app.database import get_connection

app = FastAPI(title="AI Subscription Intelligence System")


# -----------------------------
# AI LOGIC
# -----------------------------
def get_ai_recommendations():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, cost, frequency, last_used, category
        FROM subscriptions
    """)

    rows = cursor.fetchall()
    conn.close()

    if not rows:
        return {"total_monthly_saving": 0, "recommendations": []}

    subscriptions = []
    for name, cost, frequency, last_used, category in rows:
        last_used_date = datetime.strptime(last_used, "%Y-%m-%d").date()
        days_unused = (date.today() - last_used_date).days

        subscriptions.append({
            "name": name,
            "cost": cost,
            "frequency": frequency,
            "last_used": last_used,
            "category": category,
            "days_unused": days_unused
        })

    response = requests.post(
        "https://hassanx.app.n8n.cloud/webhook/subscription-ai",
        json=subscriptions
    )

    if response.status_code != 200:
        raise HTTPException(status_code=500, detail="n8n webhook failed")

    ai_output = response.json()["suggestions"]

    enhanced = []
    for item in ai_output:
        sub = next(s for s in subscriptions if s["name"] == item["name"])

        if sub["days_unused"] >= 60:
            confidence = 95
        elif sub["days_unused"] >= 30:
            confidence = 85
        elif sub["days_unused"] >= 7:
            confidence = 70
        else:
            confidence = 50

        monthly_saving = sub["cost"] if item["action"] == "Cancel" else 0

        enhanced.append({
            "name": item["name"],
            "action": item["action"],
            "reason": item["reason"],
            "confidence": confidence,
            "monthly_saving": monthly_saving
        })

    return {
        "total_monthly_saving": sum(i["monthly_saving"] for i in enhanced),
        "recommendations": enhanced
    }


# -----------------------------
# ROUTES
# -----------------------------
@app.get("/")
def home():
    return {"status": "Subscription AI System is running"}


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


@app.get("/subscription-ai")
def subscription_ai():
    return get_ai_recommendations()
