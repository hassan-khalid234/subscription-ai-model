from fastapi import FastAPI
from app.schemas import Subscription
import sqlite3

app = FastAPI(title="AI Subscription Intelligence System")

@app.get("/")
def home():
    return {"message": "Subscription AI System is running"}

@app.post("/subscriptions")
def add_subscription(subscription: Subscription):
    conn = sqlite3.connect("subscriptions.db")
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