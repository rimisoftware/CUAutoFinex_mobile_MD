# AutoFinex Database & Customer App Architecture Overview

> **Handover Scope:** This documentation package is the authoritative database and business-logic reference for the **AutoFinex Customer Mobile App** engineering team (**Python / FastAPI / SQLAlchemy 2.x Async / Pydantic v2 / PostgreSQL 18+ / Flutter**).  
> **Confidentiality Notice:** Raw `.sql` schema scripts, internal desktop source code, and subscription commercial pricing are intentionally excluded from this handover. Everything required to build, integrate, and ship the Customer App against the shared PostgreSQL database is documented here.

---

## 1. Project & Customer App Overview

**AutoFinex** is a multi-tenant Indian vehicle financing ERP, double-entry accounting, field collection, and AI voice/chat platform used by finance companies (**Desktop / Web App**). Multiple finance companies operate under owner licenses (`owner` -> `finance_detail`) inside a shared PostgreSQL 18+ database.

The **AutoFinex Customer Mobile App** (Flutter Android & iOS + Python FastAPI backend) is the borrower- and buyer-facing mobile ecosystem connected to the same PostgreSQL database. It delivers six tightly integrated product pillars:

1. **OTP-First Customer Authentication:** Passwordless login via **WhatsApp OTP (primary)** with automatic or user-selected **SMS OTP (fallback)**, backed by 90-day persistent sessions (`refresh_tokens`) and optional biometric/MPIN lock (`customer_accounts.biometric_lock_enabled`).
2. **Second-Hand Vehicle Marketplace (Flipkart / Amazon Style):** Cross-tenant discovery of pre-owned vehicles published by participating online finance companies, strictly limited to vehicles marked `hosted`, with category browsing, wishlist/likes, cart flow, assurance badges, and finance offers.
3. **4-Step Loan Application & Zero Re-Entry Desktop Sync:** Guided mobile application capture (Personal & Income -> Address & Live GPS -> Vehicle & Loan Request -> Initial Payment, T&C, Digital Signature & OTP) stored in a pending review state (`submitted` / `under_review`) that surfaces directly inside the AutoFinex Desktop app (**Loan Entry -> Requests**) with zero manual re-entry, converting to a live loan **only** after Finance Company approval + customer T&C/OTP confirmation, followed by Application Process tracking and the **Delivery Checklist**.
4. **EMI Payments, Dues & Direct Settlement (Core Pillar #1):** Unified cross-finance loan passbook showing total due, paid amount, remaining balance, penalties, and EMI schedules across all finance companies linked to the customer (`mob_customers`), with online EMI/down-payment settlement directly into the Finance Company's primary linked bank account (`finance_bank_accounts`), customer payment method/bank linking (`app_payment_methods`), digital receipts (`receipts`), and GST Bills of Supply / Tax Invoices (`loan_charge_invoices`).
5. **Customer Location Tracking (Core Pillar #2):** Consent-gated, adaptive real-time/periodic GPS tracking (`customer_live_locations`, `fn_record_customer_live_location`) integrated with the loan application's home coordinates (`addresses.latitude` / `longitude`, `customers.home_latitude` / `home_longitude`), distance-from-home risk scoring (`fn_calculate_distance_km`, `fn_get_customer_risk_score`), and the desktop Customer Locator live map (`vw_customer_live_tracking`).
6. **Public Finance Company Reviews, Notifications & Customer AI Assistant:** Flipkart-style verified borrower ratings (`provider_reviews`, publicly visible across the app), multi-channel customer notifications (`notifications`, `notification_settings`), and an in-app **Customer AI Assistant** (`ai_conversations`, `ai_messages`, `ai_customer_memory`) answering hosted vehicle availability, finance company location/pricing, and personal EMI queries.

---

## 2. Database Technology & Architecture

| Architectural Dimension | Production Specification |
|---|---|
| **RDBMS Engine** | **PostgreSQL 18.0+** (verified by preflight guard `server_version_num >= 180000`) |
| **Primary Key Strategy** | Time-ordered **UUIDv7** via native PostgreSQL 18 `DEFAULT uuidv7()` across virtually all entity tables |
| **Extensions** | `pg_trgm` (trigram GIN indexes for fast `ILIKE '%...%'` search across 100K+ customer/vehicle/voucher records) |
| **Database Schemas** | **2 schemas:** `public` (all base tables, ENUMs, functions, triggers, operational views) and `ai_ro` (45 `security_barrier = true` tenant-isolated read-only views for the AI SQL Assistant) |
| **Multi-Tenancy Model** | Shared-schema logical isolation keyed by `finance_id` (`finance_detail.id`) grouped under an owner license (`owner.id`). Customer App users (`customer_accounts.id`) span multiple finance companies via the `mob_customers` junction table. |
| **Row-Level Security (RLS)** | Enabled on **55 tables** (**110 policies**) to strictly isolate the read-only `autofinex_voice_ro` role via `app.current_finance_id`; standard application RW roles bypass the voice-RO restriction via permissive policies (never `FORCE ROW LEVEL SECURITY`). |
| **Read-Only AI Roles** | `autofinex_voice_ro` (read-only + 3s statement timeout + RLS on `public`) and `autofinex_ai_sql_ro` (read-only + `search_path = ai_ro` strictly confined to 45 `ai_ro.*` views). |
| **Table Partitioning** | Range-partitioned by timestamp on `voice_call_summaries` (`call_date`) and `voice_call_biometrics` (`created_at`), with explicit `_default` partitions and rolling monthly partitions managed by `fn_ensure_voice_monthly_partitions()`. |
| **Timezone Convention** | Business dates and cutoffs use **IST (`Asia/Kolkata`)** inside ledger, payment, metering, and voice functions. |
| **High-Volume Archival Design** | Active loans + loans closed within 90 days remain in Hot PostgreSQL; older closed loans are planned to archive to verified cold object storage with a lightweight PostgreSQL index stub (`archived_loan_index` — see Schema Gaps in `DEVELOPER_GUIDE.md`). |

---

## 3. Source Artifacts & Workspace Modules Analyzed

All counts, structures, and rules in this documentation were extracted directly from the production schema definitions and companion application specifications:

| Category | Source Scope Analyzed | Role in System |
|---|---|---|
| **Core Schema** | `AutoFinex_final_schema.sql` (File 1 of 3) | Core ERP, Customer App, Marketplace, Loans, Payments, Sub-Due, Vehicles, KYC, GPS Tracking, Subscriptions, Hybrid RBAC, Settings, Deposits, Monthly Interest Loans, Hand Loans/Field Postings, Bad Debts, Custody, OCR, Platform Admin |
| **Accounting & GST Schema** | `Autofinex_account_schema.sql` (File 2 of 3) | Complete TallyPrime-style double-entry accounting (`acc_*`), GST Fee Tax Invoices / Bills of Supply / Credit Notes (`loan_charge_invoices`), 28 canonical system groups, and 18 cross-file FKs from File 1 -> File 2 |
| **AI & Voice Schema** | `AutoFinex_ai_voice_schema.sql` (File 3 of 3) | AI Assistant conversations/memory, AI Telecalling leads/logs/queues, Voice Call AI layered memory/callbacks/suppressions/biometrics/outbox, AI usage metering, 2 cross-file FKs, 16 cross-file reconciliation triggers, `ai_ro` schema (45 views), RLS policies, and read-only roles |
| **Subscription & Gating Spec** | `AUTOFINEX_MASTER_PLANS_AND_PRICING.md` (v3.1) | Canonical plan tiers (`A1`–`A4`), retired `A3P`, feature entitlements, capacity limits, prepaid AI/Alerts wallet gating rules, and mobile cost-control guardrails *(commercial pricing intentionally omitted from developer handover)* |
| **Backend & Desktop Codebase** | `backend/src/modules/*`, `autofinex-software/src/{pages,components}/*`, `autofinex_voice/*` | Desktop-to-mobile sync semantics (Vehicle Hosting, Loan Requests, `fn_process_customer_payment` allocation, Customer Locator live tracking, AI Voice Assistant & Telecalling metering/RLS) |

### Cross-File Reconciliation Summary (3 SQL Files)
- **Zero Duplicate Table, ENUM, Index, or Function Names:** All 3 files execute cleanly in strict order (**File 1 -> File 2 -> File 3**).
- **Idempotent Extension Declaration:** `CREATE EXTENSION IF NOT EXISTS pg_trgm` appears in both File 1 and File 2 (safe/idempotent).
- **Cross-File Foreign Keys:** 81 inline/table FKs in File 2 and File 3 reference File 1 parent tables; 18 `ALTER TABLE` FKs in File 2 link File 1 tables back to `acc_ledgers`, `acc_vouchers`, and `loan_charge_invoices`; 2 `ALTER TABLE` FKs in File 3 link File 1 `promise_to_pay` and `qr_payment_requests` to `ai_telecalling_call_logs`.
- **Cross-File Triggers:** File 3 attaches **16 triggers** onto File 1 tables (`contacts`, `customers`, `loans`, `payments`, `promise_to_pay`, `qr_payment_requests`, `sub_due`) so any payment or loan write from the Customer App automatically reconciles AI Voice telecalling state.
- **Documented Schema Anomalies & Discrepancies:** See `DEVELOPER_GUIDE.md` Section 11 for the exact list (e.g., `refresh_tokens.customer_account_id NOT NULL` vs `chk_refresh_token_owner`, unused `office_pay_mode_enum`, unconstrained `payments.customer_id` / `sub_due.payment_id`, SQL seed plan drift vs v3.1 Master Plan spec, and header comment count drift).

---

## 4. Verified Database Object Counts

Every count below is calculated strictly from the three source SQL files:

| Database Object Type | File 1 (`AutoFinex_final_schema.sql`) | File 2 (`Autofinex_account_schema.sql`) | File 3 (`AutoFinex_ai_voice_schema.sql`) | **Total** |
|---|---:|---:|---:|---:|
| **Schemas** | 1 (`public` default) | *(uses `public`)* | 1 (`ai_ro` created) | **2** (`public`, `ai_ro`) |
| **Extensions** | 1 (`pg_trgm`) | 1 (`pg_trgm`, idempotent repeat) | 0 | **1 unique** (2 declarations) |
| **Logical Base / Parent Tables** | 100 | 27 | 17 | **144** |
| **Explicit Default Partition Tables** | 0 | 0 | 2 | **2** (`146` total `CREATE TABLE`s) |
| **PostgreSQL ENUM Types** | 57 | 37 | 5 | **99** *(1 unused: `office_pay_mode_enum`)* |
| **Explicit Indexes (`CREATE INDEX`)** | 360 | 81 | 37 | **478** *(36 unique, 107 partial, 12 GIN, 22 expression)* |
| **Functions (`CREATE FUNCTION`)** | 46 | 3 | 33 | **82** *(42 trigger functions, 40 callable functions)* |
| **Triggers (`CREATE TRIGGER`)** | 51 | 2 | 19 | **72** |
| **Views (`CREATE VIEW`)** | 5 (`public`) | 2 (`public`) | 46 (`1 public` + `45 ai_ro`) | **53** |
| **Materialized Views** | 0 | 0 | 0 | **0** |
| **Standalone Sequences** | 0 | 0 | 0 | **0** *(counters use `tenant_document_counters`, `gst_document_counters`, `acc_voucher_type_fy_counters`)* |
| **Stored Generated Columns** | 1 | 3 | 0 | **4** |
| **Explicit Foreign Keys** | 252 *(251 table + 1 ALTER)* | 87 *(69 table + 18 ALTER)* | 52 *(50 table + 2 ALTER)* | **391** *(370 table + 21 ALTER)* |
| **RLS-Enabled Tables** | 0 | 0 | 55 *(+ child partitions)* | **55** |
| **RLS Policies** | 0 | 0 | 110 *(+ child partitions)* | **110** |
| **Read-Only Database Roles** | 0 | 0 | 2 (`autofinex_voice_ro`, `autofinex_ai_sql_ro`) | **2** |

> **Note on File Header Comments:** Source file header comments list slightly older counts (File 1 header says 94 tables / 43 functions; File 2 says 26 tables; File 3 says 15 base tables / 32 functions / 53 RLS tables) because later migrations appended tables, functions, and RLS policies. The table above reflects the **exact parsed object totals**.

---

## 5. Functional Modules & Customer App Feature-to-Database Mapping

### 5.1 Customer App Product Feature Mapping

| Customer App Feature | Primary DB Tables / Views / Functions | Mandatory Business Rules & Sync Semantics | Current SQL Coverage |
|---|---|---|---|
| **OTP-First Login (WhatsApp Primary + SMS Fallback)** | `otp_verifications`, `customer_accounts`, `refresh_tokens`, `qr_login_sessions`, `owner_whatsapp_settings` | Hash OTP in `otp_verifications.otp_hash`; enforce expiry & `attempt_count`; attempt WhatsApp OTP first and fall back to SMS OTP on failure/user selection; issue 90-day rotating `refresh_tokens` with device metadata (`device_id`, `platform`) and optional `biometric_lock_enabled`. | **Core Ready** *(Gap: no `delivery_channel` column on `otp_verifications` yet)* |
| **Hosted-Only Vehicle Marketplace** | `vehicle_detail`, `vehicle_info`, `vehicle_media`, `vehicle_assured`, `finance_detail`, `finance_branding_assets`, `addresses`, `address_history` | **STRICT RULE:** Customer App APIs MUST ALWAYS filter `vehicle_detail.status = 'hosted'` AND verify the owning finance company has an active online plan (`has_feature(owner_id, 'customer_app')`). Vehicles in `available`, `sales`, `seized`, or `sold` MUST NEVER be exposed. | **Core Ready** |
| **Category-Wise Browsing** | `vehicle_info.body_type` (`body_type_enum`), `vehicle_info.fuel_type`, `vehicle_info.transmission`, `vehicle_detail.deal_type` | Categories map from `body_type_enum` (`bike`, `scooter` -> Two-Wheeler; `sedan`, `hatchback`, `suv`, `muv`, `coupe`, `convertible` -> Four-Wheeler). | **Core Ready** *(Gap: no `three_wheeler` value in `body_type_enum` or separate category master table)* |
| **Like / Wishlist & Cart** | `wishlist` (`customer_account_id`, `vehicle_detail_id`) | Unique constraint prevents duplicate likes. Auto-hide wishlisted vehicles whose `vehicle_detail.status` is no longer `'hosted'`. | **Wishlist Ready / Cart Gap** *(No `cart_items` table exists in SQL yet)* |
| **Finance Offers** | `vehicle_assured`, `notifications` (`type = 'promotion'`) | `vehicle_assured` stores per-vehicle assurance perks (e.g., warranty, free service). | **Partial / Schema Gap** *(No dedicated `finance_offers` / `vehicle_offers` table exists in SQL yet; Desktop `HostVehiclePage.tsx` defines offer fields awaiting DB migration)* |
| **4-Step Loan Application & Zero Re-Entry Desktop Sync** | `loan_applications`, `loan_application_stage_history`, `addresses`, `kyc_documents`, `mobile_down_payment`, `loan_terms_agreements`, `otp_verifications` | **Step 1:** `cname`, `relative_name`, `relation_type`, `primary_mobile`, `aadhar_id`, `occupation_type`, `occupation_name`, `monthly_income` + photo in `kyc_documents` (`document_type = 'customer_photo'`, `entity_type = 'new_customer'`).<br>**Step 2:** `customer_address_id` -> `addresses` (full address + `latitude`, `longitude`).<br>**Step 3:** `vehicle_detail_id` (must be `hosted`), `outstanding_amount` / `down_payment`, `tenure_months`.<br>**Step 4:** `mobile_down_payment` (`loan_application_id`), `loan_terms_agreements` (`terms_type = 'pre_booking'` / `'loan_agreement'`), digital signature in `kyc_documents` (`document_type = 'signature'`), OTP in `otp_verifications`.<br>**Desktop Sync:** Submitted apps enter `status = 'submitted'` / `'under_review'` (Pending queue in Desktop **Loan Entry -> Requests**). Trigger `trg_loan_applications_preloan_guard` **blocks** setting `assigned_hplno`, `converted_customer_id`, or `converted_loan_id` until `status = 'approved'`. Conversion happens **only** after Finance Company approves AND customer completes T&C + OTP confirmation. | **Core Ready** *(Minor gaps: `loan_applications.payment_id` has no FK; no direct `otp_verification_id` / `signature_kyc_id` column on `loan_terms_agreements`)* |
| **Application Tracking & Delivery Checklist** | `loan_application_stage_history`, `delivery_checklist`, `documents`, `loan_cancellations` | `trg_loan_app_stage_log` auto-records every status change. Once converted to `loans`, track the 5 `checklist_item_enum` milestones (`documents_signed`, `vehicle_delivered`, `payment_received`, `rc_transfer`, `insurance_transfer`) and downloadable `documents`. | **Ready** |
| **Direct EMI Payments & Due Tracking (Core Pillar #1)** | `finance_bank_accounts`, `mobile_app_payment`, `mobile_down_payment`, `payments`, `sub_due`, `penalties`, `qr_payment_requests`, `receipts`, `auto_debit_mandates`, `auto_debit_execution_logs`, `loan_charge_invoices`, `fn_process_customer_payment()`, `fn_calculate_loan_ledger_summary()`, `fn_calculate_customer_due_summary()` | Route online payment settlements directly to the finance company's primary active account in `finance_bank_accounts` (`is_primary = true`, `is_active = true`). Record gateway transaction in `mobile_app_payment`, then invoke `fn_process_customer_payment()` on verified webhook/capture to post FIFO allocation into `sub_due` / `payments` with interest-first P&I split. Use `fn_calculate_loan_ledger_summary()` for exact total due, paid, overdue, penalty, and remaining balance. | **Ready** |
| **Customer Profile, Bank Linking & Cross-Finance Loans** | `customer_accounts`, `mob_customers`, `customers`, `loans`, `app_payment_methods`, `kyc_documents`, `fn_auto_link_mob_customer()` | `mob_customers` bridges 1 `customer_account_id` to all `customers` & `loans` rows across multiple finance companies; `trg_customers_auto_link` auto-links new loans on matching `aadhar_id`. `app_payment_methods` stores tokenized UPI/bank/card/AutoPay methods. | **Profile & Loans Ready / Gaps** *(No raw customer bank account table or `customer_personal_vehicles` table for non-financed personal vehicles)* |
| **Customer Location Tracking (Core Pillar #2)** | `customer_live_locations`, `customers` (`home_latitude`, `home_longitude`), `addresses` (`latitude`, `longitude`), `vw_customer_live_tracking`, `fn_record_customer_live_location()`, `fn_calculate_distance_km()`, `fn_get_customer_risk_score()` | Requires `customer_accounts.location_tracking_consent = true` and finance plan entitlement (`location_tracking`). Call `fn_record_customer_live_location()` for every linked active `customer_id` (automatically computes `distance_from_home`, `risk_level`, and `risk_score`). Enforce adaptive throttling (update on overdue loans or foreground open). | **Latest-Ping Ready** *(Gap: no historical GPS breadcrumb table `customer_location_history` yet)* |
| **Public Finance Company Reviews** | `provider_reviews` (`customer_account_id`, `loan_id`, `finance_id`, `rating`, `review_text`, `is_pinned`) | **Eligibility:** Must reference a valid `loan_id` owned by the authenticated customer (`UNIQUE(customer_account_id, loan_id)`). **Public Visibility:** Read endpoints expose ratings and reviews publicly to all customers per `finance_id`. | **Ready** |
| **Customer Notifications** | `notifications`, `notification_settings` | Deliver EMI reminders (`emi_reminder`), payment receipts (`payment_success`), loan request decisions (`loan`), document alerts (`document_ready`), and offers (`promotion`), respecting channel toggles in `notification_settings`. | **In-App Ready** *(Gap: no `customer_device_tokens` table for FCM/APNs push tokens yet)* |
| **Customer AI Assistant** | `ai_conversations`, `ai_messages`, `ai_customer_memory`, `ai_settings`, `ai_voice_usage_monthly`, `vehicle_detail` (`status = 'hosted'`), `finance_detail`, `fn_calculate_loan_ledger_summary()` | Persists threads (`channel = 'mobile_app'`) and extracted facts (`ai_customer_memory`). Answers hosted marketplace inventory queries (strictly `status = 'hosted'` + active online finance) and personal loan/EMI questions (strictly scoped to caller's `customer_account_id` via `mob_customers`). Gated by finance plan/wallet entitlements. | **Core Ready** *(Note: `ai_ro.*` views are for single-tenant finance staff AI, NOT cross-tenant Customer App marketplace search)* |

### 5.2 Complete Database Module Map (All 144 Logical Tables)

| # | Functional Module | Table Count | Key Tables |
|---|---|---:|---|
| 1 | **Customer Identity, Auth & App Engagement** | 12 | `customer_accounts`, `otp_verifications`, `refresh_tokens`, `qr_login_sessions`, `mob_customers`, `wishlist`, `provider_reviews`, `notifications`, `notification_settings`, `referrals`, `rewards_ledger`, `support_tickets` |
| 2 | **Borrower Profiles, KYC, Contacts & Locations** | 8 | `customers`, `guardians`, `contacts`, `addresses`, `address_history`, `kyc_documents`, `history_entries`, `customer_live_locations` |
| 3 | **Vehicle Inventory, Marketplace & Recovery** | 8 | `vehicle_info`, `vehicle_detail`, `vehicle_media`, `vehicle_assured`, `vehicle_expenses`, `godowns`, `seizing_vehicle`, `vehicle_custody_records` |
| 4 | **Loan Applications, Origination & Lifecycle** | 9 | `loan_applications`, `loan_application_stage_history`, `loan_terms_agreements`, `loans`, `delivery_checklist`, `documents`, `loan_cancellations`, `promise_to_pay`, `ptp_follow_ups` |
| 5 | **Payments, Settlements, Mandates & Receipts** | 10 | `finance_bank_accounts`, `app_payment_methods`, `mobile_app_payment`, `mobile_down_payment`, `payments`, `sub_due`, `penalties`, `qr_payment_requests`, `auto_debit_mandates`, `auto_debit_execution_logs`, `receipts` *(11 tables incl. `receipts`)* |
| 6 | **Finance Company, Subscriptions, RBAC & Platform** | 21 | `owner`, `finance_detail`, `finance_settings`, `finance_branding_assets`, `owner_whatsapp_settings`, `subscription_plans`, `owner_subscriptions`, `system_features`, `plan_features`, `owner_features`, `owner_addons`, `referral_campaigns`, `owner_referrals`, `owner_rewards_ledger`, `permissions`, `roles`, `role_permissions`, `tenant_document_counters`, `idempotency_keys`, `recent_activity`, `app_release_policy`, `platform_settings`, `admin_activity_logs` *(23 tables)* |
| 7 | **Staff, Field Agents, Attendance & Payroll** | 13 | `users`, `users_details`, `user_allowed_companies`, `agent_invitations`, `agent_invitation_redemptions`, `agent_locations`, `agent_login_sessions`, `agent_area_allocations`, `customer_agent_assignments`, `assignment_history`, `staff_customer_visits`, `staff_salary_structures`, `staff_payroll_records`, `staff_salary_advances`, `cash_variance_records` *(15 tables)* |
| 8 | **Non-EMI Lending, Deposits, Field Postings & OCR** | 14 | `bank_accounts`, `rsp_bank_master`, `deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_batches`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `office_expenses`, `ocr_batches`, `ocr_jobs` |
| 9 | **Double-Entry Accounting & GST Invoicing (File 2)** | 27 | `acc_group_master`, `acc_ledger_groups`, `acc_ledgers`, `acc_ledger_balances`, `acc_ledger_*` (10 config tables), `acc_cost_centres`, `acc_financial_years`, `acc_voucher_groups`, `acc_voucher_types`, `acc_voucher_type_fy_counters`, `acc_vouchers`, `acc_voucher_entries`, `acc_bill_references`, `acc_audit_log`, `gst_document_counters`, `loan_charge_invoices`, `loan_charge_invoice_items` |
| 10 | **AI Assistant, Telecalling & Voice AI (File 3)** | 17 *(+2 default partitions)* | `ai_conversations`, `ai_messages`, `ai_customer_memory`, `ai_settings`, `ai_telecalling_leads`, `ai_telecalling_call_logs`, `ai_call_queue_batches`, `ai_call_queue_items`, `voice_call_summaries` *(+ default)*, `voice_callbacks`, `voice_contact_suppressions`, `voice_customer_memory`, `voice_outbox_events`, `voice_speaker_profiles`, `voice_call_biometrics` *(+ default)*, `ai_voice_pricing_rates`, `ai_voice_usage_monthly` |

*(Total across all 10 modules = 12 + 8 + 8 + 9 + 11 + 23 + 15 + 14 + 27 + 17 = **144 logical tables** + 2 explicit default partition tables.)*

---

## 6. Subscription Plans & Feature Gating Summary

> **Important Handover Policy:** Per business confidentiality rules, this section specifies **only plan tiers, feature entitlements, usage quotas, and gating logic**. Commercial pricing and tariff amounts are strictly excluded.

AutoFinex enforces feature gating at the **Owner License (`owner.id`)** level, inherited by all `finance_detail` branches belonging to that owner. When serving Customer App traffic for a finance company (`finance_id`), the backend MUST resolve `finance_detail.owner_id` and evaluate entitlements from `owner_subscriptions` / `owner_features` / `has_feature(owner_id, feature_code)`.

### 6.1 Canonical Core Plans (`A1` – `A4` — Master Specification v3.1)

| Capability / Quota | `A1` — Offline Lifetime | `A2` — Cloud Solo | `A3` — Cloud Multi-5 *(Popular)* | `A4` — Cloud Group-10 |
|---|---|---|---|---|
| **Operating Mode** | Single-PC Offline Local-First | Online Cloud + Local-First | Online Cloud + Local-First | Online Cloud + Local-First |
| **Free Trial** | None (`0 days`) | `14 days` | `14 days` | `14 days` |
| **Core ERP, Full Accounting & Print Studio** | Included | Included | Included | Included |
| **Finance Companies (per License ID)** | `1` *(no extra branches)* | `1` *(expandable via add-on)* | Up to `5` *(expandable via add-on)* | Up to `10` *(expandable via add-on)* |
| **Hot Active Cloud Loans / Customers\*** | Unlimited *(Local PC only)* | `1,000` Active | `2,500` Active *(pooled)* | `10,000` Active *(pooled)* |
| **Closed Loans Archive History** | Unlimited *(Local PC)* | Unlimited *(Cold Cloud + Local)* | Unlimited *(Cold Cloud + Local)* | Unlimited *(Cold Cloud + Local)* |
| **Staff / Agent Accounts** | Unlimited *(Local PC)* | Unlimited *(15 concurrent/finance fair-use)* | Unlimited *(15 concurrent/finance fair-use)* | Unlimited *(15 concurrent/finance fair-use)* |
| **Desktop / Web Devices** | `1 PC` *(bound)* | Unlimited | Unlimited | Unlimited |
| **Cloud Media Storage Quota** | Local Disk Only | `2 GB` *(expandable)* | `5 GB` *(expandable)* | `15 GB` *(expandable)* |
| **Customer Mobile App & Hosted Marketplace** | **Blocked** | **Included** | **Included** | **Included** |
| **Collection Agent Mobile App** | **Blocked** | **Included** | **Included** | **Included** |
| **Online UPI / QR / Direct EMI Payments** | **Blocked** | **Included** | **Included** | **Included** |
| **Customer & Agent GPS Location Tracking** | **Blocked** | **Included** | **Included** | **Included** |
| **AI Assistant Text Chat (Free Monthly Starter)** | **Blocked** | `100` free text queries / mo | `100` free text queries / mo | `200` free text queries / mo |
| **Pay-As-You-Go Prepaid AI & Alerts Wallet** | **Blocked** *(requires `A2+`)* | **Enabled** | **Enabled** | **Enabled** |

*\*Only Active/Open loans plus closed loans inside the 90-day warm retention window count against the Hot Active Cloud limit; verified archived loans remain readable in Customer App history without consuming active slots.*

> **Retired Plan Code (`A3P`):** Legacy plan `A3P` (`Scale + Track`) exists in the initial SQL seed data for backward foreign-key compatibility, but is marked for retirement (`is_active = false`) under the v3.1 specification. Do **not** hardcode plan names (`A2`, `A3`, `A3P`, `A4`) in application code—always check feature codes (`has_feature(owner_id, '<feature_code>')` / `owner_features`) and numeric limits (`v_owner_subscription_status`).

### 6.2 Layer 2 — Pay-As-You-Go Prepaid AI & Alerts Wallet (Available on `A2`, `A3`, `A4`)

Variable AI and outbound messaging features are gated by an owner-scoped prepaid wallet (auto-stop when balance reaches zero; idempotent debit per operation):

| Wallet Service Code | Capability Gated | Customer App / Platform Impact |
|---|---|---|
| `ai_chatbot_text` | Text AI Assistant Query *(after monthly free starter quota)* | Gates Customer & Staff AI text queries once the plan's monthly free starter queries (`100` on `A2`/`A3`, `200` on `A4`) are exhausted |
| `ai_chatbot_voice` | Voice AI Assistant Turn (STT + LLM + TTS) | Gates voice-enabled AI assistant turns |
| `ai_ocr_scan` | AI Ledger / Document OCR Scan | Gates automated OCR extraction jobs (`ocr_batches` / `ocr_jobs`) |
| `ai_voice_call` | Automated AI Telecalling Voice Agent | Gates outbound collection calls (`ai_telecalling_leads` / `ai_telecalling_call_logs`); unanswered/busy calls incur zero deduction |
| `whatsapp_alert` | Managed WhatsApp Utility Alerts / OTP | Gates platform-managed WhatsApp notifications & OTP delivery *(alternatively unlocked via `whatsapp_byo_waba` add-on)* |
| `sms_alert` | DLT Transactional SMS Alerts / Fallback OTP | Gates SMS fallback OTP and transactional SMS alerts |

### 6.3 Optional Capacity & Feature Add-Ons (Available on `A2`–`A4`)

| Add-On Code | Entitlement Granted |
|---|---|
| `extra_finance_slot` | Adds `+1` additional finance company branch under the same `owner.id` |
| `extra_active_customers_1k` | Expands Hot Active Cloud Loan quota by `+1,000` active loans (+2 GB media storage) |
| `extra_storage_10gb` | Adds `+10 GB` cloud media storage |
| `whatsapp_byo_waba` | Unlocks Bring-Your-Own Meta WABA automation (`owner_whatsapp_settings`) |
| `voice_recording` | Enables field agent call/visit audio archive (90-day retention) |

### 6.4 Critical Migration Sync Note (Current SQL Seed vs v3.1 Plan Spec)
In the current deployed SQL seed (`AutoFinex_final_schema.sql`), `location_tracking` is still seeded on `A3P`/`A4` and `ai_chatbot`/`whatsapp_alerts`/`sms_alerts` on `A3`/`A3P`/`A4`, while `owner_credit_wallets`, `owner_wallet_transactions`, and `archived_loan_index` are scheduled for the next DB migration. **Backend developers MUST gate strictly by querying `has_feature(owner_id, feature_code)` and `owner_features` (not hardcoded plan-code `if` branches)** so that when the DB owner deploys the v3.1 migration, feature gates transition automatically without code rewrites.

---

## 7. Database Naming Conventions & Important Implementation Notes

- **Identifiers:** `snake_case` across all tables, columns, indexes, and functions.
- **Primary Keys:** Single-column `id uuid NOT NULL DEFAULT uuidv7()` on nearly all tables. Exceptions: natural/composite PKs on `permissions (code)`, `role_permissions (role_id, permission_code)`, `tenant_document_counters (finance_id, doc_type)`, `idempotency_keys (finance_id, scope, idempotency_key)`, `acc_voucher_type_fy_counters (finance_id, voucher_type_id, financial_year)`, `gst_document_counters (finance_id, financial_year, doc_type)`, `app_release_policy (channel)`, `platform_settings (key)`, and tenant-composite PKs on `voice_*` tables (`(finance_id, id)` or `(finance_id, <partition_ts>, id)`).
- **Monetary Precision:** `NUMERIC(15, 2)` for loan/payment/accounting amounts, `NUMERIC(12, 2)` for vehicle/down-payment/penalty/refund amounts, `NUMERIC(5, 2)` for interest/tax percentages, and `BIGINT` integer paise for AI metering (`ai_voice_pricing_rates`, `ai_voice_usage_monthly`). Always use Python `Decimal`—never `float`!
- **GPS Coordinates:** `NUMERIC(10, 7)` for `latitude` and `longitude`.
- **Timestamps:** Mix of `timestamp without time zone` (core & accounting tables) and `timestamp with time zone` (newer onboarding, RBAC, GST, AI voice, and platform tables). Preserve exact timezone awareness per column in SQLAlchemy models.
- **Polymorphic Entity Tables:** `addresses` (via `address_history.entity_type` + `entity_id::varchar(50)`) and `kyc_documents` (`entity_type` + `entity_id::varchar(50)`) link to multiple parent tables without DB-level FK constraints; always validate ownership in application code.
- **PostgreSQL Triggers Own Critical Invariants:** Never bypass or duplicate DB trigger logic blindly—especially `trg_payments_pi_sync`, `trg_sub_due_pi_sync`, `trg_sub_due_parent_status_sync`, `trg_loan_applications_preloan_guard`, `trg_loan_app_stage_log`, `trg_customers_auto_link`, `trg_enforce_single_primary_bank`, and the 16 File 3 Voice AI reconciliation triggers.

---

## 8. Documentation Navigation Guide

| File | Purpose | When to Read |
|---|---|---|
| [`DEVELOPER_GUIDE.md`](../DEVELOPER_GUIDE.md) | End-to-end FastAPI + SQLAlchemy 2.x + Flutter build blueprint, desktop-to-mobile sync workflows, feature gating matrix, trigger warnings, schema gaps & developer restrictions | **Read second (immediately after this README)** before writing any backend or Flutter code |
| [`tables_documentation.md`](./tables_documentation.md) | Exhaustive column-by-column specification of all **144 logical tables (+ 2 default partitions)** across all 3 schema files | Reference whenever building ORM models, queries, or Pydantic schemas |
| [`enums_documentation.md`](./enums_documentation.md) | Exact values, casing, schemas, and column usages for all **99 PostgreSQL ENUMs** | Reference whenever validating inputs or mapping enums to Flutter/Python |
| [`functions_triggers.md`](./functions_triggers.md) | Complete execution logic for all **82 PostgreSQL functions** and **72 triggers** | Mandatory read before writing payments, loan conversions, GPS tracking, or accounting mutations |
| [`relationships.md`](./relationships.md) | All **391 explicit foreign keys**, junction tables, cross-file/cross-schema dependencies, topological order, and `[Inferred]` relationships | Reference when designing JOIN queries, eager loading, and cascade behavior |
| [`03_PYTHON_MODELS/`](../03_PYTHON_MODELS/) | Production-ready SQLAlchemy 2.x + Pydantic v2 reference models (`enums.py`, `customer.py`, `loan.py`, `payment.py`) | Import or mirror directly into your FastAPI project |
