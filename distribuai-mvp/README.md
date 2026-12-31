# DistribuAI MVP

**Autonomous Business Network & AI-Powered Distribution Infrastructure**

> Businesses keep their existing billing and ERP software.  
> Their AI agents coordinate stock replenishment, supplier discovery, quotations and authorized purchase orders across a trusted business network.

This repository contains the **MVP foundation** for DistribuAI — a software-agnostic coordination layer for retailers, distributors and manufacturers.

---

## Vision

Traditional distribution still relies heavily on phone calls, WhatsApp and manual follow-up.  
DistribuAI introduces **agent-to-agent business communication** so that stock shortages automatically trigger structured replenishment requests, multi-supplier quotations, rule-based comparison and (permissioned) purchase order generation.

---

## MVP Scope (Current Focus)

- 5 retailers + 2 distributors + 1 product category (pilot in Tirupati recommended)
- One retailer billing connector + one distributor inventory/order connector
- Inventory sync + sales velocity + days-of-cover
- Retailer Agent, Distributor Agent, Mediator Agent
- Quotation collection → offer comparison → human approval → Purchase Order
- Strong audit trail and tenant isolation
- **Out of scope for v1**: payments, complex autonomous negotiation, full logistics marketplace, dozens of connectors

---

## Architecture Overview

```
Existing Business Systems (Billing / ERP)
        ↓ (Connectors)
Event Processing + Normalized Data Services
        ↓
Business Agents (Retailer / Distributor / Manufacturer)
        ↓
Mediator Agent (orchestration + matching)
        ↓
Purchase Order + Fulfilment integrations
```

**Tech Stack (MVP)**
- Backend: Python + FastAPI
- Database: PostgreSQL
- Events: Redis / simple queue (Kafka later if needed)
- Agents: Structured tool-calling + deterministic backend validation
- Frontend: Next.js (coming next)
- Auth & multi-tenancy: Built-in from day one

---

## Project Structure

```
backend/
├── app/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── models/          # SQLAlchemy models
│   ├── schemas/         # Pydantic schemas
│   ├── api/             # API routes
│   ├── agents/          # Retailer, Distributor, Mediator agents
│   └── services/        # Business logic
├── requirements.txt
docker-compose.yml
README.md
```

---

## Quick Start

```bash
# 1. Clone
git clone https://github.com/Venu200723/distribuai-mvp.git
cd distribuai-mvp

# 2. Start PostgreSQL + Redis
docker compose up -d

# 3. Backend
cd backend
python -m venv venv
source venv/bin/activate   # or venv\Scripts\activate on Windows
pip install -r requirements.txt

# 4. Run API
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

API docs will be available at: http://localhost:8000/docs

---

## Core Domain Models

- **Business** (Retailer / Distributor / Manufacturer)
- **Product** (with common mapping)
- **Inventory** (on-hand, reserved, available, in-transit)
- **ReplenishmentRequest**
- **SupplierOffer / Quote**
- **PurchaseOrder**
- **AuditEvent**

---

## Agent Responsibilities (MVP)

| Agent              | Responsibility                                      |
|--------------------|-----------------------------------------------------|
| Retailer Agent     | Monitor stock, create replenishment requests, compare offers |
| Distributor Agent  | Respond with availability, price, MOQ, delivery estimate |
| Mediator Agent     | Route requests, collect quotes, track workflow state |
| (Future) Forecast  | Days-of-cover & stockout risk                       |
| (Future) Logistics | Dispatch & delivery milestones                      |

---

## Roadmap Alignment

This foundation follows the 20-week execution plan from the DistribuAI Startup Blueprint:

- Weeks 1–4: Customer discovery + data mapping (manual for now)
- Weeks 5–8: Connectors + canonical data model ← **we are here**
- Weeks 9–12: Agents + Mediator
- Weeks 14–17: Controlled live pilot with human approval

---

## Product Promise

**Businesses keep their software. Their AI agents do the coordination.**

---

Built with focus on reliability, auditability and permissioned autonomy.
