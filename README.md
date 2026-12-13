# 🧵 StitchFlow
### The Complete Buying House Management System for the Global Garment Industry

![StitchFlow Banner](https://via.placeholder.com/1200x400/4F46E5/FFFFFF?text=StitchFlow+Buying+House+OS)

> **Tagline:** Run your buying house without Excel. From buyer inquiry to shipment — manage styles, samples, costing, TNA, orders, factories, quality, and payments in one modern SaaS platform.

---

## 📖 About StitchFlow
StitchFlow is a B2B SaaS platform built specifically for **garment buying houses and merchandisers** operating in Bangladesh, Vietnam, Jordan, Cambodia, India, and Turkey.

Buying houses sit between international brands and local factories — managing hundreds of styles, samples, orders, and shipments simultaneously. Today, this entire workflow runs on scattered Excel sheets, WhatsApp threads, and email chains. StitchFlow replaces all of it with one centralized, automated, and beautiful system.

---

## 🎯 Vision & Mission
- **Vision:** Become the operating system for every garment buying house worldwide.
- **Mission:** Help merchandisers reduce sample approval time, eliminate costing errors, prevent shipment delays, and track real-time profitability per order.

---

## 👥 Target Users
1. **Buying House Owners** — need profitability & compliance overview
2. **Merchandisers** — daily power users (styles, samples, orders, TNA)
3. **Quality Managers** — inspection reports, AQL, defect tracking
4. **Documentation/Logistics Teams** — LC, shipping docs, customs
5. **Accounts Team** — buyer payments, factory payments, commission

---

## 🛠️ Tech Stack
- **Backend:** Python (Django + Django REST Framework)
- **Frontend:** React.js + Tailwind CSS (Modern, Gradient-Flow UI)
- **Database:** PostgreSQL (Multi-tenant, schema-based isolation)
- **Auth:** JWT + Role-Based Access Control
- **File Storage:** AWS S3 / Cloudflare R2 (tech packs, sample photos, reports)
- **Notifications:** Email (SendGrid) + WhatsApp Business API + SMS
- **Payments:** Stripe / Paddle (global), SSLCommerz (BD)
- **Hosting:** DigitalOcean / AWS (Dockerized)

---

## 🎨 Design System
- **Primary Gradient:** `from-indigo-500 via-purple-500 to-pink-500`
- **Background:** `bg-slate-50` (dashboard), `bg-white` (cards)
- **Typography:** Inter / Poppins
- **Style:** Clean, minimal, mobile-first, no visual overload
- **Reference vibe:** Linear.app + Stripe Dashboard + Notion

---

## 📦 Core Modules (Buying House Workflow)

### 🟢 Phase 1: MVP — "The Merchandiser OS" (Month 1-2)
- [ ] **Buyer Management** — brands/retailers, contacts, order history, terms
- [ ] **Factory/Supplier Management** — manufacturing partners, capacity, ratings
- [ ] **Style Management** — style ID, tech pack, BOM, artwork, versioning
- [ ] **Sample Tracking** — Proto → Fit → SMS → PP → TOP → Shipment pipeline
- [ ] **Costing Engine** — fabric + CM + trims + freight + margin (auto-calc)
- [ ] **Order Management** — Buyer PO → Factory PO, status pipeline
- [ ] **User Roles** — Owner, Merchandiser, QC, Accounts, Docs

### 🟡 Phase 2: Automation — "The Killer Features" (Month 3-4)
- [ ] **TNA Calendar (Time & Action)** — auto-generated milestones per order
- [ ] **Delay Alerts** — fabric late? sample pending? shipment risk? auto-flag
- [ ] **Quotation Builder** — PDF with buyer branding
- [ ] **Payment Tracking** — receivable (buyer) + payable (factory) + commission
- [ ] **Production Monitoring** — factory-wise daily output, line efficiency
- [ ] **WhatsApp/Email Automation** — buyer updates, factory reminders
- [ ] **Document Library** — tech packs, approvals, certificates, per-style

### 🔵 Phase 3: Scale — "Full Buying House OS" (Month 5-6)
- [ ] **Quality Management** — inline/final inspection, AQL, defect log, CAP
- [ ] **Shipping & Logistics** — booking, packing list, invoice, CO, LC docs
- [ ] **Compliance Hub** — BSCI, WRAP, ISO, audit tracker, expiry alerts
- [ ] **Analytics Dashboard** — OTD%, profit per buyer, factory performance
- [ ] **Buyer Portal** — read-only access for brands to track their orders
- [ ] **Multi-language** — English (default), Bangla, Vietnamese, Arabic
- [ ] **API & Webhooks** — for ERP integrations (SAP, Oracle, Tally)

---

## 🚀 Development Workflow
Strict **step-by-step, test-driven** approach:
1. Define schema/logic for current step
2. Write backend code (Django)
3. Write frontend code (React + Tailwind)
4. Run locally, test, fix
5. Commit, move to next step

*No bulk zip files. We build block by block, test each block, then move on.*

---

## 📊 Project Status
| Module | Status | Last Updated |
|--------|--------|--------------|
| Repo Setup | ✅ Done | Dec 13, 2026 |
| README & Docs | ✅ Done | Dec 13, 2026 |
| Django Project Init | ⚪ Pending | - |
| Database Schema | ⚪ Pending | - |
| Auth (JWT + RBAC) | ⚪ Pending | - |
| Buyer Module | ⚪ Pending | - |
| Factory Module | ⚪ Pending | - |
| Style + Sample Module | ⚪ Pending | - |
| Costing Engine | ⚪ Pending | - |
| Order Module | ⚪ Pending | - |
| TNA Calendar | ⚪ Pending | - |
| Frontend Dashboard | ⚪ Pending | - |

---

## 🤝 For Developers
- **Code Style:** PEP8 (Python), ESLint (React)
- **Comments:** Minimal, only where logic is non-obvious. In English.
- **Branching:** `main` (stable), `dev` (testing), `feature/[name]`

---

*Built with ❤️ for the global garment buying house community.*


┌─────────────────────────────────────────────────────────────────┐
│                    STITCHFLOW CORE FLOW                         │
└─────────────────────────────────────────────────────────────────┘

  🌍 BUYER (Brand/Retailer)
       │
       │ 1. Inquiry / RFQ
       ▼
  🏢 BUYING HOUSE (Your User)
       │
       ├── 2. Style Development (Tech Pack + BOM)
       ├── 3. Costing Calculation (Fabric + CM + Trims + Margin)
       ├── 4. Quotation Sent to Buyer
       ├── 5. Buyer Approves → PO Issued
       │
       ├── 6. TNA Calendar Auto-Generated 📅
       │      ├── Fabric Booking Deadline
       │      ├── Fabric In-House Deadline
       │      ├── Proto Sample → Fit → SMS → PP → TOP
       │      ├── Production Start Date
       │      ├── Inline Inspection
       │      ├── Final Inspection
       │      └── Shipment Date
       │
       ├── 7. Factory PO Issued
       ├── 8. Production Monitoring (Daily)
       ├── 9. Quality Inspections (AQL Reports)
       ├── 10. Shipping & Documents (LC, BL, Invoice, PL, CO)
       ├── 11. Payment Collection (Buyer → House → Factory)
       └── 12. Profit Calculation (Commission + Markup)
       │
       ▼
  🏭 FACTORY (Manufacturing Partner)

  Excel-এ TNA:

  | Activity          | Planned Date | Actual Date | Status   |
|-------------------|--------------|-------------|----------|
| Order Received    | 2026-12-01   | 2026-12-01  | ✅ Done  |
| Fabric Booking    | 2026-12-05   | 2026-12-07  | ⚠️ Late  |
| Fabric In-House   | 2026-12-20   | -           | 🔄 Pending|
| PP Sample Approve | 2026-12-25   | -           | ⏳ Upcoming|
| Production Start  | 2027-01-05   | -           | ⏳ Upcoming|
| Shipment          | 2027-01-30   | -           | ⏳ Upcoming|