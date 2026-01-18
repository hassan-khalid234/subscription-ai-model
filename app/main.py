from fastapi import FastAPI, HTTPException
from app.schemas import Subscription
from app.database import get_connection
from datetime import date, datetime
import openai
import os

# -----------------------------
# OpenAI Configuration
# -----------------------------
openai.api_key = os.getenv("OPENAI_API_KEY")

app = FastAPI(title="Smart Subscription & Hidden Cost Detector")

# -----------------------------
# ANALYTICS LOGIC
# -----------------------------
def calculate_usage_score(subscription):
    score = 0

    freq = subscription["frequency"].lower()
    if freq == "daily":
        score += 50
    elif freq == "weekly":
        score += 30
    else:
        score += 10

    days_unused = (date.today() - subscription["last_used"]).days
    if days_unused < 7:
        score += 30
    elif days_unused < 30:
        score += 15

    return score

def calculate_risk_score(usage_score):
    return 100 - usage_score

def calculate_financial_leakage(usage_score, cost):
    return cost if usage_score < 40 else 0

def recommend_action(risk_score):
    if risk_score >= 60:
        return "Cancel"
    elif risk_score >= 30:
        return "Monitor"
    return "Keep"

# -----------------------------
# AI SUGGESTION (OPENAI)
# -----------------------------
def ai_suggestion(name, leakage, frequency):
    name = name.lower()

    if leakage == 0:
        return "Subscription usage is healthy. No action needed."

    if "netflix" in name:
        return "Netflix is underused. Consider Disney+ or Amazon Prime, or switch to a shared family plan."

    if "spotify" in name:
        return "Spotify is rarely used. Try YouTube Music free tier or cancel to save cost."

    if "gym" in name:
        return "Gym subscription appears unused. Consider pay-per-visit gyms or home workouts."

    if frequency.lower() == "rare":
        return "Subscription is rarely used. Consider canceling or downgrading the plan."

    return "Review usage and consider canceling or switching to a cheaper alternative."


# -----------------------------
# ROUTES
# -----------------------------
@app.get("/")
def home():
    return {"status": "Subscription AI system running"}

@app.post("/subscriptions")
def add_subscription(subscription: Subscription):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO subscriptions (name, cost, last_used, frequency, category)
            VALUES (?, ?, ?, ?, ?)
        """, (
            subscription.name,
            subscription.cost,
            str(subscription.last_used),
            subscription.frequency,
            subscription.category
        ))
        conn.commit()
        conn.close()
        return {"message": "Subscription added successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analyze")
def analyze_subscriptions():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM subscriptions")
        rows = cursor.fetchall()
        conn.close()

        result = []

        for row in rows:
            sub = {
                "id": row[0],
                "name": row[1],
                "cost": row[2],
                "last_used": datetime.strptime(row[3], "%Y-%m-%d").date(),
                "frequency": row[4],
                "category": row[5]
            }

            usage = calculate_usage_score(sub)
            risk = calculate_risk_score(usage)
            leakage = calculate_financial_leakage(usage, sub["cost"])
            action = recommend_action(risk)
            suggestion = ai_suggestion(
                sub["name"],
                leakage,
                sub["frequency"]
            )

            result.append({
                "id": sub["id"],
                "name": sub["name"],
                "usage_score": usage,
                "risk_score": risk,
                "monthly_leakage": leakage,
                "recommended_action": action,
                "ai_suggestion": suggestion
            })

        return {"analysis": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))