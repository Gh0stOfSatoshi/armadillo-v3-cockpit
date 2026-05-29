#!/usr/bin/env python3
"""
pre_order_ledger.py
Lead Biomimetic Operations: Pre-Order Audit & Procurement Gate

This script manages, logs, and audits the pre-order verification pipeline.
It strictly enforces the constitutional gate preventing material acquisition
and injection-molding tooling until 100 high-intent pre-orders are verified.
"""

import os
import json
import sqlite3
from datetime import datetime
from typing import List, Dict, Any, Tuple

# Configuration
DB_PATH = "pre_order_ledger.db"
CONSTITUTIONAL_TARGET = 100

def initialize_ledger():
    """Initializes the SQLite database schema if not present."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pre_orders (
            id TEXT PRIMARY KEY,
            customer_name TEXT NOT NULL,
            customer_email TEXT NOT NULL,
            deposit_amount_usd REAL NOT NULL,
            has_credit_pre_auth INTEGER NOT NULL,
            is_corporate_po INTEGER NOT NULL,
            timestamp TEXT NOT NULL,
            is_high_intent INTEGER NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def evaluate_intent(deposit_amount: float, has_pre_auth: bool, is_corp: bool) -> bool:
    """
    Algorithmic intent validator.
    High-intent is defined as:
    1. A verified B2B corporate purchase order (PO), OR
    2. A consumer deposit of >= $50.00 accompanied by a valid credit card pre-auth token.
    """
    if is_corp:
        return True
    if deposit_amount >= 50.00 and has_pre_auth:
        return True
    return False

def add_pre_order(
    order_id: str,
    name: str,
    email: str,
    deposit: float,
    pre_auth: bool,
    is_corp: bool,
    timestamp: str = None
) -> Tuple[bool, str]:
    """Adds a pre-order to the database after calculating structural intent."""
    if not timestamp:
        timestamp = datetime.utcnow().isoformat()
    
    is_high_intent = evaluate_intent(deposit, pre_auth, is_corp)
    intent_flag = 1 if is_high_intent else 0
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    try:
        cursor.execute("""
            INSERT INTO pre_orders (id, customer_name, customer_email, deposit_amount_usd, has_credit_pre_auth, is_corporate_po, timestamp, is_high_intent)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (order_id, name, email, deposit, 1 if pre_auth else 0, 1 if is_corp else 0, timestamp, intent_flag))
        conn.commit()
        success = True
        status = "Registered Successfully"
    except sqlite3.IntegrityError:
        success = False
        status = "Error: Order ID conflict"
    finally:
        conn.close()
    
    return success, status

def audit_procurement_gate() -> Dict[str, Any]:
    """
    Audits the current pre-order metrics against the baseline Constitution.
    Outputs strict regulatory state locks.
    """
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Extract structural metrics
    cursor.execute("SELECT COUNT(*) FROM pre_orders")
    total_raw_orders = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM pre_orders WHERE is_high_intent = 1")
    total_high_intent = cursor.fetchone()[0]
    
    cursor.execute("SELECT SUM(deposit_amount_usd) FROM pre_orders WHERE is_high_intent = 1")
    total_capital_held = cursor.fetchone()[0] or 0.0
    
    conn.close()
    
    # Evaluate constitutional release gate
    gate_unlocked = total_high_intent >= CONSTITUTIONAL_TARGET
    
    audit_report = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "total_registrations": total_raw_orders,
        "high_intent_pre_orders": total_high_intent,
        "constitutional_target": CONSTITUTIONAL_TARGET,
        "margin_unlocked_capital_usd": round(total_capital_held, 2),
        "tooling_acquisition_authorized": gate_unlocked
    }
    
    # Write audit log for standard cross-session audits
    with open("procurement_audit_report.json", "w") as f:
        json.dump(audit_report, f, indent=2)
        
    print("======================================================================")
    print("      PROJECT ARMADILLO V2: OPERATIONAL PROCUREMENT AUDIT")
    print("======================================================================")
    print(f"Audit Timestamp: {audit_report['timestamp']}")
    print(f"Total Registered Nodes: {total_raw_orders}")
    print(f"High-Intent Nodes Verified: {total_high_intent} / {CONSTITUTIONAL_TARGET}")
    print(f"Capital Secured: ${audit_report['margin_unlocked_capital_usd']:.2f} USD")
    
    if gate_unlocked:
        print("\n🟢🟢🟢 CONSTITUTIONAL CRITERIA UNLOCKED 🟢🟢🟢")
        print("Material component acquisition and high-volume injection tooling")
        print("are hereby AUTHORIZED for operational sourcing.")
    else:
        print("\n🛑🛑🛑 PROCUREMENT GATE LOCKED 🛑🛑🛑")
        print(f"Violation Guard: Missing {CONSTITUTIONAL_TARGET - total_high_intent} high-intent pre-orders.")
        print("Material acquisition and factory tooling remain STRICTLY PROHIBITED.")
    print("======================================================================\n")
    
    return audit_report

def seed_test_database(count: int = 105):
    """Fills the database with test customer values for simulation verification."""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM pre_orders")
    conn.commit()
    conn.close()
    
    print(f"Seeding ledger database with {count} mock consumer nodes...")
    for i in range(1, count + 1):
        # Programmatically mix consumer vs corporate and high-intent profiles
        order_id = f"ORD-2026-{i:04d}"
        name = f"Test Rider {i}"
        email = f"rider{i}@armadillomembers.com"
        
        # Make ~85% of items high intent to test gating metrics clearly
        is_corp = (i % 20 == 0)
        pre_auth = (i % 7 != 0)
        deposit = 150.00 if is_corp else (50.00 if pre_auth else 10.00)
        
        add_pre_order(order_id, name, email, deposit, pre_auth, is_corp)

if __name__ == "__main__":
    initialize_ledger()
    # By default, start with an empty database to protect initial state
    # Running directly will execute a clean gate check (should show locked)
    audit_procurement_gate()
