# AutoFinex Customer Mobile App — Complete Developer Handover Guide

> **Audience:** Backend (Python / FastAPI / SQLAlchemy 2.x Async / Pydantic v2) and Mobile (Flutter Android & iOS) engineering teams building the **AutoFinex Customer Mobile App**.  
> **Database Engine:** Shared Production **PostgreSQL 18.0+** (2 schemas: `public` + `ai_ro`; 144 logical tables + 2 default partitions; 99 ENUMs; 82 functions; 72 triggers; 478 indexes; 53 views).  
> **Confidentiality Notice:** Raw `.sql` files, AutoFinex Desktop source code, and subscription commercial pricing amounts are intentionally excluded from this package. Every table, column, ENUM, trigger, function, feature gate, and sync rule required for 100% independent delivery is documented inside this repository.

---

## Table of Contents

1. [Project Architecture & Desktop-to-Customer App Sync](#1-project-architecture--desktop-to-customer-app-sync)
2. [Customer App End-to-End Feature Blueprint](#2-customer-app-end-to-end-feature-blueprint)
3. [Subscription Plans & Feature Gating Matrix (v3.1)](#3-subscription-plans--feature-gating-matrix-v31)
4. [Technology Stack & Environment Setup](#4-technology-stack--environment-setup)
5. [Python Model Usage & Unassigned Tables Catalog](#5-python-model-usage--unassigned-tables-catalog)
6. [SQLAlchemy 2.x, Pydantic v2 & PostgreSQL ENUM Handling](#6-sqlalchemy-2x-pydantic-v2--postgresql-enum-handling)
7. [Database Functions & Triggers Warning (PostgreSQL-Owned Logic)](#7-database-functions--triggers-warning-postgresql-owned-logic)
8. [Flutter Integration Guidelines](#8-flutter-integration-guidelines)
9. [API Development Standards](#9-api-development-standards)
10. [Step-by-Step Implementation Checklist](#10-step-by-step-implementation-checklist)
11. [Known Limitations, Cross-File Conflicts & Customer App Schema Gaps](#11-known-limitations-cross-file-conflicts--customer-app-schema-gaps)
12. [Strict Developer Restrictions & Schema Governance](#12-strict-developer-restrictions--schema-governance)

---

## 1. Project Architecture & Desktop-to-Customer App Sync

### 1.1 High-Level Shared-Database Ecosystem

AutoFinex runs a **single authoritative PostgreSQL 18+ database** shared by four coordinated runtime clients:

```text
┌────────────────────────────────────────────────────────────────────────────┐
│                        SHARED POSTGRESQL 18+ DATABASE                      │
│  public schema (144 base tables, 99 ENUMs, 82 functions, 72 triggers)      │
│  ai_ro schema  (45 security_barrier views for single-tenant Staff AI SQL)  │
│  RLS: 55 tables / 110 policies isolating autofinex_voice_ro                │
└───────────┬───────────────────────┬────────────────────────┬───────────────┘
            │                       │                        │
            ▼                       ▼                        ▼
┌───────────────────────┐ ┌──────────────────────┐ ┌─────────────────────────┐
│ AutoFinex Desktop/Web │ │ AutoFinex Voice AI   │ │ Customer Mobile App     │
│ (Finance Company ERP) │ │ (Telecalling Engine) │ │ (YOUR TEAM BUILDS THIS) │
│ • Hosts vehicles      │ │ • autofinex_voice_ro │ │ • FastAPI + asyncpg     │
│ • Reviews Loan Entry  │ │ • Reads live ledger  │ │ • SQLAlchemy 2.x Async  │
│   -> Requests         │ │ • Auto-cancels calls │ │ • Pydantic v2           │
│ • Approves & converts │ │   when Customer App  │ │ • Flutter (Android/iOS) │
│ • Tracks live GPS map │ │   EMI payment lands! │ │                         │
└───────────────────────┘ └──────────────────────┘ └─────────────────────────┘
```

### 1.2 Multi-Tenant Identity Bridge (`customer_accounts` <-> `mob_customers` <-> `customers`)

Understanding the two distinct "customer" tables is essential before writing a single query:

| Table | Scope | Purpose |
| :--- | :--- | :--- |
| `public.customer_accounts` | **Global (1 per human mobile user)** | Mobile app login identity keyed by unique `mobile_number`. Stores consent flags (`location_tracking_consent`, `push_notifications_consent`), `biometric_lock_enabled`, and profile completeness. |
| `public.customers` | **Tenant-Scoped (1 per Finance Company loan account)** | Finance company's borrower ledger row with tenant-unique `(finance_id, hplno)` and `(finance_id, aadhar_id)`. A single human borrowing from 3 different finance companies has **1** row in `customer_accounts` and **3** rows in `customers`. |
| `public.mob_customers` | **Cross-Finance Junction Table** | Maps `(customer_account_id)` -> `(customer_id, finance_id, aadhar_id)` with `UNIQUE(customer_id)` and composite FK `(finance_id, aadhar_id) -> customers(finance_id, aadhar_id)`. |

- **Automatic Sync Trigger (`trg_customers_auto_link`):** Whenever any finance company creates or updates a `customers` row with an `aadhar_id` that already exists on another `mob_customers` link, PostgreSQL automatically inserts a new `mob_customers` link for that `customer_account_id`!
- **First-Time Phone Matching:** On a user's first OTP login when `mob_customers` has zero rows yet, your FastAPI onboarding service should search `contacts` (`phone_e164 = '+91...'`, `contact_type = 'customer'`) to discover existing finance-company `customers` rows and link them into `mob_customers` (verified via OTP ownership of that phone number).

### 1.3 Desktop-to-Customer App Sync Flows (Zero Manual Re-Entry)

| Domain | Direction | Shared Tables / Functions | Exact Sync Behavior |
| :--- | :--- | :--- | :--- |
| **Vehicle Marketplace** | Desktop -> Mobile | `vehicle_detail`, `vehicle_info`, `vehicle_media`, `vehicle_assured` | Finance company marks a vehicle `status = 'hosted'` in Desktop ERP. Mobile API queries **only** `status = 'hosted'` for active online finance companies. The instant Desktop changes status to `'sold'`, `'sales'`, or `'available'`, it disappears from Customer App listings and wishlists. |
| **Loan Requests** | Mobile -> Desktop -> Mobile | `loan_applications`, `loan_application_stage_history`, `addresses`, `kyc_documents`, `loan_terms_agreements`, `loans`, `delivery_checklist` | Customer submits 4-step form -> saved in `loan_applications` (`application_source = 'mobile'`, `status = 'submitted'`). Desktop **Loan Entry -> Requests** reads all 73 fields directly (**zero re-entry**). Once Finance Company approves AND customer confirms T&C + OTP, conversion allocates `hplno` via `fn_allocate_next_hplno()` and creates `customers` + `loans` + `mob_customers` + `delivery_checklist`. |
| **EMI Payments** | Mobile -> Desktop + Voice AI | `finance_bank_accounts`, `mobile_app_payment`, `payments`, `sub_due`, `receipts`, `fn_process_customer_payment()` | Customer pays online -> settles into Finance Company's primary `finance_bank_accounts` row -> verified webhook invokes `fn_process_customer_payment()` -> updates `payments`/`sub_due` -> Desktop passbook updates instantly AND File 3 triggers (`trg_voice_reconcile_on_payment_ins`) automatically clear pending PTPs and cancel scheduled AI Voice collection calls! |
| **Live GPS Tracking** | Mobile -> Desktop | `customer_live_locations`, `fn_record_customer_live_location()`, `vw_customer_live_tracking` | Flutter app sends GPS pings -> FastAPI calls `fn_record_customer_live_location()` -> Desktop Customer Locator renders live coordinates, home geofence distance, and risk score immediately. |

---

## 2. Customer App End-to-End Feature Blueprint

### A. Authentication (OTP-First Login)

1. **Primary Login Channel — WhatsApp OTP:**
   - Generate a cryptographically random 6-digit OTP (`secrets.randbelow(1_000_000)` formatted `06d`), hash with Argon2id or SHA-256 + server pepper, and persist in `public.otp_verifications` (`mobile_number`, `otp_hash`, `purpose = 'login_or_signup'`, `expires_at = NOW() + 5 minutes`, `is_verified = false`, `attempt_count = 0`).
   - Dispatch via WhatsApp Business API first (checking platform-managed WhatsApp or owner WABA config).
2. **Fallback Login Channel — Standard SMS OTP:**
   - Automatically trigger DLT transactional SMS OTP if WhatsApp delivery fails/times out, OR immediately when the user taps **"Send via SMS"** (`preferred_channel = 'sms'`).
   - *(See Section 11 Schema Gap #5 regarding adding `delivery_channel` audit columns via DB owner SCR.)*
3. **Verification & 90-Day Persistent Sessions:**
   - Enforce brute-force lockout (`attempt_count >= 5` -> reject & expire OTP) and constant-time hash comparison (`hmac.compare_digest`).
   - Mark `otp_verifications.is_verified = true`, upsert `customer_accounts`, issue a short-lived JWT access token (`15–30 min`) + opaque random refresh token whose hash is stored in `public.refresh_tokens` (`customer_account_id = account.id`, `user_id = NULL`, `expires_at = NOW() + 90 days`, `device_id`, `device_name`, `platform`).
   - Rotate refresh tokens on every refresh (`revoked_at = NOW()` on old token, insert new token) so compromised tokens are detected immediately.
   - Support local biometric/MPIN unlock controlled by `customer_accounts.biometric_lock_enabled`.

---

### B. Second-Hand Vehicle Marketplace (Flipkart / Amazon Style)

1. **STRICT Hosted-Only Visibility Rule (Non-Negotiable):**
   - Every marketplace browse, search, detail, wishlist, and Customer AI inventory query **MUST** include ALL three predicates:
     ```sql
     WHERE vd.status = 'hosted'::vehicle_status_enum
       AND fd.is_active = 1
       AND public.has_feature(fd.owner_id, 'customer_app') = true
     ```
   - Vehicles with `status` in `('available', 'sales', 'seized', 'sold')` or belonging to offline/inactive tenants (`A1` or expired subscription) **MUST NEVER** leak in any API response or error message.
2. **Category-Wise Browsing & Filtering:**
   - Join `vehicle_detail vd` -> `LEFT JOIN vehicle_info vi ON vi.id = vd.vehicle_info_id` -> `JOIN finance_detail fd ON fd.id = vd.finance_id`.
   - Expose categories derived from `vehicle_info.body_type` (`bike`, `scooter` -> Two-Wheelers; `sedan`, `hatchback`, `suv`, `muv`, `coupe`, `convertible` -> Four-Wheelers), plus filters for `fuel_type`, `transmission`, `deal_type`, `brand`, `make_year`, `final_price`, `emi_from`, `minimum_down_payment`, city/district (from finance company's `addresses` row), and trigram search (`pg_trgm`) on `brand`/`model_name`.
   - Attach ordered gallery images from `vehicle_media` (`ORDER BY is_primary DESC, display_order ASC`) and assurance badges from `vehicle_assured`.
3. **Like / Wishlist & Add to Cart:**
   - **Wishlist:** Backed directly by `public.wishlist` (`UNIQUE(customer_account_id, vehicle_detail_id)`). When listing a customer's wishlist, join `vehicle_detail` and flag/hide any item whose `status` changed away from `'hosted'`.
   - **Cart:** No `cart_items` table exists in the current SQL schema *(Section 11 Schema Gap #1)*. Do **NOT** create unauthorized tables directly in PostgreSQL — submit a Schema Change Request to the DB owner for `customer_cart_items (customer_account_id, vehicle_detail_id, finance_id, added_at)` (or temporarily hold local/client-side cart items in Flutter + validate hosted status via `POST /v1/marketplace/vehicles/batch-check` until the migration is approved).
4. **Finance Offers:**
   - Display vehicle-level perks from `vehicle_assured` and promotional notifications from `notifications` (`type = 'promotion'`). For dedicated promotional banners/interest-rate offers, see *Section 11 Schema Gap #2* (`finance_offers` SCR).

---

### C. 4-Step Loan Application & Zero Re-Entry Desktop Sync

1. **Draft & 4-Step Guided Capture (`public.loan_applications`):**
   Create or resume a `draft` row with `application_source = 'mobile'`, `customer_account_id = current_account.id`, and populate step-by-step:
   - **Step 1 — Personal & Income Details:**
     - `loan_applications`: `cname`, `relation_type`, `relative_name`, `primary_mobile`, `alter_native_num`, `date_of_birth`, `gender`, `aadhar_id` *(optional per finance config)*, `other_govt_id_type`, `other_govt_id_number`, `occupation_type`, `occupation_name`, `occupation_other_type`, `monthly_income`, `work_office_phone`, `work_office_address`.
     - **Customer Photo:** Upload compressed image (`<= 150 KB` WebP/JPEG) to object storage and record in `public.kyc_documents` (`entity_type = 'new_customer'`, `entity_id = loan_application.id::text`, `document_type = 'customer_photo'`, `uploaded_by_type = 'customer'`).
   - **Step 2 — Address & Live GPS Location:**
     - **CRITICAL TRIGGER RULE:** Always insert a **fresh row** into `public.addresses` (`house_no`, `street`, `street_name`, `village`, `land_mark`, `address`, `city`, `district`, `state`, `pincode`, **`latitude`**, **`longitude`**) and link `loan_applications.customer_address_id = new_address.id`. **NEVER reuse an `addresses.id` already linked to another `finance_id`** — `trg_loan_applications_preloan_guard` will raise `SQLSTATE 23514`!
   - **Step 3 — Vehicle & Loan Request Details:**
     - Re-verify `vehicle_detail.status = 'hosted'` and `vehicle_detail.finance_id = loan_applications.finance_id`.
     - Store `vehicle_detail_id`, `finance_id`, `outstanding_amount` (requested loan amount), `down_payment`, `tenure_months` (`> 0`), and preferred `due_month` (`1..31`).
   - **Step 4 — Initial Payment, Terms & Conditions, Digital Signature & OTP Verification:**
     - **Initial / Pre-Booking Payment (if applicable):** Collect via `public.mobile_down_payment` (`loan_application_id = app.id`) routed to `finance_bank_accounts` (`is_primary = true`), store `pre_booking_amount` and `payment_id = mobile_down_payment.id`.
     - **Digital Signature:** Upload signature PNG/WebP (`<= 150 KB`) and record in `public.kyc_documents` (`entity_type = 'new_customer'`, `entity_id = app.id::text`, `document_type = 'signature'`, `uploaded_by_type = 'customer'`).
     - **OTP & T&C Acceptance:** Verify a fresh OTP challenge (`otp_verifications.purpose = 'loan_terms_acceptance'`), then insert `public.loan_terms_agreements` (`loan_application_id = app.id`, `terms_type = 'pre_booking'`, `terms_version`, `accepted = true`, `accepted_at = NOW()`, `ip_address`, `device_info`).
     - **Submit:** Update `loan_applications.status = 'submitted'` and `submitted_at = NOW()`. *(Note: `trg_loan_app_stage_log` automatically logs the `draft -> submitted` transition into `loan_application_stage_history`!)*
2. **Desktop Zero Re-Entry Queue & Strict Conversion Rule:**
   - Submitted applications appear directly in AutoFinex Desktop under **Loan Entry -> Requests** (`status IN ('submitted', 'under_review', 'documents_requested')`). Finance staff see every captured field, photo, signature, and GPS coordinate with **zero manual re-entry**.
   - **STRICT CONVERSION RULE:** A live loan (`customers` + `loans`) may be created **ONLY** when BOTH conditions are met:
     1. Finance Company explicitly reviews and transitions `loan_applications.status = 'approved'` (trigger `trg_loan_applications_preloan_guard` hard-blocks writing `assigned_hplno`, `converted_customer_id`, or `converted_loan_id` in any non-`'approved'` status!).
     2. Customer has completed final Loan Agreement **Terms & Conditions** (`loan_terms_agreements` with `terms_type = 'loan_agreement'`, `accepted = true`) + **OTP verification** (`otp_verifications`).
   - Conversion runs in **one atomic PostgreSQL transaction**:
     1. Allocate HPL number via `SELECT public.fn_allocate_next_hplno(:finance_id)`.
     2. Insert into `customers` (copying Step 1 personal details + Step 2 `latitude`/`longitude` into `home_latitude`/`home_longitude` + `hplno` + `vehicle_id`).
     3. Insert `contacts` (`phone_e164` auto-populated by trigger) and `address_history` (`entity_type = 'customer'`).
     4. Link `mob_customers` (`ON CONFLICT (customer_id) DO NOTHING`, ensuring the loan immediately shows in the Customer App).
     5. Insert into `loans` (`hp_amount`, `hp_date`, `due_date`, `due_month`, `interest_rate`, `due_amount`, `principle_part`, `interest_part`, `net_payable`, etc.).
     6. Update `loan_applications` (`assigned_hplno`, `converted_customer_id`, `converted_loan_id`) and `loan_terms_agreements.loan_id`.
     7. Seed the 5 `delivery_checklist` items (`documents_signed`, `vehicle_delivered`, `payment_received`, `rc_transfer`, `insurance_transfer`) and update `vehicle_detail.status = 'sold'`.
     8. Push a `notifications` alert (`type = 'loan'`) to `customer_account_id`.
3. **Post-Approval Application Process & Delivery Checklist:**
   - Render timeline from `loan_application_stage_history` (`ORDER BY transitioned_at ASC`).
   - Once converted, display `delivery_checklist` completion status (`is_completed`, `completed_at`, `notes`) and document custody status from `documents` (`rc_status`, `insurance_status`, `noc_status`, `key_status`).

---

### D. Payments, Dues & Banking (Core Pillar #1)

1. **Direct Settlement to Finance Company's Linked Bank Account:**
   - Look up the target finance company's settlement account from `public.finance_bank_accounts` (`WHERE finance_id = :fid AND is_primary = true AND is_active = true`). Trigger `trg_enforce_single_primary_bank` guarantees at most one primary account per finance company.
   - Create an idempotent payment intent row in `public.mobile_app_payment` (`status = 'initiated'`, `method` from `online_pay_method_enum`, `payment_for = 'due_payment'` / `'penalty'` / `'closure'`), routing gateway split/transfer settlement directly to the finance company's linked bank account (`ifsc_code`, `account_number`, `upi_id`).
   - **Never display raw full `account_number` to mobile clients** unless required by UPI/manual transfer UI; expose masked last-4 digits + `account_name` + `bank_name` + `upi_id`.
2. **Webhook Verification & Atomic Ledger Allocation:**
   - Verify payment gateway HMAC signature before any DB write; record `gateway_payment_id`, `gateway_signature`, `gateway_response`, `status = 'success'`, `paid_at = NOW()` on `mobile_app_payment` inside a DB transaction (guarded by `idempotency_keys` so webhook retries are 100% safe).
   - Inside the **same transaction**, invoke the PostgreSQL payment engine:
     ```sql
     SELECT public.fn_process_customer_payment(
         p_finance_id        => :finance_id,
         p_customer_id       => :customer_id,
         p_payment_date      => :ist_today,
         p_amount            => :emi_amount,
         p_penalty           => :penalty_amount,
         p_payment_mode      => 'mobile_app',
         p_collected_by      => 'Customer App',
         p_remarks           => :gateway_ref
     );
     ```
   - **CRITICAL LINK-BACK STEP (Required because `fn_process_customer_payment` does not accept `p_mobile_app_payment_id`):** Parse the returned JSONB (`payment_id`, `advance_ids`, `sub_due_ids`) and immediately execute inside the **same transaction**:
     ```sql
     UPDATE public.payments
        SET mobile_app_payment_id = :mobile_app_payment_id
      WHERE id = ANY(:all_created_payment_ids);

     UPDATE public.sub_due
        SET mobile_app_payment_id = :mobile_app_payment_id
      WHERE id = ANY(:created_sub_due_ids);
     ```
   - Generate a 1:1 digital receipt in `public.receipts` (`app_payment_id = :mobile_app_payment_id`, unique `receipt_number`), and notify the customer via `notifications` (`type = 'payment_success'`).
   - File 3 triggers (`trg_voice_reconcile_on_payment_ins` / `trg_voice_reconcile_on_sub_due_ins`) automatically verify any pending `promise_to_pay` and cancel scheduled AI Voice collection calls!
3. **Due & History Tracking (Single Source of Truth):**
   - **DO NOT re-implement EMI overdue / interest / penalty math in Python!** Call PostgreSQL's authoritative functions directly:
     - Per-loan detailed ledger (26 columns: `total_contractual_due`, `valid_emi_paid`, `total_penalty_paid`, `partial_shortfall_amount`, `pending_emi_count`, `current_overdue_emi_amount`, `remaining_scheduled_emi_amount`, `outstanding_principal`, `outstanding_interest`, `outstanding_penalty_amount`, `total_outstanding_loan_balance`, `next_emi_due_date`, `days_overdue`):
       `SELECT * FROM public.fn_calculate_loan_ledger_summary(:finance_id, :customer_id, :loan_id, NULL);`
     - Per-customer quick rollup (18 columns):
       `SELECT * FROM public.fn_calculate_customer_due_summary(:customer_id, NULL);`
   - Fetch payment history from `payments` + child `sub_due` + `receipts` + `loan_charge_invoices` (`WHERE status <> 'cancelled'`).
4. **Customer Bank / Payment Method Linking, Document Signing & Multi-Finance Portfolio:**
   - **Saved Payment Methods & AutoPay:** Store tokenized UPI IDs, cards, and bank mandates in `app_payment_methods` (never raw card PANs/CVVs; redact `gateway_token` from API responses) and recurring mandates in `auto_debit_mandates` + `auto_debit_execution_logs`. *(For storing raw customer bank IFSC/account numbers, see Section 11 Schema Gap #4.)*
   - **Digital Document Signing:** Store signed consent/agreement records in `loan_terms_agreements` and signature image artifacts in `kyc_documents` (`document_type = 'signature'`).
   - **Unified Cross-Finance Loans & Personal Vehicles:** Query `mob_customers` joined with `customers`, `loans`, `vehicle_detail`, and `finance_detail` to show **all active and closed loans** across every finance company on one dashboard. *(For customers adding their own non-financed personal vehicles, see Section 11 Schema Gap #3.)*

---

### E. Customer Location Tracking (Core Pillar #2)

Customer Location Tracking is a **first-class architectural pillar** powering fraud prevention, home-geofence monitoring, and recovery risk intelligence:

1. **Consent & Feature Gate Prerequisites:**
   - Check `customer_accounts.location_tracking_consent = true` (explicitly granted in-app with OS foreground/background permission disclosures).
   - Resolve all active linked finance companies for `customer_account_id` via `mob_customers mc JOIN customers c ON c.id = mc.customer_id JOIN finance_detail fd ON fd.id = mc.finance_id WHERE c.loan_status = 'active' AND fd.is_active = 1`.
   - Filter to finance companies where `public.has_feature(fd.owner_id, 'location_tracking') = true`.
2. **Ingestion via PostgreSQL Function:**
   - For each eligible linked `customer_id`, call:
     ```sql
     SELECT public.fn_record_customer_live_location(
         p_customer_id   => :customer_id,
         p_latitude      => :latitude,
         p_longitude     => :longitude,
         p_speed         => :speed,
         p_heading       => :heading,
         p_accuracy      => :accuracy,
         p_altitude      => :altitude,
         p_battery_level => :battery_level,
         p_device_id     => :device_id,
         p_device_model  => :device_model
     );
     ```
   - PostgreSQL automatically computes Haversine `distance_from_home` (`fn_calculate_distance_km` against `customers.home_latitude`/`home_longitude`), sets `is_home = (dist <= 0.20 km)`, classifies `risk_level` (`safe <= 10 km`, `warning > 10 km`, `high > 25 km`, `critical > 50 km`), calculates `risk_score` (`0..100` combining distance + overdue days + broken PTPs via `fn_get_customer_risk_score`), and upserts `customer_live_locations`.
   - Desktop's Customer Locator immediately reflects this via `public.vw_customer_live_tracking`.
3. **Adaptive Cost & Battery Throttling (Mandatory):**
   - **Never poll GPS every few seconds unconditionally!**
   - **Regular / On-Time Borrowers:** Send 1 location ping on app foreground open (throttled to max 1 ping per 15 minutes).
   - **Overdue Borrowers (`days_overdue > 0`):** Allow background significant-motion / periodic ping every 15–30 minutes (or `>= 500m` displacement) while respecting OS battery constraints and consent.
   - *(Historical GPS route trail requires `customer_location_history` — see Section 11 Schema Gap #7.)*

---

### F. Public Finance Company Reviews (Flipkart-Style)

- **Strict Write Eligibility:** Before inserting into `public.provider_reviews`, verify:
  1. The authenticated `customer_account_id` owns `loan_id` via `mob_customers` -> `customers` -> `loans` (`loans.finance_id = payload.finance_id`).
  2. Enforce `UNIQUE(customer_account_id, loan_id)` (1 review per loan; allow customer to update their own rating/review text via `PATCH`).
- **Public Read Visibility:** Expose `GET /v1/marketplace/finances/{finance_id}/reviews` to **all Customer App users** (including logged-in shoppers without any prior loan with that company), returning average rating, star distribution (1–5), total review count, pinned highlights (`is_pinned DESC, created_at DESC`), and anonymized reviewer display name (e.g., `"Ramesh K."` — never expose customer phone/Aadhaar/address!).

---

### G. Notifications & Customer AI Assistant

1. **Customer Notifications (`notifications`, `notification_settings`):**
   - Honor per-channel user toggles (`push_enabled`, `whatsapp_enabled`, `sms_enabled`, `email_enabled`) in `notification_settings` (note: critical transactional/legal alerts such as OTPs and payment receipts bypass marketing opt-outs).
   - Persist every in-app alert in `public.notifications` with `type` (`emi_reminder`, `payment_success`, `loan`, `document_ready`, `promotion`, `system`) and Flutter route `deep_link` (e.g., `/loans/{loan_id}/pay`).
   - *(FCM/APNs push token storage requires `customer_device_tokens` — see Section 11 Schema Gap #6.)*
2. **Customer AI Assistant (`ai_conversations`, `ai_messages`, `ai_customer_memory`):**
   - Persist chat sessions in `ai_conversations` (`channel = 'mobile_app'`, linked to the relevant `customer_id`/`finance_id` when in loan-context mode) and message turns in `ai_messages`.
   - **Two Strictly Isolated Tool Capabilities:**
     1. **Marketplace Discovery Tool (Cross-Tenant Public Read):** Queries ONLY `vehicle_detail` where `status = 'hosted'`, `finance_detail.is_active = 1`, and `has_feature(owner_id, 'customer_app') = true`, joining `vehicle_info`, finance company name, city/address, and pricing (`final_price`, `emi_from`, `minimum_down_payment`). Answers questions like *"Which Honda Activa scooters are available in Coimbatore under 60,000 and which finance company offers them?"*
     2. **Personal Loan & EMI Context Tool (Caller-Only Read):** Scoped strictly to `customer_id`s linked to the authenticated JWT's `customer_account_id` in `mob_customers`, calling `fn_get_voice_loan_financial_facts()` or `fn_calculate_loan_ledger_summary()`. **NEVER pass raw SQL generated by an LLM against `public` tables!** Use fixed parameterized Python tool functions only.
   - **Important Boundary:** Do **NOT** use the `ai_ro.*` schema views for cross-tenant Customer App marketplace search — `ai_ro.*` is explicitly designed for single-tenant Finance Staff AI queries locked to one `app.current_finance_id`.
   - **Quota & Wallet Metering:** Enforce plan-level AI text starter quotas and prepaid wallet checks (Section 3) and meter usage via `fn_record_ai_voice_usage()` when tied to an owner's AI budget.

---

## 3. Subscription Plans & Feature Gating Matrix (v3.1)

> **Confidentiality Policy:** Only plan tiers, feature codes, non-monetary capacity quotas, and wallet service codes are documented here. Commercial prices and tariff figures are strictly managed outside the Customer App codebase.

### 3.1 Canonical Core Plans (`A1` – `A4`, Master Specification v3.1)

| Feature / Non-Monetary Quota | `A1` — Offline Lifetime | `A2` — Cloud Solo | `A3` — Cloud Multi-5 | `A4` — Cloud Group-10 |
| :--- | :---: | :---: | :---: | :---: |
| **Operating Mode** | Single-PC Offline Only | Cloud + Local-First | Cloud + Local-First | Cloud + Local-First |
| **Trial Duration** | `0 days` | `14 days` | `14 days` | `14 days` |
| **Finance Companies per Owner** | `1` *(fixed)* | `1` *(+ add-on)* | Up to `5` *(+ add-on)* | Up to `10` *(+ add-on)* |
| **Hot Active Cloud Loans\*** | Local PC Only | `1,000` | `2,500` *(pooled)* | `10,000` *(pooled)* |
| **Staff Concurrent Fair-Use** | Local PC Only | `15` / finance | `15` / finance | `15` / finance |
| **Cloud Media Storage** | Local Disk Only | `2 GB` *(+ add-on)* | `5 GB` *(+ add-on)* | `15 GB` *(+ add-on)* |
| **Customer Mobile App & Hosted Marketplace** | **Blocked** | **Enabled** | **Enabled** | **Enabled** |
| **Online EMI / Down Payment / QR** | **Blocked** | **Enabled** | **Enabled** | **Enabled** |
| **Customer Location Tracking (Core Pillar #2)** | **Blocked** | **Enabled** | **Enabled** | **Enabled** |
| **AI Text Assistant Starter Quota** | **Blocked** | `100` queries / mo | `100` queries / mo | `200` queries / mo |
| **Pay-As-You-Go AI & Alerts Wallet** | **Blocked** | **Eligible** | **Eligible** | **Eligible** |

*\*Hot Active Cloud Loans = active loans + loans closed within the past 90 days. Older archived loans remain readable in Customer App history without counting toward active limits.*  
*Legacy plan code `A3P` (`Scale + Track`) exists in historical SQL seed rows for FK compatibility but is retired in v3.1 — **never branch logic on hardcoded plan codes**!*

### 3.2 Authoritative `system_features` Feature Codes (Database Seed)

Always gate endpoints via `SELECT public.has_feature(:owner_id, :feature_code)`:

| `feature_code` | Capability Checked | Required by Customer App Endpoint(s) |
| :--- | :--- | :--- |
| `online_mode` | Online Cloud Access | Baseline gate for any finance company to interact with cloud APIs |
| `customer_app` | Customer Mobile App & Hosted Marketplace | Marketplace listings, vehicle details, loan applications, customer portal visibility |
| `online_payments` | Customer Online EMI Payments | `mobile_app_payment`, `mobile_down_payment`, `qr_payment_requests`, `auto_debit_mandates` |
| `location_tracking` | Customer & Agent GPS Location Tracking | `POST /v1/location/ping` -> `fn_record_customer_live_location()` |
| `ai_chatbot` | AI Assistant Chatbot | Customer AI Assistant text chat (after starter quota, checks prepaid wallet) |
| `whatsapp_alerts` | WhatsApp Business Alerts | Tenant-triggered WhatsApp EMI reminders / loan status alerts (or `whatsapp_byo_waba`) |
| `sms_alerts` | SMS Business Alerts | Tenant-triggered SMS reminders / fallback notifications |
| `ai_voice_agent` | AI Telecalling Voice Agent | Backend Voice AI telecalling queue (`fn_claim_due_voice_leads`) |
| `collection_app` | Collection Agent App | Agent mobile app (non-Customer App) |
| `multi_agent` | Multiple Online Agents | Desktop/Agent ERP |
| `voice_recording` | Call & Visit Voice Recording | Optional add-on (`A2+`) |
| `advanced_reports` | Advanced Business Reports | Desktop ERP |
| `offline_mode` | Offline Local-First Mode | Desktop ERP (`A1`–`A4`) |
| `extra_finance_slot` | Extra Finance Branch Slot | Optional add-on (`A2+`) |
| `extra_user_seat` / `extra_customers_500` | Legacy Capacity Add-Ons | Superseded in v3.1 by `extra_active_customers_1k` & `extra_storage_10gb` |

### 3.3 Prepaid AI & Alerts Wallet Service Codes & v3.1 Add-On Codes

- **Wallet Service Codes (`A2+` Pay-As-You-Go, auto-stop at zero balance):** `ai_chatbot_text`, `ai_chatbot_voice`, `ai_ocr_scan`, `ai_voice_call`, `whatsapp_alert`, `sms_alert`.
- **v3.1 Optional Add-On Codes (`A2+`):** `extra_finance_slot`, `extra_active_customers_1k`, `extra_storage_10gb`, `whatsapp_byo_waba`, `voice_recording`.

### 3.4 Day-1 FastAPI Feature-Gating Dependency Pattern

```python
from uuid import UUID
from fastapi import Depends, HTTPException, status
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession


async def require_finance_feature(
    finance_id: UUID,
    feature_code: str,
    db: AsyncSession,
) -> UUID:
    """Resolve owner_id for finance_id and enforce authoritative DB feature gate."""
    row = (
        await db.execute(
            text(
                """
                SELECT fd.owner_id,
                       fd.is_active,
                       public.has_feature(fd.owner_id, 'online_mode') AS is_online,
                       public.has_feature(fd.owner_id, :feature_code) AS allowed
                  FROM public.finance_detail fd
                 WHERE fd.id = :finance_id
                """
            ),
            {"finance_id": finance_id, "feature_code": feature_code},
        )
    ).mappings().first()

    if not row or row["is_active"] != 1 or not row["is_online"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Finance company is currently unavailable on online channels.",
        )
    if not row["allowed"]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail=f"Feature '{feature_code}' is not enabled on this finance company's active plan.",
        )
    return row["owner_id"]
```

> **Migration Sync Note:** Because current SQL seed rows still map some features to legacy plans (`A3P` / `A3+`) while v3.1 moves `location_tracking` and starter AI queries to `A2+`, strictly delegating to `public.has_feature(owner_id, feature_code)` guarantees your code works seamlessly both today and automatically the moment the DB owner deploys the v3.1 seed migration!

---

## 4. Technology Stack & Environment Setup

### 4.1 Mandatory Customer App Stack

| Layer | Technology & Minimum Version | Notes |
| :--- | :--- | :--- |
| **Runtime** | Python `3.12+` | Required for modern typing & `asyncpg` performance |
| **API Framework** | FastAPI `0.115+` + Uvicorn / Gunicorn | Async request handlers + OpenAPI 3.1 contract for Flutter |
| **ORM & Driver** | SQLAlchemy `2.0+` (Async) + `asyncpg` | Native PostgreSQL binary protocol; `expire_on_commit=False` |
| **Validation** | Pydantic `2.9+` (`pydantic-settings`) | Strict `Decimal` / `UUID` / `Enum` validation |
| **Database** | PostgreSQL `18.0+` (via PgBouncer) | Native `uuidv7()`, `pg_trgm`, IST business dates (`Asia/Kolkata`) |
| **Cache / Rate Limit** | Redis `7+` | OTP rate limiting, location ping throttling, short-lived feature-gate cache (TTL `<= 60s`) |
| **Object Storage** | S3-compatible / Cloudflare R2 | KYC photos, digital signatures, vehicle media, PDF receipts (presigned URLs) |
| **Mobile Frontend** | Flutter `3.24+` (Dart 3.x, Android & iOS) | Dio, Riverpod/BLoC, MapLibre GL + OSM tiles, `local_auth`, `flutter_secure_storage` |

### 4.2 Async SQLAlchemy Engine & PgBouncer Transaction Pooling

When connecting through **PgBouncer in `transaction` pooling mode**, disable `asyncpg` prepared statement caching and enforce TLS:

```python
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

engine = create_async_engine(
    settings.DATABASE_URL,  # postgresql+asyncpg://user:pass@host:6432/autofinex
    pool_size=20,
    max_overflow=10,
    pool_pre_ping=True,
    pool_recycle=1800,
    connect_args={
        "statement_cache_size": 0,  # Mandatory for PgBouncer transaction pooling
        "server_settings": {"timezone": "Asia/Kolkata"},
    },
)

AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)
```

### 4.3 Placeholder Environment Template (`.env.example`)

*(Use environment-specific secrets manager in production — never commit real credentials!)*

```env
APP_ENV=development
DATABASE_URL=postgresql+asyncpg://<db_user>:<db_password>@<db_host>:5432/<db_name>?ssl=verify-full
REDIS_URL=redis://<redis_host>:6379/0

JWT_SECRET_KEY=<replace-with-256-bit-random-secret>
JWT_ACCESS_TTL_MINUTES=30
JWT_REFRESH_TTL_DAYS=90
OTP_PEPPER=<replace-with-256-bit-random-pepper>

WHATSAPP_PROVIDER_URL=https://<whatsapp-gateway-endpoint>
WHATSAPP_API_KEY=<replace-with-whatsapp-token>
SMS_DLT_PROVIDER_URL=https://<sms-dlt-endpoint>
SMS_DLT_API_KEY=<replace-with-sms-token>
SMS_DLT_ENTITY_ID=<replace-with-dlt-entity-id>

PAYMENT_GATEWAY_KEY_ID=<replace-with-gateway-key>
PAYMENT_GATEWAY_KEY_SECRET=<replace-with-gateway-secret>
PAYMENT_GATEWAY_WEBHOOK_SECRET=<replace-with-webhook-hmac-secret>

OBJECT_STORAGE_BUCKET=<replace-with-bucket-name>
OBJECT_STORAGE_ENDPOINT=https://<replace-with-s3-or-r2-endpoint>
OBJECT_STORAGE_ACCESS_KEY=<replace-with-access-key>
OBJECT_STORAGE_SECRET_KEY=<replace-with-secret-key>

AI_LLM_API_KEY=<replace-with-llm-api-key>
```

---

## 5. Python Model Usage & Unassigned Tables Catalog

### 5.1 Using `03_PYTHON_MODELS/` in Your FastAPI Project

The handover folder `03_PYTHON_MODELS/` provides **4 production-ready modules** covering all **99 PostgreSQL ENUMs** and **48 Customer App–relevant ORM tables** (741 mapped columns verified 1:1 against PostgreSQL + 209 Pydantic v2 schemas + Customer App workflow DTOs):

| File | Scope | Contents |
| :--- | :--- | :--- |
| `03_PYTHON_MODELS/enums.py` | All 3 SQL files | All **99** `str, Enum` classes + `PG_ENUM_TYPE_NAMES` lookup dictionary |
| `03_PYTHON_MODELS/customer.py` | Customer identity, KYC, GPS, reviews, notifications | Shared `Base(AsyncAttrs, DeclarativeBase)` + **20** ORM models + 80 CRUD schemas + 6 workflow DTOs |
| `03_PYTHON_MODELS/loan.py` | Hosted marketplace, 4-step applications, loans, PTPs | **15** ORM models + 60 CRUD schemas + 7 workflow DTOs |
| `03_PYTHON_MODELS/payment.py` | Direct settlement bank, mobile payments, EMI ledger, receipts, GST invoices | **13** ORM models + 52 CRUD schemas + 4 workflow DTOs |

**Setup Step in Your FastAPI Repo:**
1. Copy the 4 files into `app/models/` and add an `app/models/__init__.py` re-exporting `Base` and models.
2. **Important ForeignKey Stub Registration:** Several of the 48 modeled tables hold explicit PostgreSQL foreign keys pointing to unassigned parent ERP/Accounting/Voice tables (`finance_detail`, `users`, `acc_vouchers`, `acc_ledgers`, `bank_accounts`, `ai_telecalling_call_logs`, `seizing_vehicle`, `godowns`). Before calling SQLAlchemy mapper/metadata utilities that resolve all `ForeignKey` targets, register lightweight read-only SQLAlchemy `Table(...)` stubs (or full models if your service queries `finance_detail`) on `Base.metadata`:
   ```python
   from sqlalchemy import Column, Table
   from sqlalchemy.dialects.postgresql import UUID as PG_UUID
   from app.models.customer import Base

   for parent_table in (
       "finance_detail", "users", "acc_vouchers", "acc_ledgers",
       "bank_accounts", "ai_telecalling_call_logs", "seizing_vehicle", "godowns",
   ):
       if f"public.{parent_table}" not in Base.metadata.tables:
           Table(parent_table, Base.metadata, Column("id", PG_UUID(as_uuid=True), primary_key=True), schema="public")
   ```

### 5.2 Complete Unassigned Python Models Catalog (96 Logical Tables + 2 Default Partitions)

The remaining **96 logical tables (+ 2 explicit default partitions)** out of 144 total tables belong to Desktop Finance ERP administration, Subscriptions/RBAC, Staff/Field Collection Payroll, Non-EMI Deposits/Hand Loans, Double-Entry Accounting, and AI Voice Telecalling. They were intentionally NOT forced into `customer.py`, `loan.py`, or `payment.py`. Full column specifications for every one of these tables exist in [`02_DATABASE_DOCUMENTATION/tables_documentation.md`](./02_DATABASE_DOCUMENTATION/tables_documentation.md).

| Domain Module | Count | Exact Unassigned Tables (Add Dedicated Modules Only If Needed) | Why Unassigned |
| :--- | :---: | :--- | :--- |
| **Tenant, Plans, RBAC & Platform Admin** | **24** | `owner`, `finance_detail`, `finance_settings`, `finance_branding_assets`, `owner_whatsapp_settings`, `subscription_plans`, `owner_subscriptions`, `system_features`, `plan_features`, `owner_features`, `owner_addons`, `referral_campaigns`, `owner_referrals`, `owner_rewards_ledger`, `permissions`, `roles`, `role_permissions`, `tenant_document_counters`, `idempotency_keys`, `recent_activity`, `app_release_policy`, `platform_settings`, `admin_activity_logs`, `qr_login_sessions` | Platform/tenant configuration & desktop RBAC. Customer App only needs read queries on `finance_detail`, `finance_branding_assets`, `app_release_policy`, `idempotency_keys`, and `has_feature()`. |
| **Staff, Field Agents & Payroll** | **15** | `users`, `users_details`, `user_allowed_companies`, `agent_invitations`, `agent_invitation_redemptions`, `agent_locations`, `agent_login_sessions`, `agent_area_allocations`, `customer_agent_assignments`, `assignment_history`, `staff_customer_visits`, `staff_salary_structures`, `staff_payroll_records`, `staff_salary_advances`, `cash_variance_records` | Internal finance company staff, HR payroll, and Collection Agent App — strictly inaccessible to Customer App users. |
| **Non-EMI Lending, Deposits, Field Postings, Recovery & OCR** | **15** | `bank_accounts`, `rsp_bank_master`, `deposit_ledgers`, `deposit_receipts`, `field_posting_batches`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `office_expenses`, `ocr_batches`, `ocr_jobs`, `godowns`, `seizing_vehicle`, `vehicle_custody_records`, `vehicle_expenses` | Internal ERP back-office treasury, investor deposits, hand-loan field postings, vehicle seizure/godown custody, and OCR ingestion. |
| **Double-Entry Accounting & GST Counters (`Autofinex_account_schema.sql`)** | **25** | `acc_audit_log`, `acc_bill_references`, `acc_cost_centres`, `acc_financial_years`, `acc_group_master`, `acc_ledger_balances`, `acc_ledger_bank_config`, `acc_ledger_banking`, `acc_ledger_banking_txn_types`, `acc_ledger_billwise`, `acc_ledger_cheque_books`, `acc_ledger_groups`, `acc_ledger_loan_config`, `acc_ledger_mailing`, `acc_ledger_statutory`, `acc_ledger_tax`, `acc_ledger_tax_config`, `acc_ledger_txn_type_config`, `acc_ledgers`, `acc_voucher_entries`, `acc_voucher_groups`, `acc_voucher_type_fy_counters`, `acc_voucher_types`, `acc_vouchers`, `gst_document_counters` | TallyPrime-style internal double-entry general ledger managed exclusively by AutoFinex Desktop/ERP accounting workflows. |
| **AI Assistant & Voice Telecalling (`AutoFinex_ai_voice_schema.sql`)** | **17** *(+2 default partitions)* | `ai_conversations`, `ai_messages`, `ai_customer_memory`, `ai_settings`, `ai_telecalling_leads`, `ai_telecalling_call_logs`, `ai_call_queue_batches`, `ai_call_queue_items`, `voice_call_summaries` *(+ `voice_call_summaries_default`)*, `voice_callbacks`, `voice_contact_suppressions`, `voice_customer_memory`, `voice_outbox_events`, `voice_speaker_profiles`, `voice_call_biometrics` *(+ `voice_call_biometrics_default`)*, `ai_voice_pricing_rates`, `ai_voice_usage_monthly` | Voice AI dialer engine & AI chat store. Create a small `app/models/ai_assistant.py` mapping `ai_conversations`, `ai_messages`, and `ai_customer_memory` when implementing the Customer AI Assistant feature. |

*(Audit check: `48` assigned + `24 + 15 + 15 + 25 + 17 = 96` unassigned = **`144` exact logical tables** + `2` explicit default partitions.)*

---

## 6. SQLAlchemy 2.x, Pydantic v2 & PostgreSQL ENUM Handling

1. **PostgreSQL ENUM Binding (`values_callable` + `create_type=False`):**
   SQLAlchemy defaults to sending Python ENUM **member names** (`HOSTED`) instead of **values** (`'hosted'`), which breaks PostgreSQL inserts! Every column in `03_PYTHON_MODELS/` avoids this using:
   ```python
   SAEnum(
       VehicleStatusEnum,
       name="vehicle_status_enum",
       values_callable=lambda obj: [e.value for e in obj],
       create_type=False,
   )
   ```
   Preserve exact PostgreSQL casing — including mixed-case ENUM values like `RcHolderEnum.COMPANY = 'Company'`, `RelationTypeEnum.S_O = 'S/O'`, and `AccVoucherStatusEnum.POSTED = 'Posted'`.
2. **Exact Monetary Precision (`Decimal` Only):**
   Never convert `Numeric(15, 2)` or `Numeric(12, 2)` to Python `float`! Keep `Decimal` end-to-end and serialize amounts as strings or exact decimal JSON values in FastAPI responses to prevent IEEE-754 paise drift.
3. **Async Relationship Loading (Prevent `MissingGreenlet`):**
   SQLAlchemy async sessions do **NOT** allow implicit lazy-loading on attribute access. Always load relationships explicitly via `selectinload(...)` or `joinedload(...)` in your queries, or use `await obj.awaitable_attrs.<rel>` (`AsyncAttrs` is already mixed into `Base`).
4. **Timezone-Aware vs Naive Timestamps:**
   PostgreSQL mixes `timestamp without time zone` (core tables such as `customers`, `payments`, `loan_applications.submitted_at`) and `timestamp with time zone` (`loan_applications.approved_at`, `voice_*`, RBAC tables). `asyncpg` strictly rejects passing a timezone-aware `datetime` into a `TIMESTAMP WITHOUT TIME ZONE` column! Helper rule:
   - For `DateTime(timezone=False)` columns -> pass IST naive datetime `datetime.now(ZoneInfo("Asia/Kolkata")).replace(tzinfo=None)` or rely on PostgreSQL `server_default=text("CURRENT_TIMESTAMP")`.
   - For `DateTime(timezone=True)` columns -> pass UTC-aware `datetime.now(timezone.utc)`.
5. **Pydantic v2 Conversion & Secret Redaction:**
   All `*Response` classes set `model_config = ConfigDict(from_attributes=True)` so `ModelResponse.model_validate(orm_obj)` works directly while automatically excluding redacted secrets (`otp_hash`, `token_hash`, `gateway_token`, `gateway_signature`, `gateway_response`).

---

## 7. Database Functions & Triggers Warning (PostgreSQL-Owned Logic)

**CRITICAL:** AutoFinex enforces financial, security, and cross-system invariants directly inside PostgreSQL via **82 functions and 72 triggers**. Refer to [`02_DATABASE_DOCUMENTATION/functions_triggers.md`](./02_DATABASE_DOCUMENTATION/functions_triggers.md) for line-by-line behavior. **NEVER duplicate, fight, or bypass these database-owned behaviors:**

| Database Routine | Owned Behavior | Mandatory Developer Rule |
| :--- | :--- | :--- |
| `fn_process_customer_payment()` | Atomic FIFO settlement across open `sub_due`, current due, and multi-month advance dues with interest-first P&I split and `recent_activity` logging | **ALWAYS CALL** this function for Customer App EMI payments; do NOT write custom FIFO allocation loops in Python. Stamp `mobile_app_payment_id` on returned IDs in the same transaction. |
| `trg_payments_pi_sync` & `trg_sub_due_pi_sync` | Enforces `principal_amount >= 0`, `interest_amount >= 0`, and `principal_amount + interest_amount == amount` (`SQLSTATE 23514`) | Do NOT submit inconsistent P&I splits. Omit both to let DB auto-compute interest-first split, or supply exact sums. |
| `trg_sub_due_parent_status_sync` | Automatically recomputes parent `payments.status` (`paid` / `partial` / `pending`) whenever `sub_due` changes | Do NOT manually overwrite parent `payments.status` after inserting/cancelling `sub_due`. |
| `trg_loan_applications_preloan_guard` | Blocks setting `assigned_hplno`, `converted_customer_id`, or `converted_loan_id` unless `status = 'approved'`; blocks transitions out of terminal states (`approved`, `rejected`, `cancelled`); blocks cross-tenant `addresses.id` reuse (`SQLSTATE 23514`) | Always create a **new** `addresses` row per application. Never write conversion links before approval. |
| `trg_loan_app_stage_log` | Auto-inserts a row into `loan_application_stage_history` on every `UPDATE OF status` on `loan_applications` | Do NOT insert duplicate stage-history rows on status updates. |
| `trg_customers_auto_link` | Auto-inserts into `mob_customers` when a new `customers` row matches an existing mobile user's `aadhar_id` | Always use `ON CONFLICT (customer_id) DO NOTHING` when inserting `mob_customers` explicitly. |
| `trg_enforce_single_primary_bank` | Clears `is_primary = false` on sibling rows whenever a `finance_bank_accounts` row becomes `is_primary = true` | Query `is_primary = true AND is_active = true` with confidence that at most one row exists per `finance_id`. |
| `fn_record_customer_live_location()` | Computes Haversine distance from `customers.home_latitude/longitude`, geofence `is_home` (`<= 0.20 km`), `risk_level`, `risk_score`, and upserts `customer_live_locations` | Always ingest GPS pings through this function rather than raw ORM upserts. |
| `fn_calculate_loan_ledger_summary()` & `fn_calculate_customer_due_summary()` | Authoritative IST overdue, paid, remaining, principal/interest, and penalty ledger math | Always use these functions for Customer App Due & Passbook screens; never duplicate amortization math in Python or Flutter. |
| **16 File 3 Voice AI Triggers** (`contacts`, `customers`, `loans`, `payments`, `sub_due`, `promise_to_pay`, `qr_payment_requests`) | Auto-normalizes `contacts.phone_e164` and reconciles `promise_to_pay`, `voice_callbacks`, `ai_telecalling_leads`, and `voice_outbox_events` in the same transaction | Be aware that writing to `payments`/`sub_due`/`loans`/`contacts` triggers lightweight Voice AI reconciliation automatically; keep payment transactions focused and avoid bulk-updating thousands of rows in a single customer request. |
| `trg_update_ledger_balance_after_insert` & `trg_voucher_entry_balance_check` | Maintains `acc_ledger_balances` on `INSERT` and enforces `SUM(Dr) == SUM(Cr)` on `'Posted'` vouchers | Customer App should NOT write directly to `acc_vouchers` / `acc_voucher_entries`; accounting voucher posting belongs to the Finance ERP layer. |

---

## 8. Flutter Integration Guidelines

1. **API Contract & Codegen:**
   - Generate Dart models/clients directly from FastAPI's `/openapi.json` (using `openapi-generator` or `freezed` + `json_serializable`) so all 99 ENUM strings and `Decimal` strings stay strictly typed.
   - Treat all monetary fields as formatted strings or `Decimal` (Dart `decimal` package) — never `double` for EMI calculations.
2. **90-Day Session & Biometric Security:**
   - Store `access_token` and `refresh_token` exclusively in `flutter_secure_storage` (Keychain on iOS, EncryptedSharedPreferences/Keystore on Android).
   - Intercept `401 Unauthorized` in a single-flight Dio queued interceptor to call `POST /v1/auth/refresh` once and retry queued requests seamlessly.
   - When `customer_accounts.biometric_lock_enabled == true`, gate app resume via `local_auth` (FaceID / Fingerprint / Device PIN).
3. **Media & Digital Signature Compression (Cloud Storage Cost Guardrail):**
   - Compress all uploaded KYC documents, customer selfies, and Step-4 digital signatures client-side in Flutter to **WebP or JPEG (`<= 150 KB`, max `1280px` longest edge)** before requesting a short-lived presigned upload URL (`PUT` directly to S3/R2; never proxy raw multi-MB binaries through FastAPI!).
4. **Core Pillar #2 — Adaptive GPS & Free Map Rendering:**
   - Use **MapLibre GL** + OpenStreetMap / Protomaps vector tiles for marketplace finance-branch maps and Step-2 pin-drop address selection (avoids paid Google Maps tile billing).
   - Respect Android/iOS background location permission policies: clearly explain loan-servicing & safety tracking consent before toggling `location_tracking_consent = true`, and implement adaptive ping intervals (foreground open for on-time users; `>= 500m` / 15–30 min background cadence for overdue loans).
5. **Deep Links & Push Navigation:**
   - Map `notifications.deep_link` consistently (`/marketplace/vehicles/{id}`, `/applications/{id}/track`, `/loans/{id}/pay`, `/loans/{id}/delivery-checklist`, `/reviews/{finance_id}`).

---

## 9. API Development Standards

| Standard | Requirement |
| :--- | :--- |
| **Authentication & Ownership Isolation** | Every protected route extracts `customer_account_id` from the signed JWT. Before accessing any `customer_id`, `loan_id`, `payment_id`, `loan_application_id`, or `kyc_document`, verify explicit ownership via `mob_customers` or `loan_applications.customer_account_id == current_account.id`. Never trust client-supplied `customer_id` or `finance_id` without an ownership JOIN! |
| **Strict Tenant & Plan Isolation** | Resolve `finance_detail.owner_id` and call `has_feature()` on every tenant-scoped flow. Never return `vehicle_detail` rows where `status <> 'hosted'` on marketplace endpoints. |
| **Error Handling & SQLSTATE Mapping** | Return RFC-7807 JSON (`type`, `title`, `status`, `detail`, `code`, `request_id`). Map PostgreSQL errors cleanly: `23505` -> `409 Conflict`, `23514` -> `422 Unprocessable Entity`, `P0002` -> `404 Not Found`, `42501` -> `403 Forbidden`. Never leak raw SQL queries, stack traces, or constraint internals to Flutter clients. |
| **Pagination** | Use keyset/cursor pagination leveraging native **UUIDv7** time-ordering (`WHERE id < :cursor ORDER BY id DESC LIMIT :limit`) instead of slow `OFFSET` queries on large lists (`notifications`, `payments`, marketplace feeds). |
| **Idempotency** | Require an `Idempotency-Key` header on `POST` endpoints that mutate money or submit loans (`loan_applications` submit, `mobile_app_payment` initiate, `mobile_down_payment` initiate, payment webhooks), persisted in `public.idempotency_keys` (`UNIQUE(finance_id, scope, idempotency_key)`). |
| **Rate Limiting** | Enforce Redis sliding-window limits: OTP send (`<= 3 / 10 min / mobile`, `<= 10 / hour / IP`), OTP verify (`<= 5 attempts / challenge`), Location pings (`<= 1 / 60s / customer_account`), AI Assistant (`<= 20 msgs / min / user` + monthly/wallet quota). |
| **Structured Logging & PII Redaction** | Emit JSON logs with `request_id`, `customer_account_id`, `finance_id`, latency, and status code. **Strictly redact** `otp_code`, `otp_hash`, `aadhar_id` (mask last 4), `token_hash`, `gateway_token`, `gateway_signature`, and full `account_number`. |

---

## 10. Step-by-Step Implementation Checklist

### Phase 0 — Foundation & Connectivity
- [ ] Bootstrap FastAPI project (`Python 3.12+`, `asyncpg`, `SQLAlchemy 2.x`, `Pydantic v2`, `Redis`).
- [ ] Import `03_PYTHON_MODELS/{enums.py, customer.py, loan.py, payment.py}` into `app/models/` and register parent stub tables on `Base.metadata`.
- [ ] Verify DB connectivity, PgBouncer `statement_cache_size=0`, IST timezone, and `SELECT public.has_feature(...)`.
- [ ] Implement shared `require_finance_feature()`, JWT auth middleware, RFC-7807 error handler, and Redis rate limiter.

### Phase 1 — OTP-First Auth & Cross-Finance Profile
- [ ] Implement `POST /v1/auth/otp/send` (WhatsApp primary -> SMS fallback) and `POST /v1/auth/otp/verify` (`otp_verifications`, `customer_accounts`, 90-day `refresh_tokens`).
- [ ] Implement `POST /v1/auth/refresh`, `POST /v1/auth/logout`, and initial phone-to-`mob_customers` auto-discovery.
- [ ] Build Customer Profile (`GET/PATCH /v1/profile`), biometric/consent toggles, and unified Cross-Finance Loans list (`GET /v1/loans`).
- [ ] Build Flutter OTP Login (with WhatsApp/SMS switch), secure token storage, biometric lock, and bottom-nav shell.

### Phase 2 — Hosted-Only Second-Hand Vehicle Marketplace & Public Reviews
- [ ] Implement `GET /v1/marketplace/vehicles` & `GET /v1/marketplace/vehicles/{id}` strictly filtered by `status = 'hosted'` + active online `customer_app` finance.
- [ ] Implement category browsing (`body_type`, `fuel_type`, `transmission`, `deal_type`), search (`pg_trgm`), `wishlist` toggle/list, and `GET/POST/PATCH /v1/marketplace/finances/{finance_id}/reviews` (loan-gated writes, public reads).
- [ ] Submit DB Schema Change Requests (Section 11) for `customer_cart_items` and `finance_offers` if launching Cart & Promotional Offers in v1.
- [ ] Build Flutter Flipkart/Amazon-style Marketplace Home, Category Chips, Vehicle Detail Gallery, Wishlist, and Finance Reviews UI.

### Phase 3 — 4-Step Loan Application, Conversion & Delivery Checklist
- [ ] Implement presigned media upload endpoint + `kyc_documents` persistence (`customer_photo`, `signature`, Aadhaar/ID docs).
- [ ] Implement Step 1–4 `loan_applications` endpoints (fresh per-tenant `addresses` row with GPS lat/lng, `mobile_down_payment`, `loan_terms_agreements`, OTP verification, submit to `submitted`).
- [ ] Coordinate with AutoFinex Desktop team on approval conversion flow (verifying Finance Company approval + customer T&C/OTP before `fn_allocate_next_hplno()`).
- [ ] Implement Application Process tracker (`loan_application_stage_history`), `delivery_checklist`, and `documents` download endpoints.
- [ ] Build Flutter 4-Step Wizard (with MapLibre GPS pin-drop + signature pad + OTP confirmation) and Application Tracker UI.

### Phase 4 — Core Pillar #1: Direct EMI Payments, Dues & Banking
- [ ] Implement Due & Schedule screen backed strictly by `fn_calculate_loan_ledger_summary()` and `fn_calculate_customer_due_summary()`.
- [ ] Implement Direct EMI Payment initiation (`mobile_app_payment` routed to primary `finance_bank_accounts`), gateway webhook verification, `fn_process_customer_payment()`, same-tx `mobile_app_payment_id` link-back, and `receipts` PDF generation.
- [ ] Implement saved payment methods (`app_payment_methods`), dynamic UPI QR (`qr_payment_requests`), and eNACH/AutoPay (`auto_debit_mandates`).
- [ ] Build Flutter Passbook, EMI Payment Checkout, Payment History, Receipts, and Payment Method screens.

### Phase 5 — Core Pillar #2: Customer Location Tracking, Notifications & AI Assistant
- [ ] Implement `POST /v1/location/ping` gated by consent + `location_tracking` feature, fanning out `fn_record_customer_live_location()` across linked active `customer_id`s.
- [ ] Implement `notifications` inbox, read receipts, and `notification_settings` preferences.
- [ ] Implement Customer AI Assistant (`ai_conversations` `channel='mobile_app'`, `ai_messages`, `ai_customer_memory`) with fixed parameterized tools for Hosted Marketplace Search and Personal EMI Facts + plan/wallet quota gating.
- [ ] Build Flutter Adaptive Location Service, Notifications Inbox, and Customer AI Assistant chat UI.

### Phase 6 — Pre-Launch Hardening
- [ ] Run end-to-end tests proving: (a) non-hosted vehicles NEVER appear, (b) unapproved loan applications CANNOT set `assigned_hplno`/`converted_loan_id`, (c) mobile EMI payment auto-updates Desktop passbook and cancels pending AI Voice calls, (d) cross-tenant IDOR attempts return `403`/`404`.

---

## 11. Known Limitations, Cross-File Conflicts & Customer App Schema Gaps

### 11.1 Verified Cross-File SQL Anomalies & Codebase Drift

| # | Area | Exact Finding | Impact & Recommended Handling |
| :-: | :--- | :--- | :--- |
| 1 | **`refresh_tokens` Constraint Contradiction** | `customer_account_id` is declared `NOT NULL` while `CHECK chk_refresh_token_owner` permits `(customer_account_id IS NULL AND user_id IS NOT NULL)`. | **Customer App Safe:** Customer sessions always set `customer_account_id = <uuid>` and `user_id = NULL`, satisfying both constraints. Staff tokens cannot be stored here until DB owner drops `NOT NULL`. |
| 2 | **12 Missing DB-Level FKs (`[Inferred]`)** | `payments.customer_id`, `payments.finance_id`, `payments.voucher_id`, `sub_due.payment_id`, `loans.disbursement_voucher_id`, `loan_applications.payment_id`, `owner.active_subscription_id`, `owner_subscriptions.referral_id`, `staff_payroll_records.voucher_id`, `staff_salary_advances.voucher_id`, `ai_call_queue_batches.created_by_user_id`, `ai_telecalling_call_logs.callback_id` have no DB `FOREIGN KEY` constraint. | Validate parent row existence inside FastAPI transactions (especially `loan_applications.payment_id` -> `mobile_down_payment.id`, `payments.customer_id`, `sub_due.payment_id`). |
| 3 | **`rewards_ledger.reference_id` Type Mismatch** | Declared as `INTEGER` even though all platform primary keys are `UUID`. | Do not attempt to write a UUID into `rewards_ledger.reference_id`; request a DB migration to `UUID` (or `VARCHAR(64)`) if linking to loan/referral UUIDs. |
| 4 | **Unused ENUM** | `public.office_pay_mode_enum` is defined in File 1 but referenced by zero table columns. | Documented in `enums.py` for 100% parity; do not use on Customer App payments (use `online_pay_method_enum` / `pay_mode_enum`). |
| 5 | **`fn_process_customer_payment` Missing `mobile_app_payment_id` Parameter** | Function inserts into `payments` and `sub_due` without populating `mobile_app_payment_id`. | Immediately run `UPDATE payments` and `UPDATE sub_due` with returned IDs inside the **same DB transaction** (Section 2D). |
| 6 | **SQL Seed vs Master Plans v3.1 Drift** | Current SQL seed rows still contain retired plan `A3P` and assign `location_tracking` to `A3P`/`A4` and `ai_chatbot`/`whatsapp_alerts`/`sms_alerts` to `A3+`, whereas Master Plan v3.1 moves `location_tracking` and starter AI text queries to `A2+` and adds Pay-As-You-Go wallets. | Always gate via `public.has_feature(owner_id, feature_code)` — zero code change needed when DB owner deploys v3.1 seed migration. |
| 7 | **Legacy Desktop/Backend Code Drift** | Existing desktop UI (`LoanRequests.tsx`, `LoanApplications.tsx`, `HostVehiclePage.tsx`) contains prototype routes/fields (`hosting_info`, `POST /vehicles/host-records`) not present in the canonical SQL schema. | Treat this documentation (`02_DATABASE_DOCUMENTATION/`) as the **single source of truth**, not legacy prototype endpoints. |
| 8 | **SQL File Header Comment Drift** | File header comments list outdated object counts (File 1: 94 vs actual 100 tables; File 2: 26 vs 27; File 3: 15 vs 17+2). | Always rely on the verified counts in `02_DATABASE_DOCUMENTATION/README.md`. |

### 11.2 Customer App Schema Gaps (Submit Schema Change Requests to DB Owner)

The following 10 Customer App features are specified in product requirements but do **not** yet have dedicated tables/columns in the current 3 SQL files. Coordinate additive migrations with the DB owner before coding against them:

| # | Product Requirement | Current SQL State | Recommended Additive SCR to Request from DB Owner |
| :-: | :--- | :--- | :--- |
| 1 | **Marketplace Cart (`Add to Cart`)** | Only `public.wishlist` exists. | Add `public.customer_cart_items (id, customer_account_id, vehicle_detail_id, finance_id, added_at, UNIQUE(customer_account_id, vehicle_detail_id))`. |
| 2 | **Promotional Finance Offers** | Only `vehicle_assured` badges & `notifications` (`type = 'promotion'`) exist. | Add `public.finance_offers (id, finance_id, vehicle_detail_id NULL, title, description, offer_type, valid_from, valid_until, is_active)`. |
| 3 | **Customer Own Personal Vehicles** | `vehicle_detail` is finance-company inventory only. | Add `public.customer_personal_vehicles (id, customer_account_id, vehicle_info_id, registration_number, make_year, insurance_expiry_date, fc_expiry_date, created_at)`. |
| 4 | **Customer Raw Bank Account Linking** | `app_payment_methods` stores gateway tokens + masked labels only (`bank_accounts` is finance-company scoped). | Add `public.customer_bank_accounts (id, customer_account_id, account_holder_name, bank_name, ifsc_code, account_number_encrypted, account_last4, is_verified, is_primary)` if raw bank payouts/refunds are required. |
| 5 | **WhatsApp vs SMS OTP Channel Audit** | `otp_verifications` lacks channel tracking columns. | Add `delivery_channel VARCHAR(20)`, `fallback_used BOOLEAN DEFAULT false`, `provider_message_id VARCHAR(150)` to `otp_verifications`. |
| 6 | **Push Notification Device Tokens** | `notifications` & `notification_settings` exist, but no token table. | Add `public.customer_device_tokens (id, customer_account_id, device_id, platform, fcm_token, is_active, updated_at)`. |
| 7 | **Historical Customer GPS Breadcrumbs** | `customer_live_locations` keeps only the latest ping (`UNIQUE(customer_id)`). | Add time-partitioned `public.customer_location_history` (30-day rolling retention) if route-playback history is needed beyond live location. |
| 8 | **Direct Signature & OTP FKs on Loan Acceptance** | Signature sits in `kyc_documents`, T&C in `loan_terms_agreements`, OTP in `otp_verifications` with no direct FK linking them. | Add nullable `signature_kyc_id UUID`, `otp_verification_id UUID` to `loan_terms_agreements` and FK on `loan_applications.payment_id -> mobile_down_payment(id)`. |
| 9 | **Expanded Vehicle Categories** | `body_type_enum` has 8 values (`sedan`, `hatchback`, `suv`, `muv`, `coupe`, `convertible`, `scooter`, `bike`) — no `three_wheeler` / `commercial`. | Add `three_wheeler` / `commercial` to `body_type_enum` or introduce a `vehicle_categories` master table if financing autos/LCVs. |
| 10 | **v3.1 Prepaid Wallet & Cold Archive Stub** | Specified in Master Plan v3.1, not yet present in current SQL files. | DB owner rollout of `owner_credit_wallets`, `owner_wallet_transactions`, `fn_debit_owner_wallet()`, and `archived_loan_index` (for >90-day closed loan lookups). |

---

## 12. Strict Developer Restrictions & Schema Governance

Because this PostgreSQL database simultaneously powers live Finance Company Desktop ERPs, Double-Entry Accounting, GST Invoicing, and Automated Voice AI Telecalling, the Customer App engineering team **MUST STRICTLY OBEY** the following rules:

1. **NO Direct DDL or Schema Redesign:** Do **NOT** run `CREATE TABLE`, `ALTER TABLE`, `DROP TABLE`, `ALTER TYPE`, `CREATE/DROP TRIGGER`, or `Base.metadata.create_all()` against any shared staging or production database.
2. **NO Unauthorized Alembic Migrations:** Do **NOT** initialize or execute Alembic migrations on the shared AutoFinex PostgreSQL database without explicit approval and execution by the AutoFinex Database Owner.
3. **Submit Schema Change Requests (SCRs):** Any required table, column, ENUM value, or index (including the 10 gaps listed in Section 11.2) MUST be submitted as a written SCR to the AutoFinex DB Owner, who maintains the canonical SQL scripts and cross-file trigger invariants.
4. **NEVER Expose Non-Hosted Vehicles or Other Tenants' Data:** Filtering `vehicle_detail.status = 'hosted'` + `finance_detail.is_active = 1` + `has_feature(owner_id, 'customer_app')` is a zero-tolerance security invariant.
5. **NEVER Bypass `loan_applications` Approval & Conversion Rules:** Never create `customers`/`loans` rows or allocate `hplno` before Finance Company approval AND customer T&C + OTP acceptance.
6. **NEVER Hardcode Subscription Plan Codes or Commercial Prices:** Gate exclusively via `public.has_feature(owner_id, feature_code)` and `owner_features`.
7. **NEVER Mutate Posted Accounting (`acc_*`) or Voice AI (`voice_*` / `ai_telecalling_*`) Tables Directly:** Let PostgreSQL triggers synchronize payment and loan events cleanly into the Voice AI subsystem.
