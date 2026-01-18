from fastapi import FastAPI,HTTPException
from app.schemas import Subscription
import sqlite3
from datetime import date,datetime

# -----------------------------
# ANALYTICS & ML LOGIC
# -----------------------------
def calculate_usage_score(subscription):
    score = 0

    # Frequency weight
    freq = subscription['frequency'].lower()
    if freq == "daily":
        score += 50
    elif freq == "weekly":
        score += 30
    else:
        score += 10

    # Recency weight
    days_unused = (date.today() - subscription['last_used']).days
    if days_unused < 7:
        score += 30
    elif days_unused < 30:
        score += 15
    # else: 0 points

    return score

def calculate_risk_score(usage_score):
    return 100 - usage_score

def calculate_financial_leakage(usage_score, cost):
    if usage_score < 40:  # threshold for underused subscription
        return cost  # monthly leakage
    return 0

def recommend_action(risk_score):
    if risk_score >= 60:
        return "Cancel"
    elif risk_score >= 30:
        return "Monitor"
    else:
        return "Keep"

app = FastAPI(title="AI Subscription Intelligence System")

@app.get("/")
def home():
    return {"message": "Subscription AI System is running"}

@app.post("/subscriptions")
def add_subscription(subscription: Subscription):
    try:
        conn = sqlite3.connect("subscriptions.db", check_same_thread=False)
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
        return {"message": f"Subscription '{subscription.name}' added successfully!"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/analyze")
def analyze_subscriptions():
    try:
        conn = sqlite3.connect("subscriptions.db", check_same_thread=False)
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM subscriptions")
        rows = cursor.fetchall()
        conn.close()

        analyzed = []
        for row in rows:
            sub = {
                'id': row[0],
                'name': row[1],
                'cost': row[2],
                'last_used': datetime.strptime(row[3], "%Y-%m-%d").date(),
                'frequency': row[4],
                'category': row[5]
            }

            usage = calculate_usage_score(sub)
            risk = calculate_risk_score(usage)
            leakage = calculate_financial_leakage(usage, sub['cost'])
            action = recommend_action(risk)

            analyzed.append({
                "id": sub['id'],
                "name": sub['name'],
                "usage_score": usage,
                "risk_score": risk,
                "monthly_leakage": leakage,
                "recommended_action": action
            })

        return {"analysis": analyzed}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
