# AutoFinex Database Functions & Triggers Reference

> **Complete Behavioral Reference** for all **82 PostgreSQL functions** and **72 triggers** merged across the three AutoFinex schema files (`AutoFinex_final_schema.sql`, `Autofinex_account_schema.sql`, and `AutoFinex_ai_voice_schema.sql`).
> **Confidentiality Note:** Commercial subscription plan prices and internal AI unit tariff numbers are intentionally omitted from this developer reference.

---

## 1. Inventory Summary

| Source File | Total Functions | Trigger Functions | Callable Functions | Triggers Defined | Notes |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `AutoFinex_final_schema.sql` | **46** | 20 | 26 | **51** | Core loans, FIFO EMI engine, Customer App linking, location tracking, RBAC, plans, numbering |
| `Autofinex_account_schema.sql` | **3** | 2 | 1 | **2** | GST counters, double-entry balance validation & ledger balance accumulation |
| `AutoFinex_ai_voice_schema.sql` | **33** | 20 | 13 | **19** | Live ledger math, Voice AI orchestration, 16 cross-file triggers attached to File 1 tables |
| **TOTAL** | **82** | **42** | **40** | **72** | **0 orphan trigger functions; 0 duplicate names across files** |

## 2. Customer App Critical Functions & Triggers (Quick Reference)

Customer App Python/FastAPI developers will directly call or be affected by the following database-owned routines:

| Customer App Flow | Database Function / Trigger | Type | Developer Action Required |
| :--- | :--- | :---: | :--- |
| **Feature Gating (All Flows)** | `public.has_feature(owner_id, feature_code)` | Callable Function | **CALL** in FastAPI dependency guards before exposing marketplace, tracking, AI assistant, or notifications. |
| **Multi-Finance Auto-Linking** | `trg_customers_auto_link` -> `fn_auto_link_mob_customer()` | Trigger (`customers`) | **AUTOMATIC.** Auto-inserts `mob_customers` row when a new `customers` row matches an existing mobile user's `aadhar_id`. |
| **4-Step Loan Application** | `trg_loan_applications_preloan_guard` -> `fn_trg_guard_loan_application()` | Trigger (`loan_applications`) | **DO NOT VIOLATE.** Blocks setting `assigned_hplno`/`converted_*` before `status = 'approved'`; blocks terminal exits; enforces per-tenant addresses. |
| **Application Process Timeline** | `trg_loan_app_stage_log` -> `fn_trg_log_loan_app_stage()` | Trigger (`loan_applications`) | **AUTOMATIC.** Appends to `loan_application_stage_history` on every `status` update—do not double-insert. |
| **Loan Approval Conversion** | `public.fn_allocate_next_hplno(finance_id, ...)` | Callable Function | **CALL** strictly during approved conversion (`loan_applications` -> `customers` + `loans`). |
| **Direct EMI Settlement Bank** | `trg_enforce_single_primary_bank` -> `fn_trg_enforce_single_primary_bank()` | Trigger (`finance_bank_accounts`) | **AUTOMATIC.** Guarantees at most one `is_primary = true` bank account per `finance_id` for settlement routing. |
| **EMI Payment Allocation** | `public.fn_process_customer_payment(...)` | Callable Function | **CALL** after gateway webhook signature verification, then link `mobile_app_payment_id` on returned `payment_id`/`advance_ids`/`sub_due_ids` in the same DB transaction. |
| **P&I Split & Partial Due Sync** | `trg_payments_pi_sync`, `trg_sub_due_pi_sync`, `trg_sub_due_parent_status_sync` | Triggers (`payments`, `sub_due`) | **DO NOT DUPLICATE.** DB enforces `principal + interest = amount` and syncs parent `payments.status` automatically. |
| **Due Summary & EMI Ledger** | `public.fn_calculate_loan_ledger_summary(...)` & `fn_calculate_customer_due_summary(...)` | Callable Functions | **CALL** for Due & History Tracking screens (paid, remaining, overdue, penalties, next EMI date). |
| **Core Pillar #2: GPS Tracking** | `public.fn_record_customer_live_location(...)` | Callable Function | **CALL** from `POST /v1/location/ping` for each active linked `customer_id` whose tenant has `location_tracking` enabled. |
| **Phone Normalization & Voice Sync** | `trg_voice_contact_normalize`, `trg_voice_reconcile_on_payment_*`, `trg_voice_reconcile_on_sub_due_*`, `trg_voice_qr_paid_sync` | Cross-File Triggers (File 3 -> File 1) | **AUTOMATIC.** Mobile EMI payments immediately reconcile PTPs and cancel pending AI collection calls/callbacks in the same transaction. |

## 3. Cross-File Trigger Dependency Map

Although defined in `AutoFinex_ai_voice_schema.sql`, **16 triggers** attach directly to core tables defined in `AutoFinex_final_schema.sql`. Backend developers writing to these core tables must account for their automatic execution within the same transaction:

| Core Table (File 1) | Trigger Name (Defined in File 3) | Timing & Event | Granularity | Side Effects |
| :--- | :--- | :--- | :--- | :--- |
| `public.contacts` | `trg_voice_contact_normalize` | `BEFORE INSERT OR UPDATE OF number, is_dnc` | FOR EACH ROW | Calls `fn_trg_voice_contact_normalize()` |
| `public.contacts` | `trg_voice_contact_sync_lead_ins` | `AFTER INSERT` | FOR EACH STATEMENT (NEW TABLE AS new_rows) | Calls `fn_trg_voice_contact_sync_lead_ins()` |
| `public.contacts` | `trg_voice_contact_sync_lead_upd` | `AFTER UPDATE` | FOR EACH STATEMENT (OLD TABLE AS old_rows NEW TABLE AS new_rows) | Calls `fn_trg_voice_contact_sync_lead_upd()` |
| `public.customers` | `trg_voice_reconcile_on_customer_status` | `AFTER UPDATE OF loan_status` | FOR EACH ROW | Calls `fn_trg_voice_reconcile_on_customer_status()` |
| `public.loans` | `trg_voice_reconcile_on_loan_del` | `AFTER DELETE` | FOR EACH STATEMENT (OLD TABLE AS old_rows) | Calls `fn_trg_voice_reconcile_on_loan_del()` |
| `public.loans` | `trg_voice_reconcile_on_loan_ins` | `AFTER INSERT` | FOR EACH STATEMENT (NEW TABLE AS new_rows) | Calls `fn_trg_voice_reconcile_on_loan_ins()` |
| `public.loans` | `trg_voice_reconcile_on_loan_upd` | `AFTER UPDATE` | FOR EACH STATEMENT (OLD TABLE AS old_rows NEW TABLE AS new_rows) | Calls `fn_trg_voice_reconcile_on_loan_upd()` |
| `public.payments` | `trg_voice_reconcile_on_payment_del` | `AFTER DELETE` | FOR EACH STATEMENT (OLD TABLE AS old_rows) | Calls `fn_trg_voice_reconcile_on_payment_del()` |
| `public.payments` | `trg_voice_reconcile_on_payment_ins` | `AFTER INSERT` | FOR EACH STATEMENT (NEW TABLE AS new_rows) | Calls `fn_trg_voice_reconcile_on_payment_ins()` |
| `public.payments` | `trg_voice_reconcile_on_payment_upd` | `AFTER UPDATE` | FOR EACH STATEMENT (OLD TABLE AS old_rows NEW TABLE AS new_rows) | Calls `fn_trg_voice_reconcile_on_payment_upd()` |
| `public.promise_to_pay` | `trg_voice_ptp_after_status` | `AFTER UPDATE OF ptp_status` | FOR EACH ROW | Calls `fn_trg_voice_ptp_after_status()` |
| `public.promise_to_pay` | `trg_voice_ptp_before_insert` | `BEFORE INSERT` | FOR EACH ROW | Calls `fn_trg_voice_ptp_before_insert()` |
| `public.qr_payment_requests` | `trg_voice_qr_paid_sync` | `AFTER UPDATE OF status` | FOR EACH ROW | Calls `fn_trg_voice_qr_paid_sync()` |
| `public.sub_due` | `trg_voice_reconcile_on_sub_due_del` | `AFTER DELETE` | FOR EACH STATEMENT (OLD TABLE AS old_rows) | Calls `fn_trg_voice_reconcile_on_sub_due_del()` |
| `public.sub_due` | `trg_voice_reconcile_on_sub_due_ins` | `AFTER INSERT` | FOR EACH STATEMENT (NEW TABLE AS new_rows) | Calls `fn_trg_voice_reconcile_on_sub_due_ins()` |
| `public.sub_due` | `trg_voice_reconcile_on_sub_due_upd` | `AFTER UPDATE` | FOR EACH STATEMENT (OLD TABLE AS old_rows NEW TABLE AS new_rows) | Calls `fn_trg_voice_reconcile_on_sub_due_upd()` |

## 4. Complete PostgreSQL Functions Catalog (All 82 Functions)

### 4.1 Master Function Index

| # | Function Name | Source File | Category | Return Type | Trigger? |
| :-: | :--- | :--- | :--- | :--- | :---: |
| 1 | [`public.activate_owner_addon`](#fn-activate-owner-addon) | `AutoFinex_final_schema.sql:2986` | Subscription, Plans & Feature Gating | `uuid` | No |
| 2 | [`public.activate_owner_subscription`](#fn-activate-owner-subscription) | `AutoFinex_final_schema.sql:3029` | Subscription, Plans & Feature Gating | `uuid` | No |
| 3 | [`public.build_plan_snapshot`](#fn-build-plan-snapshot) | `AutoFinex_final_schema.sql:3304` | Subscription, Plans & Feature Gating | `jsonb` | No |
| 4 | [`public.fn_assign_bulk_customers_to_agent`](#fn-fn-assign-bulk-customers-to-agent) | `AutoFinex_final_schema.sql:3349` | Field Operations, Staff & Payroll | `jsonb` | No |
| 5 | [`public.fn_assign_customer_to_agent`](#fn-fn-assign-customer-to-agent) | `AutoFinex_final_schema.sql:3378` | Field Operations, Staff & Payroll | `jsonb` | No |
| 6 | [`public.fn_auto_link_mob_customer`](#fn-fn-auto-link-mob-customer) | `AutoFinex_final_schema.sql:3427` | Customer App Identity & Location Tracking | `trigger` | Yes |
| 7 | [`public.fn_calculate_distance_km`](#fn-fn-calculate-distance-km) | `AutoFinex_final_schema.sql:3469` | Customer App Identity & Location Tracking | `numeric` | No |
| 8 | [`public.fn_calculate_staff_monthly_payroll`](#fn-fn-calculate-staff-monthly-payroll) | `AutoFinex_final_schema.sql:3502` | Field Operations, Staff & Payroll | `jsonb` | No |
| 9 | [`public.fn_clamped_installment_date`](#fn-fn-clamped-installment-date) | `AutoFinex_final_schema.sql:3635` | Loans, EMI Allocation & Payment Processing | `date` | No |
| 10 | [`public.fn_disburse_staff_salary`](#fn-fn-disburse-staff-salary) | `AutoFinex_final_schema.sql:3664` | Field Operations, Staff & Payroll | `jsonb` | No |
| 11 | [`public.fn_existing_max_doc_number`](#fn-fn-existing-max-doc-number) | `AutoFinex_final_schema.sql:3715` | Tenant Document Numbering & HPL Allocation | `integer` | No |
| 12 | [`public.fn_get_customer_risk_score`](#fn-fn-get-customer-risk-score) | `AutoFinex_final_schema.sql:3797` | Customer App Identity & Location Tracking | `integer` | No |
| 13 | [`public.fn_get_loan_installment_parts`](#fn-fn-get-loan-installment-parts) | `AutoFinex_final_schema.sql:3835` | Loans, EMI Allocation & Payment Processing | `TABLE(loan_id uuid, due_amount numeri...` | No |
| 14 | [`public.fn_loan_anchor_due_day`](#fn-fn-loan-anchor-due-day) | `AutoFinex_final_schema.sql:3930` | Loans, EMI Allocation & Payment Processing | `integer` | No |
| 15 | [`public.fn_next_tenant_doc_number`](#fn-fn-next-tenant-doc-number) | `AutoFinex_final_schema.sql:3939` | Tenant Document Numbering & HPL Allocation | `integer` | No |
| 16 | [`public.fn_allocate_next_hplno`](#fn-fn-allocate-next-hplno) | `AutoFinex_final_schema.sql:3999` | Tenant Document Numbering & HPL Allocation | `integer` | No |
| 17 | [`public.fn_process_customer_payment`](#fn-fn-process-customer-payment) | `AutoFinex_final_schema.sql:4098` | Loans, EMI Allocation & Payment Processing | `jsonb` | No |
| 18 | [`public.fn_record_agent_live_location`](#fn-fn-record-agent-live-location) | `AutoFinex_final_schema.sql:4655` | Field Operations, Staff & Payroll | `jsonb` | No |
| 19 | [`public.fn_record_customer_live_location`](#fn-fn-record-customer-live-location) | `AutoFinex_final_schema.sql:4688` | Customer App Identity & Location Tracking | `jsonb` | No |
| 20 | [`public.fn_set_tenant_doc_counter`](#fn-fn-set-tenant-doc-counter) | `AutoFinex_final_schema.sql:4762` | Tenant Document Numbering & HPL Allocation | `integer` | No |
| 21 | [`public.fn_split_amount_interest_first`](#fn-fn-split-amount-interest-first) | `AutoFinex_final_schema.sql:4810` | Loans, EMI Allocation & Payment Processing | `TABLE(principal_amount numeric, inter...` | No |
| 22 | [`public.fn_trg_ai_sync_and_tenant_guard`](#fn-fn-trg-ai-sync-and-tenant-guard) | `AutoFinex_final_schema.sql:4849` | RBAC & Security Guard Triggers | `trigger` | Yes |
| 23 | [`public.fn_trg_assign_doc_number`](#fn-fn-trg-assign-doc-number) | `AutoFinex_final_schema.sql:4915` | Tenant Document Numbering & HPL Allocation | `trigger` | Yes |
| 24 | [`public.fn_trg_block_rbac_truncate`](#fn-fn-trg-block-rbac-truncate) | `AutoFinex_final_schema.sql:4942` | RBAC & Security Guard Triggers | `trigger` | Yes |
| 25 | [`public.fn_trg_bump_role_perm_version`](#fn-fn-trg-bump-role-perm-version) | `AutoFinex_final_schema.sql:4954` | RBAC & Security Guard Triggers | `trigger` | Yes |
| 26 | [`public.fn_trg_enforce_senthur_tenant_guard`](#fn-fn-trg-enforce-senthur-tenant-guard) | `AutoFinex_final_schema.sql:4972` | Tenant Isolation & Record Lifecycle Guards | `trigger` | Yes |
| 27 | [`public.fn_trg_enforce_single_primary_bank`](#fn-fn-trg-enforce-single-primary-bank) | `AutoFinex_final_schema.sql:5234` | Loans, EMI Allocation & Payment Processing | `trigger` | Yes |
| 28 | [`public.fn_trg_guard_closed_record_mutation`](#fn-fn-trg-guard-closed-record-mutation) | `AutoFinex_final_schema.sql:5249` | Tenant Isolation & Record Lifecycle Guards | `trigger` | Yes |
| 29 | [`public.fn_trg_guard_loan_application`](#fn-fn-trg-guard-loan-application) | `AutoFinex_final_schema.sql:5361` | Loans, EMI Allocation & Payment Processing | `trigger` | Yes |
| 30 | [`public.fn_trg_guard_posting_item_lifecycle`](#fn-fn-trg-guard-posting-item-lifecycle) | `AutoFinex_final_schema.sql:5453` | Tenant Isolation & Record Lifecycle Guards | `trigger` | Yes |
| 31 | [`public.fn_trg_log_assignment_history`](#fn-fn-trg-log-assignment-history) | `AutoFinex_final_schema.sql:5504` | Field Operations, Staff & Payroll | `trigger` | Yes |
| 32 | [`public.fn_trg_log_loan_app_stage`](#fn-fn-trg-log-loan-app-stage) | `AutoFinex_final_schema.sql:5531` | Loans, EMI Allocation & Payment Processing | `trigger` | Yes |
| 33 | [`public.fn_trg_payments_pi_sync`](#fn-fn-trg-payments-pi-sync) | `AutoFinex_final_schema.sql:5548` | Loans, EMI Allocation & Payment Processing | `trigger` | Yes |
| 34 | [`public.fn_trg_protect_owner_role_permissions`](#fn-fn-trg-protect-owner-role-permissions) | `AutoFinex_final_schema.sql:5623` | RBAC & Security Guard Triggers | `trigger` | Yes |
| 35 | [`public.fn_trg_protect_system_roles`](#fn-fn-trg-protect-system-roles) | `AutoFinex_final_schema.sql:5649` | RBAC & Security Guard Triggers | `trigger` | Yes |
| 36 | [`public.fn_trg_rbac_touch_updated_at`](#fn-fn-trg-rbac-touch-updated-at) | `AutoFinex_final_schema.sql:5684` | RBAC & Security Guard Triggers | `trigger` | Yes |
| 37 | [`public.fn_trg_sub_due_parent_status_sync`](#fn-fn-trg-sub-due-parent-status-sync) | `AutoFinex_final_schema.sql:5696` | Loans, EMI Allocation & Payment Processing | `trigger` | Yes |
| 38 | [`public.fn_trg_sub_due_pi_sync`](#fn-fn-trg-sub-due-pi-sync) | `AutoFinex_final_schema.sql:5770` | Loans, EMI Allocation & Payment Processing | `trigger` | Yes |
| 39 | [`public.fn_trg_touch_updated_at`](#fn-fn-trg-touch-updated-at) | `AutoFinex_final_schema.sql:5862` | Utility & Housekeeping Triggers | `trigger` | Yes |
| 40 | [`public.fn_trg_track_ptp_broken`](#fn-fn-trg-track-ptp-broken) | `AutoFinex_final_schema.sql:5873` | Loans, EMI Allocation & Payment Processing | `trigger` | Yes |
| 41 | [`public.fn_trg_uac_sync_and_tenant_guard`](#fn-fn-trg-uac-sync-and-tenant-guard) | `AutoFinex_final_schema.sql:5887` | RBAC & Security Guard Triggers | `trigger` | Yes |
| 42 | [`public.fn_unassign_customer`](#fn-fn-unassign-customer) | `AutoFinex_final_schema.sql:5945` | Field Operations, Staff & Payroll | `jsonb` | No |
| 43 | [`public.get_next_hplno`](#fn-get-next-hplno) | `AutoFinex_final_schema.sql:5974` | Tenant Document Numbering & HPL Allocation | `integer` | No |
| 44 | [`public.has_feature`](#fn-has-feature) | `AutoFinex_final_schema.sql:6003` | Subscription, Plans & Feature Gating | `boolean` | No |
| 45 | [`public.fn_generate_cu_referral_code`](#fn-fn-generate-cu-referral-code) | `AutoFinex_final_schema.sql:6021` | Subscription, Plans & Feature Gating | `character varying` | No |
| 46 | [`public.fn_grant_or_extend_owner_addon`](#fn-fn-grant-or-extend-owner-addon) | `AutoFinex_final_schema.sql:6053` | Subscription, Plans & Feature Gating | `TABLE(addon_id uuid, expires_at times...` | No |
| 47 | [`public.fn_next_gst_doc_number`](#fn-fn-next-gst-doc-number) | `Autofinex_account_schema.sql:870` | Accounting & GST Engine | `integer` | No |
| 48 | [`public.fn_trg_update_ledger_balance_after_insert`](#fn-fn-trg-update-ledger-balance-after-insert) | `Autofinex_account_schema.sql:901` | Accounting & GST Engine | `trigger` | Yes |
| 49 | [`public.fn_trg_voucher_entry_balance_check`](#fn-fn-trg-voucher-entry-balance-check) | `Autofinex_account_schema.sql:932` | Accounting & GST Engine | `trigger` | Yes |
| 50 | [`public.fn_calculate_customer_due_summary`](#fn-fn-calculate-customer-due-summary) | `AutoFinex_ai_voice_schema.sql:630` | Loans, EMI Allocation & Payment Processing | `TABLE(finance_id uuid, loan_id uuid, ...` | No |
| 51 | [`public.fn_calculate_loan_ledger_summary`](#fn-fn-calculate-loan-ledger-summary) | `AutoFinex_ai_voice_schema.sql:735` | Loans, EMI Allocation & Payment Processing | `TABLE(finance_id uuid, customer_id uu...` | No |
| 52 | [`public.fn_check_voice_call_eligibility`](#fn-fn-check-voice-call-eligibility) | `AutoFinex_ai_voice_schema.sql:998` | AI & Voice Telecalling Engine | `jsonb` | No |
| 53 | [`public.fn_claim_due_voice_leads`](#fn-fn-claim-due-voice-leads) | `AutoFinex_ai_voice_schema.sql:1285` | AI & Voice Telecalling Engine | `SETOF ai_telecalling_leads` | No |
| 54 | [`public.fn_complete_voice_call`](#fn-fn-complete-voice-call) | `AutoFinex_ai_voice_schema.sql:1410` | AI & Voice Telecalling Engine | `jsonb` | No |
| 55 | [`public.fn_ensure_voice_monthly_partitions`](#fn-fn-ensure-voice-monthly-partitions) | `AutoFinex_ai_voice_schema.sql:1762` | AI & Voice Telecalling Engine | `integer` | No |
| 56 | [`public.fn_expire_broken_ptps`](#fn-fn-expire-broken-ptps) | `AutoFinex_ai_voice_schema.sql:1818` | AI & Voice Telecalling Engine | `integer` | No |
| 57 | [`public.fn_get_precall_memory_bundle`](#fn-fn-get-precall-memory-bundle) | `AutoFinex_ai_voice_schema.sql:1841` | AI & Voice Telecalling Engine | `jsonb` | No |
| 58 | [`public.fn_get_voice_loan_financial_facts`](#fn-fn-get-voice-loan-financial-facts) | `AutoFinex_ai_voice_schema.sql:2005` | AI & Voice Telecalling Engine | `jsonb` | No |
| 59 | [`public.fn_normalize_indian_phone_e164`](#fn-fn-normalize-indian-phone-e164) | `AutoFinex_ai_voice_schema.sql:2104` | AI & Voice Telecalling Engine | `character varying` | No |
| 60 | [`public.fn_reconcile_customer_voice_state`](#fn-fn-reconcile-customer-voice-state) | `AutoFinex_ai_voice_schema.sql:2130` | AI & Voice Telecalling Engine | `void` | No |
| 61 | [`public.fn_record_telecall_outcome`](#fn-fn-record-telecall-outcome) | `AutoFinex_ai_voice_schema.sql:2312` | AI & Voice Telecalling Engine | `jsonb` | No |
| 62 | [`public.fn_refresh_daily_overdue_leads`](#fn-fn-refresh-daily-overdue-leads) | `AutoFinex_ai_voice_schema.sql:2388` | AI & Voice Telecalling Engine | `integer` | No |
| 63 | [`public.fn_trg_voice_call_log_after_insert`](#fn-fn-trg-voice-call-log-after-insert) | `AutoFinex_ai_voice_schema.sql:2488` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 64 | [`public.fn_trg_voice_call_log_before_insert`](#fn-fn-trg-voice-call-log-before-insert) | `AutoFinex_ai_voice_schema.sql:2575` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 65 | [`public.fn_trg_voice_contact_normalize`](#fn-fn-trg-voice-contact-normalize) | `AutoFinex_ai_voice_schema.sql:2621` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 66 | [`public.fn_trg_voice_contact_sync_lead_ins`](#fn-fn-trg-voice-contact-sync-lead-ins) | `AutoFinex_ai_voice_schema.sql:2639` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 67 | [`public.fn_trg_voice_contact_sync_lead_upd`](#fn-fn-trg-voice-contact-sync-lead-upd) | `AutoFinex_ai_voice_schema.sql:2658` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 68 | [`public.fn_trg_voice_ptp_after_status`](#fn-fn-trg-voice-ptp-after-status) | `AutoFinex_ai_voice_schema.sql:2682` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 69 | [`public.fn_trg_voice_ptp_before_insert`](#fn-fn-trg-voice-ptp-before-insert) | `AutoFinex_ai_voice_schema.sql:2720` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 70 | [`public.fn_trg_voice_qr_paid_sync`](#fn-fn-trg-voice-qr-paid-sync) | `AutoFinex_ai_voice_schema.sql:2754` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 71 | [`public.fn_trg_voice_reconcile_on_customer_status`](#fn-fn-trg-voice-reconcile-on-customer-status) | `AutoFinex_ai_voice_schema.sql:2765` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 72 | [`public.fn_trg_voice_reconcile_on_loan_del`](#fn-fn-trg-voice-reconcile-on-loan-del) | `AutoFinex_ai_voice_schema.sql:2776` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 73 | [`public.fn_trg_voice_reconcile_on_loan_ins`](#fn-fn-trg-voice-reconcile-on-loan-ins) | `AutoFinex_ai_voice_schema.sql:2795` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 74 | [`public.fn_trg_voice_reconcile_on_loan_upd`](#fn-fn-trg-voice-reconcile-on-loan-upd) | `AutoFinex_ai_voice_schema.sql:2814` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 75 | [`public.fn_trg_voice_reconcile_on_payment_del`](#fn-fn-trg-voice-reconcile-on-payment-del) | `AutoFinex_ai_voice_schema.sql:2855` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 76 | [`public.fn_trg_voice_reconcile_on_payment_ins`](#fn-fn-trg-voice-reconcile-on-payment-ins) | `AutoFinex_ai_voice_schema.sql:2874` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 77 | [`public.fn_trg_voice_reconcile_on_payment_upd`](#fn-fn-trg-voice-reconcile-on-payment-upd) | `AutoFinex_ai_voice_schema.sql:2896` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 78 | [`public.fn_trg_voice_reconcile_on_sub_due_del`](#fn-fn-trg-voice-reconcile-on-sub-due-del) | `AutoFinex_ai_voice_schema.sql:2934` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 79 | [`public.fn_trg_voice_reconcile_on_sub_due_ins`](#fn-fn-trg-voice-reconcile-on-sub-due-ins) | `AutoFinex_ai_voice_schema.sql:2953` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 80 | [`public.fn_trg_voice_reconcile_on_sub_due_upd`](#fn-fn-trg-voice-reconcile-on-sub-due-upd) | `AutoFinex_ai_voice_schema.sql:2975` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 81 | [`public.fn_trg_voice_suppression_sync`](#fn-fn-trg-voice-suppression-sync) | `AutoFinex_ai_voice_schema.sql:3012` | AI & Voice Telecalling Engine | `trigger` | Yes |
| 82 | [`public.fn_record_ai_voice_usage`](#fn-fn-record-ai-voice-usage) | `AutoFinex_ai_voice_schema.sql:3074` | AI & Voice Telecalling Engine | `TABLE( finance_consumed_credits bigin...` | No |

### 4.2 Subscription, Plans & Feature Gating (6 Functions)

<a id="fn-activate-owner-addon"></a>
#### `public.activate_owner_addon`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 2986–3026)
- **Parameters:** `p_owner_id uuid, p_addon_code character varying, p_validity_days integer, p_paid_amount numeric, p_payment_id character varying DEFAULT NULL::character varying, p_payment_gateway character varying DEFAULT NULL::character varying, p_quantity integer DEFAULT 1`
- **Return Type:** `uuid`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Activates a standalone feature add-on for an owner account and upserts the corresponding entitlement into `owner_features`.
- **Execution Logic:**
  - Validates `p_addon_code` exists and is active (`is_active = true`) in `system_features`; raises an exception if missing or inactive.
  - Computes `v_expires_at := CURRENT_TIMESTAMP + (p_validity_days || ' days')::INTERVAL`.
  - Inserts an `'active'` purchase record into `owner_addons` with `activated_by = 'self'`, `quantity = p_quantity`, and payment gateway reference fields.
  - Upserts `(p_owner_id, p_addon_code)` into `owner_features` with `is_enabled = true`, `source = 'addon'`, `granted_by = 'addon_purchase'`; on conflict extends `expires_at` via `GREATEST(COALESCE(existing, CURRENT_TIMESTAMP), EXCLUDED.expires_at)`.
  - Returns the newly inserted `owner_addons.id` UUID.
- **Tables Read:** `public.system_features`
- **Tables Modified:** `public.owner_addons`, `public.owner_features`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Raises an unhandled PostgreSQL exception if `p_addon_code` is not found or inactive in `system_features`. Does not lock `owner` row explicitly (unlike `activate_owner_subscription`).

<a id="fn-activate-owner-subscription"></a>
#### `public.activate_owner_subscription`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3029–3301)
- **Parameters:** `p_owner_id uuid, p_plan_id uuid, p_billing_cycle billing_cycle_enum, p_paid_amount numeric, p_payment_id character varying DEFAULT NULL::character varying, p_payment_gateway character varying DEFAULT NULL::character varying, p_is_trial boolean DEFAULT false, p_referral_id uuid DEFAULT NULL::uuid, p_discount_amount numeric DEFAULT 0.00, p_discount_reason character varying DEFAULT NULL::character varying, p_activated_by character varying DEFAULT NULL::character varying`
- **Return Type:** `uuid`
- **Language & Attributes:** `plpgsql` | VOLATILE (default), SET search_path = pg_catalog, public
- **Purpose:** Atomically activates or transitions an owner's subscription plan (paid or trial), snapshots plan entitlements, enforces offline-downgrade add-on suspension guardrails, and reconciles `owner_features`.
- **Execution Logic:**
  - Acquires a row-level `FOR UPDATE` lock on `public.owner` (`id = p_owner_id`) to serialize concurrent subscription/add-on changes; raises `SQLSTATE P0002` if owner is not found.
  - Normalizes `p_is_trial` and `p_discount_amount`; rejects negative `p_paid_amount`, negative `p_discount_amount`, or `NULL` `p_billing_cycle` (`SQLSTATE 22023`).
  - Calls `public.build_plan_snapshot(p_plan_id)` to freeze plan metadata and extracts `online_mode` boolean from `v_snapshot->'features'->>'online_mode'`.
  - Computes `v_expires_at`: for trials, uses `trial_days` from snapshot (default 14, rejecting `<= 0` with `SQLSTATE 22023`); for paid plans, maps `one_time` to `2099-12-31 23:59:59`, `monthly` (+1 month), `quarterly` (+3 months), `half_yearly` (+6 months), `yearly` (+1 year).
  - Expires all prior `'active'` or `'trial'` rows in `owner_subscriptions` for the owner, inserts the new subscription row (with `plan_snapshot`), and updates `owner.active_subscription_id` (setting `trial_used = true` if trial).
  - Offline Downgrade Guardrail: if the new plan does NOT include `online_mode`, suspends all `'active'`/`'payment_pending'` rows in `owner_addons` (except `addon_code = 'offline_mode'`), appends `[Suspended: downgraded to offline-only plan]` to notes, and disables any `owner_features` not included in the new plan.
  - Online Plan Reconciliation: if the new plan includes `online_mode`, checks whether dropped plan features are still covered by unexpired active rows in `owner_addons` (preserving them as `source = 'addon'` with their max expiry/credit cap) and disables all remaining unincluded `source = 'plan'` features.
  - Upserts all `is_included = true` rows from `plan_features` into `owner_features` without truncating longer-lived active `addon`/`referral` expiries; strips any prior suspension note when reactivated.
  - Returns the new `owner_subscriptions.id` UUID.
- **Tables Read:** `public.owner`, `public.subscription_plans`, `public.plan_features`, `public.owner_addons`, `public.owner_features`
- **Tables Modified:** `public.owner`, `public.owner_subscriptions`, `public.owner_addons`, `public.owner_features`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.build_plan_snapshot()`
- **Edge Cases & Error Handling:** Uses `SET search_path = pg_catalog, public`. Raises `P0002` (owner missing) or `22023` (invalid billing cycle, negative amount, or 0-day trial). Customer App visibility depends on the resulting `online_mode` and `customer_app` flags in `owner_features`.

<a id="fn-build-plan-snapshot"></a>
#### `public.build_plan_snapshot`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3304–3346)
- **Parameters:** `p_plan_id uuid`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | STABLE, SET search_path = pg_catalog, public
- **Purpose:** Builds an immutable JSONB snapshot of an active subscription plan's quotas, trial duration, billing metadata columns, and included feature-flag map for storage on `owner_subscriptions.plan_snapshot`.
- **Execution Logic:**
  - Queries `public.subscription_plans` where `id = p_plan_id AND is_active = true`.
  - Aggregates all rows from `public.plan_features` for that plan into a JSON object (`feature_code -> is_included`).
  - Constructs a `JSONB` payload containing plan identifiers (`plan_id`, `plan_code`, `plan_name`, `version`), billing metadata column values from `subscription_plans`, entity limit quotas (`max_customers`, `max_loans`, `max_finances`, `max_users`, `max_devices`), `features`, `trial_days`, and `snapshot_taken_at`.
  - Raises an exception if the plan is missing or inactive.
- **Tables Read:** `public.subscription_plans`, `public.plan_features`
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `STABLE` with `SET search_path = pg_catalog, public`. **Customer App Security Rule:** Never expose raw `owner_subscriptions.plan_snapshot` billing fields in Customer App API responses.

<a id="fn-has-feature"></a>
#### `public.has_feature`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 6003–6018)
- **Parameters:** `p_owner_id uuid, p_feature_code character varying`
- **Return Type:** `boolean`
- **Language & Attributes:** `plpgsql` | STABLE
- **Purpose:** Authoritative O(1) feature-gating check returning `TRUE` if an owner currently holds an enabled, unexpired entitlement for `p_feature_code`.
- **Execution Logic:**
  - Evaluates `EXISTS (SELECT 1 FROM owner_features WHERE owner_id = p_owner_id AND feature_code = p_feature_code AND is_enabled = true AND (expires_at IS NULL OR expires_at > CURRENT_TIMESTAMP))`.
- **Tables Read:** `public.owner_features`
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** **CRITICAL Customer App Gating Standard:** Always call `SELECT public.has_feature(:owner_id, :feature_code)` (never hardcode plan codes like `'A2'`/`'A3'`/`'A4'`). Handles plan entitlements, active paid add-ons, and referral grants uniformly.

<a id="fn-fn-generate-cu-referral-code"></a>
#### `public.fn_generate_cu_referral_code`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 6021–6050)
- **Parameters:** `(none)`
- **Return Type:** `character varying`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Generates a unique 8-character owner referral code prefixed with `'CU'` followed by 6 Crockford-like unambiguous alphanumeric characters.
- **Execution Logic:**
  - Loops up to 30 attempts generating random bytes from `gen_random_uuid()`.
  - Maps 6 byte-pairs modulo 30 onto alphabet `'23456789ABCDEFGHJKMNPQRSTVWXYZ'` (excluding visually ambiguous `0, 1, I, L, O, U`).
  - Checks uniqueness against `owner.referral_code` (case-insensitive) and returns the first unused code; raises exception after 30 collisions.
- **Tables Read:** `public.owner`
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Used during owner onboarding (`owner.referral_code`).

<a id="fn-fn-grant-or-extend-owner-addon"></a>
#### `public.fn_grant_or_extend_owner_addon`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 6053–6186)
- **Parameters:** `p_owner_id uuid, p_addon_code character varying, p_validity_days integer, p_monthly_credits bigint DEFAULT 10000, p_source character varying DEFAULT 'referral', p_paid_amount numeric DEFAULT 0.00, p_notes text DEFAULT NULL`
- **Return Type:** `TABLE(addon_id uuid, expires_at timestamp without time zone, monthly_credit_cap bigint)`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Grants a new add-on entitlement (or extends an existing active add-on's expiry & monthly credit cap) and reconciles `owner_features` atomically.
- **Execution Logic:**
  - Validates `p_validity_days > 0`, `p_monthly_credits > 0`, and that `p_addon_code` is active in `system_features`.
  - Locks the latest `'active'` row in `owner_addons` for `(p_owner_id, p_addon_code)` via `FOR UPDATE`.
  - If an active row exists, extends `expires_at` from `GREATEST(existing.expires_at, now) + validity_days`, preserves `GREATEST(existing_cap, p_monthly_credits)` if unexpired, and accumulates `validity_days`, `paid_amount`, and `notes`; otherwise inserts a new `'active'` `owner_addons` row.
  - Locks and reconciles `owner_features` (`FOR UPDATE`), preserving higher-precedence `'plan'`/`'addon'` sources and never overwriting a perpetual (`expires_at IS NULL`) plan feature with a shorter expiry.
  - Returns `(addon_id, expires_at, monthly_credit_cap)`.
- **Tables Read:** `public.system_features`, `public.owner_addons`, `public.owner_features`
- **Tables Modified:** `public.owner_addons`, `public.owner_features`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Used for both referral rewards (`p_source = 'referral'`) and add-on renewals.

### 4.3 Customer App Identity & Location Tracking (4 Functions)

<a id="fn-fn-auto-link-mob-customer"></a>
#### `public.fn_auto_link_mob_customer`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3427–3466)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Trigger function that automatically links a newly created/updated finance-company `customers` row to an existing Customer Mobile App account (`customer_accounts`) whenever they share the same Aadhaar ID.
- **Execution Logic:**
  - Returns `NEW` immediately if `NEW.aadhar_id IS NULL`, `NEW.finance_id IS NULL`, or a `mob_customers` row already exists for `customer_id = NEW.id`.
  - Looks up an existing `mob_customers.customer_account_id` by joining `mob_customers mc` with `customers c` where `c.aadhar_id = NEW.aadhar_id LIMIT 1`.
  - If a matching mobile account is found, checks whether that `customer_account_id` already has an `is_primary_link = true` row.
  - Inserts `(v_customer_account_id, NEW.id, NEW.finance_id, NEW.aadhar_id, NOT v_has_primary)` into `mob_customers` using `ON CONFLICT (customer_id) DO NOTHING`.
- **Tables Read:** `public.mob_customers`, `public.customers`
- **Tables Modified:** `public.mob_customers`
- **Related Triggers:** `trg_customers_auto_link` (`customers`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** **Critical for Multi-Finance Customer App Sync:** When a customer with an existing mobile app account takes a second loan from another finance company using the same `aadhar_id`, the new `customers` row automatically appears in their app portfolio without manual re-linking. Does not link by phone alone—phone-based initial linking must still be handled in the OTP onboarding service.

<a id="fn-fn-calculate-distance-km"></a>
#### `public.fn_calculate_distance_km`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3469–3499)
- **Parameters:** `lat1 numeric, lng1 numeric, lat2 numeric, lng2 numeric`
- **Return Type:** `numeric`
- **Language & Attributes:** `plpgsql` | IMMUTABLE
- **Purpose:** Pure Haversine geodesic distance calculator returning kilometers (rounded to 2 decimal places) between two WGS84 latitude/longitude pairs.
- **Execution Logic:**
  - Returns `0.00` immediately if any of `lat1`, `lng1`, `lat2`, `lng2` is `NULL`.
  - Converts latitude and longitude deltas to radians and evaluates `a = sin²(dlat/2) + cos(lat1)*cos(lat2)*sin²(dlng/2)`.
  - Clamps `a` to `[0.0, 1.0]` to prevent floating-point `SQRT`/`ATAN2` domain errors on antipodal points.
  - Computes `c = 2 * ATAN2(SQRT(v_clamped), SQRT(1 - v_clamped))` and multiplies by Earth radius `6371.0` km, rounded to 2 decimal places.
- **Tables Read:** None
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `IMMUTABLE`. Returns `0.00` (not `NULL`) when coordinates are missing.

<a id="fn-fn-get-customer-risk-score"></a>
#### `public.fn_get_customer_risk_score`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3797–3832)
- **Parameters:** `p_customer_id uuid`
- **Return Type:** `integer`
- **Language & Attributes:** `plpgsql` | STABLE
- **Purpose:** Computes a normalized 0–100 behavioral & geographic risk score for a customer based on live distance from home, overdue days, and broken Promise-to-Pay count.
- **Execution Logic:**
  - Reads `distance_from_home` (km) from `customer_live_locations` (default `0.00`).
  - Computes max overdue days `CURRENT_DATE - l.due_date` from `loans` where `due_date < CURRENT_DATE` and `due_amount > 0`.
  - Sums `broken_count` across `promise_to_pay` for `p_customer_id`.
  - Weights components: Distance = `LEAST(40, ROUND((dist / 50.0) * 40))`; Overdue = `LEAST(40, ROUND((overdue_days / 90.0) * 40))`; Broken PTPs = `LEAST(20, broken_ptp * 10)`.
  - Clamps total to `[0, 100]` and returns `INTEGER`.
- **Tables Read:** `public.customer_live_locations`, `public.loans`, `public.promise_to_pay`
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `STABLE`. Note that `fn_record_customer_live_location` calls this function BEFORE upserting the new ping's `distance_from_home`, so `risk_score` reflects the prior ping's distance until the subsequent ping (while `risk_level` uses the new ping's `v_dist` immediately).

<a id="fn-fn-record-customer-live-location"></a>
#### `public.fn_record_customer_live_location`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4688–4759)
- **Parameters:** `p_customer_id uuid, p_latitude numeric, p_longitude numeric, p_speed numeric DEFAULT NULL::numeric, p_heading numeric DEFAULT NULL::numeric, p_accuracy numeric DEFAULT NULL::numeric, p_altitude numeric DEFAULT NULL::numeric, p_battery_level integer DEFAULT NULL::integer, p_device_id character varying DEFAULT NULL::character varying, p_device_model character varying DEFAULT NULL::character varying`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Core Pillar #2 Customer Location Tracking ingestion function: computes distance from customer's registered home coordinates, assigns geofence risk level, recalculates risk score, and upserts the latest ping into `customer_live_locations`.
- **Execution Logic:**
  - Reads `home_latitude` and `home_longitude` from `customers` for `p_customer_id`.
  - If home coordinates are present, calculates `v_dist := fn_calculate_distance_km(home_lat, home_lng, p_latitude, p_longitude)` and sets `v_is_home := (v_dist <= 0.20)` (200-meter home geofence).
  - Classifies `v_risk_level`: `> 50.0 km` -> `'critical'`; `> 25.0 km` -> `'high'`; `> 10.0 km` -> `'warning'`; otherwise `'safe'`.
  - Calls `fn_get_customer_risk_score(p_customer_id)` to compute `v_risk_score`.
  - Upserts `(customer_id)` into `customer_live_locations` setting `is_online = true`, `last_ping_at = CURRENT_TIMESTAMP`, `updated_at = CURRENT_TIMESTAMP`, preserving `device_id`/`device_model` if omitted.
  - Returns JSONB `{status: 'success', customer_id, distance_from_home_km, is_home, risk_level, risk_score, timestamp}`.
- **Tables Read:** `public.customers`, `public.customer_live_locations`, `public.loans`, `public.promise_to_pay`
- **Tables Modified:** `public.customer_live_locations`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_calculate_distance_km()`, `public.fn_get_customer_risk_score()`
- **Edge Cases & Error Handling:** **Customer App Note:** A single mobile account (`customer_account_id`) may be linked via `mob_customers` to multiple `customers.id` rows across different finance companies. The Customer App location ingestion endpoint must fan out calls to `fn_record_customer_live_location` for each active linked `customer_id` whose finance company has the `location_tracking` feature enabled. Note also `fn_get_customer_risk_score` reads `distance_from_home` before the upsert writes the new distance.

### 4.4 Loans, EMI Allocation & Payment Processing (14 Functions)

<a id="fn-fn-clamped-installment-date"></a>
#### `public.fn_clamped_installment_date`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3635–3661)
- **Parameters:** `p_first_due date, p_offset_months integer`
- **Return Type:** `date`
- **Language & Attributes:** `plpgsql` | IMMUTABLE, PARALLEL SAFE, STRICT
- **Purpose:** Computes the exact calendar due date `p_offset_months` after `p_first_due`, clamping day-of-month to valid month-end days (e.g., Jan 31 + 1 month -> Feb 28/29).
- **Execution Logic:**
  - Extracts `v_start_day` from `p_first_due` and calculates target `(v_year, v_month)` using integer month arithmetic (`(year * 12 + month - 1) + p_offset_months`).
  - Determines `v_days_in_month` with full Gregorian leap-year logic (`% 4 = 0 AND % 100 <> 0 OR % 400 = 0`).
  - Returns `make_date(v_year, v_month, LEAST(v_start_day, v_days_in_month))`.
- **Tables Read:** None
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `IMMUTABLE PARALLEL SAFE STRICT` (returns `NULL` if any input is `NULL`). Used by `fn_process_customer_payment` and `fn_calculate_loan_ledger_summary` to keep EMI schedules deterministic.

<a id="fn-fn-get-loan-installment-parts"></a>
#### `public.fn_get_loan_installment_parts`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3835–3927)
- **Parameters:** `p_finance_id uuid, p_customer_id uuid, p_ref_due_date date DEFAULT NULL::date`
- **Return Type:** `TABLE(loan_id uuid, due_amount numeric, principal_part numeric, interest_part numeric, anchor_date date, due_month integer)`
- **Language & Attributes:** `plpgsql` | STABLE
- **Purpose:** Resolves the authoritative contractual EMI installment amount, principal component, interest component, schedule anchor date, and tenure (`due_month`) for a customer's loan.
- **Execution Logic:**
  - Selects the best matching row from `public.loans` for `(p_finance_id, p_customer_id)`, preferring a loan whose `[anchor_month, anchor_month + due_month]` window contains `p_ref_due_date`, falling back to latest `COALESCE(due_date, hp_date)` then `id DESC`.
  - If no loan is found, returns a zeroed single-row tuple `(NULL, 0.00, 0.00, 0.00, NULL, 0)`.
  - Resolves `due_amount`: uses `l.due_amount` if `> 0`; else `COALESCE(NULLIF(net_payable,0), hp_amount) / due_month`; else `principle_part + interest_part`.
  - Resolves `interest_part`: uses `l.interest_part` if `> 0`; else `(hp_amount * interest_rate) / 100.0`; else `due_amount - principle_part`.
  - Clamps `interest_part` to `[0, due_amount]` and sets `principal_part = GREATEST(0, due_amount - interest_part)`.
- **Tables Read:** `public.loans`
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `STABLE`. Central single source of truth used by `fn_process_customer_payment`, `fn_trg_payments_pi_sync`, `fn_trg_sub_due_pi_sync`, and `fn_trg_sub_due_parent_status_sync`.

<a id="fn-fn-loan-anchor-due-day"></a>
#### `public.fn_loan_anchor_due_day`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3930–3936)
- **Parameters:** `p_due_date date, p_hp_date date`
- **Return Type:** `integer`
- **Language & Attributes:** `sql` | IMMUTABLE, PARALLEL SAFE
- **Purpose:** Returns the day-of-month (`1..31`) of a loan's billing anchor date `COALESCE(p_due_date, p_hp_date)`.
- **Execution Logic:**
  - Single-expression SQL function executing `SELECT EXTRACT(DAY FROM COALESCE(p_due_date, p_hp_date))::INT`.
- **Tables Read:** None
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `IMMUTABLE PARALLEL SAFE` so it powers the functional index `idx_loans_anchor_due_day` used by `fn_refresh_daily_overdue_leads`.

<a id="fn-fn-process-customer-payment"></a>
#### `public.fn_process_customer_payment`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4098–4652)
- **Parameters:** `p_finance_id uuid, p_customer_id uuid, p_payment_date date, p_amount numeric, p_principal_amount numeric DEFAULT NULL::numeric, p_interest_amount numeric DEFAULT NULL::numeric, p_due_date date DEFAULT NULL::date, p_due_amount_override numeric DEFAULT NULL::numeric, p_bill_number character varying DEFAULT NULL::character varying, p_penalty numeric DEFAULT 0.00, p_collected_by character varying DEFAULT NULL::character varying, p_collected_by_id uuid DEFAULT NULL::uuid, p_payment_mode character varying DEFAULT 'cash'::character varying, p_payment_mode_1 character varying DEFAULT NULL::character varying, p_payment_mode_1_amount numeric DEFAULT 0.00, p_hand_loan numeric DEFAULT 0.00, p_hand_loan_remark text DEFAULT NULL::text, p_remarks text DEFAULT NULL::text`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Core atomic EMI payment engine that allocates a customer payment in strict chronological FIFO order across open/partial dues (`sub_due`), the current installment (`payments`), and multi-month advance installments (`payments`), enforcing interest-first Principal/Interest splits and mixed payment modes.
- **Execution Logic:**
  - Step 1 — Tenant & Customer Lock: locks `customers` row (`id = p_customer_id AND finance_id = p_finance_id FOR UPDATE`); raises `SQLSTATE P0002` if not found or unauthorized.
  - Step 2 — Input Sanitization: rounds `p_amount`, `p_penalty`, `p_hand_loan` to 2 decimals (`>= 0`); rejects if all three are `<= 0` (`SQLSTATE 22023`). Defaults `payment_date` to current IST date (`Asia/Kolkata`).
  - Step 3 — Contractual EMI Resolution: calls `fn_get_loan_installment_parts(p_finance_id, p_customer_id, p_due_date)` (falling back to `p_due_amount_override` or `v_total_received`).
  - Step 4 — Split Payment Modes: normalizes `p_payment_mode` (`pay_mode_enum`, default `'cash'`) and optional secondary `p_payment_mode_1` + `p_payment_mode_1_amount`, initializing remaining buckets `v_mode1_rem` and `v_mode2_rem`.
  - Step 5 — Lock Active Payments: acquires `FOR UPDATE` locks on all non-cancelled `payments` rows for the customer and computes open/partial dues count and the first open shortfall.
  - Step 6 — Manual P&I Override Policy: if `p_principal_amount` or `p_interest_amount` is supplied, validates non-negativity and exact sum `P + I = total_received` (`SQLSTATE 23514`); applies override ONLY when the payment affects `<= 1` installment (multi-installment payments always use automatic interest-first split).
  - Step 7 — FIFO Settlement of Existing Open/Partial Dues: loops through `payments` in `('pending', 'partial')` ordered by `due_date ASC NULLS FIRST, created_at ASC, id ASC`; inserts `sub_due` rows with interest-first P&I split (`fn_split_amount_interest_first`) and updates parent `payments.status` to `'paid'` or `'partial'`.
  - Step 8 — Next Schedule Date Calculation: determines `v_first_new_due` using `p_due_date` (if after `MAX(due_date)`), else `fn_clamped_installment_date(max_existing_due, 1)`, else `fn_clamped_installment_date(anchor_date, 1)`.
  - Step 9 — Current & Multi-Month Advance Installments: while `v_remaining > 0`, inserts one `payments` row per installment month (`fn_clamped_installment_date(v_first_new_due, step_idx)`), attaching `penalty` and `hand_loan` only to `step_idx = 0` and tagging subsequent rows `[Advance auto ...]`. If 100% of `p_amount` cleared old `sub_due` rows and `penalty > 0` or `hand_loan > 0`, attaches penalty/hand_loan to the last settled payment row (or creates a `0.00`-amount pending payment row for penalty-only entries).
  - Step 10 — Activity Feed & Return: inserts a summary entry into `recent_activity`, prunes older rows beyond the latest 50 per tenant, and returns a rich JSONB allocation breakdown (`total_received`, `total_principal_allocated`, `total_interest_allocated`, `sub_due_ids`, `payment_id`, `advance_ids`, `allocations`, etc.).
- **Tables Read:** `public.customers`, `public.loans`, `public.payments`, `public.sub_due`
- **Tables Modified:** `public.sub_due`, `public.payments`, `public.recent_activity`, (triggers also fire: P&I sync, parent status sync, Voice AI state reconciliation)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_get_loan_installment_parts()`, `public.fn_split_amount_interest_first()`, `public.fn_clamped_installment_date()`
- **Edge Cases & Error Handling:** **CRITICAL Customer App Integration Note:** `fn_process_customer_payment` does NOT accept a `p_mobile_app_payment_id` parameter! After calling `fn_process_customer_payment` with `p_payment_mode = 'mobile_app'` inside a verified payment webhook transaction, the Python backend MUST update `payments.mobile_app_payment_id` and `sub_due.mobile_app_payment_id` (using the returned `payment_id`, `advance_ids`, and `sub_due_ids`) within the SAME database transaction.

<a id="fn-fn-split-amount-interest-first"></a>
#### `public.fn_split_amount_interest_first`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4810–4846)
- **Parameters:** `p_amount numeric, p_due_amount numeric, p_due_interest numeric, p_already_paid_interest numeric DEFAULT 0.00`
- **Return Type:** `TABLE(principal_amount numeric, interest_amount numeric)`
- **Language & Attributes:** `plpgsql` | IMMUTABLE, PARALLEL SAFE
- **Purpose:** Pure deterministic calculator that splits any paid amount into `(principal_amount, interest_amount)` using an interest-first waterfall capped by remaining installment interest.
- **Execution Logic:**
  - Sanitizes negative/NULL inputs to `0.00` rounded to 2 decimal places. If `p_amount = 0` or `p_due_amount = 0`, returns `(v_amt, 0.00)`.
  - Caps per-installment interest at `v_int_cap = LEAST(v_due, GREATEST(0, p_due_interest))`.
  - Single-installment or partial top-up path (`v_amt <= v_due OR v_paid_int > 0`): computes remaining unpaid interest `v_rem_int = GREATEST(0, v_int_cap - v_paid_int)`, allocates `interest = LEAST(v_amt, v_rem_int)`, and allocates remainder to `principal`.
  - Multi-installment lump-sum path (`v_amt > v_due AND v_paid_int = 0`): computes `v_full_dues = FLOOR(v_amt / v_due)`, `v_rem_amt = v_amt - (v_full_dues * v_due)`, allocates `interest = LEAST(v_amt, (v_full_dues * v_int_cap) + LEAST(v_rem_amt, v_int_cap))`, and allocates remainder to `principal`.
- **Tables Read:** None
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `IMMUTABLE PARALLEL SAFE`. Guarantees `principal_amount + interest_amount = ROUND(p_amount, 2)` and both `>= 0.00`.

<a id="fn-fn-trg-enforce-single-primary-bank"></a>
#### `public.fn_trg_enforce_single_primary_bank`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5234–5246)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Ensures each finance company has at most one primary settlement bank account (`is_primary = true`) in `finance_bank_accounts`.
- **Execution Logic:**
  - When `NEW.is_primary = true`, clears `is_primary = false` on all other rows in `finance_bank_accounts` with the same `finance_id` and `id <> NEW.id`.
  - Returns `NEW`.
- **Tables Read:** None
- **Tables Modified:** `public.finance_bank_accounts`
- **Related Triggers:** `trg_enforce_single_primary_bank` (`finance_bank_accounts`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Direct Customer App EMI settlement targets the finance company's single `is_primary = true` active row in `finance_bank_accounts`.

<a id="fn-fn-trg-guard-loan-application"></a>
#### `public.fn_trg_guard_loan_application`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5361–5450)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Critical pre-loan integrity trigger on `loan_applications` enforcing strict approval-before-conversion rules, terminal-state immutability, automatic decision timestamps, and same-tenant reference checks.
- **Execution Logic:**
  - Strict Pre-Loan Conversion Rule: if `NEW.status <> 'approved'`, forbids setting `assigned_hplno`, `converted_customer_id`, or `converted_loan_id` (`SQLSTATE 23514`).
  - Terminal State Guard: on `UPDATE`, blocks any status change out of terminal states `('approved', 'rejected', 'cancelled')` (`SQLSTATE 23514`).
  - Decision Timestamps: automatically stamps `approved_at` and `decided_at` on transition to `'approved'`, and `decided_at` on transition to `'rejected'` (using `COALESCE` so explicit timestamps are preserved).
  - Tenant Isolation Verification (when `NEW.finance_id IS NOT NULL`): verifies `vehicle_detail_id`, `converted_customer_id`, `converted_loan_id`, `customer_address_id`, and `guardian_address_id` do not belong to any other `finance_id` across `vehicle_detail`, `customers`, `loans`, `finance_detail`, `address_history`, `deposit_ledgers`, `binding_loan_ledgers`, and other `loan_applications` rows (`SQLSTATE 23514`).
- **Tables Read:** `public.vehicle_detail`, `public.customers`, `public.loans`, `public.finance_detail`, `public.address_history`, `public.guardians`, `public.deposit_ledgers`, `public.binding_loan_ledgers`, `public.loan_applications`
- **Tables Modified:** `public.loan_applications (NEW.approved_at, NEW.decided_at)`
- **Related Triggers:** `trg_loan_applications_preloan_guard` (`loan_applications`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** **CRITICAL Customer App Rule:** Always create a fresh `addresses` row per `loan_applications` submission (never share an `addresses.id` already linked to another finance company). Never set `assigned_hplno`, `converted_customer_id`, or `converted_loan_id` until `status = 'approved'` AND customer T&C + OTP acceptance is verified.

<a id="fn-fn-trg-log-loan-app-stage"></a>
#### `public.fn_trg_log_loan_app_stage`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5531–5545)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Automatically logs every `loan_applications.status` transition into `loan_application_stage_history` so the Customer App can display a real-time Application Process timeline.
- **Execution Logic:**
  - Fires on `AFTER UPDATE OF status` when `OLD.status IS DISTINCT FROM NEW.status`.
  - Inserts `(loan_application_id = NEW.id, from_status = OLD.status, to_status = NEW.status, changed_by = NEW.assigned_to_user_id, remarks = NEW.rejection_reason, transitioned_at = CURRENT_TIMESTAMP)` into `loan_application_stage_history`.
- **Tables Read:** None
- **Tables Modified:** `public.loan_application_stage_history`
- **Related Triggers:** `trg_loan_app_stage_log` (`loan_applications`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** **Customer App Note:** Do NOT manually insert duplicate stage-history rows when updating `loan_applications.status`—the trigger handles it automatically. Note that initial `INSERT` (`draft`/`submitted`) does NOT fire this trigger (only `UPDATE OF status`), so if you want an initial `'submitted'` timeline entry, either insert the initial entry explicitly or transition `draft -> submitted`.

<a id="fn-fn-trg-payments-pi-sync"></a>
#### `public.fn_trg_payments_pi_sync`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5548–5620)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Database-enforced invariant trigger on `payments` guaranteeing `principal_amount >= 0`, `interest_amount >= 0`, and `principal_amount + interest_amount = amount` on every `INSERT` and `UPDATE`.
- **Execution Logic:**
  - If `COALESCE(NEW.amount, 0) = 0`, forces `principal_amount = 0.00` and `interest_amount = 0.00`.
  - Case A (one side given): if only `principal_amount` or only `interest_amount` is non-null, computes the complement as `amount - provided`.
  - Case B (both omitted on INSERT, or `amount` updated alone): calls `fn_get_loan_installment_parts` and `fn_split_amount_interest_first(v_amt, due_amount, interest_part, 0.00)` to auto-populate `principal_amount` and `interest_amount`.
  - Case C (both explicitly provided): rounds both to 2 decimals, raises `SQLSTATE 23514` if either is negative or if `ROUND(principal_amount + interest_amount, 2) <> v_amt`.
- **Tables Read:** `public.loans (via fn_get_loan_installment_parts)`
- **Tables Modified:** `public.payments (NEW.principal_amount, NEW.interest_amount)`
- **Related Triggers:** `trg_payments_pi_sync` (`payments`)
- **Function Dependencies:** `public.fn_get_loan_installment_parts()`, `public.fn_split_amount_interest_first()`
- **Edge Cases & Error Handling:** Developers MUST NOT pass mismatched `principal_amount + interest_amount != amount`; PostgreSQL rejects it with `SQLSTATE 23514`.

<a id="fn-fn-trg-sub-due-parent-status-sync"></a>
#### `public.fn_trg_sub_due_parent_status_sync`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5696–5767)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Automatically recomputes and synchronizes parent `payments.status` (`paid` / `partial` / `pending`) whenever any `sub_due` partial-settlement row is inserted, updated, moved, or deleted.
- **Execution Logic:**
  - Collects affected parent `payment_id`(s) (`NEW.payment_id`, `OLD.payment_id`, or both if `payment_id` changed on `UPDATE`).
  - For each non-cancelled parent `payments` row, sums `COALESCE(paid_amount, 0)` across all non-cancelled `sub_due` rows and adds `parent.amount` to obtain `v_total_paid`.
  - Calls `fn_get_loan_installment_parts` to get contractual `due_amount`.
  - Determines `v_new_status`: `'paid'` if `due_amount > 0 AND v_total_paid >= due_amount`; `'partial'` if `v_total_paid > 0`; else `'pending'`.
  - Updates `payments.status` only if distinct from `v_new_status`.
- **Tables Read:** `public.payments`, `public.sub_due`, `public.loans (via fn_get_loan_installment_parts)`
- **Tables Modified:** `public.payments`
- **Related Triggers:** `trg_sub_due_parent_status_sync` (`sub_due`)
- **Function Dependencies:** `public.fn_get_loan_installment_parts()`
- **Edge Cases & Error Handling:** Skips cancelled parent payments (`payment_status = 'cancelled'`). Prevents status drift when partial payments are added or cancelled.

<a id="fn-fn-trg-sub-due-pi-sync"></a>
#### `public.fn_trg_sub_due_pi_sync`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5770–5859)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Database-enforced invariant trigger on `sub_due` guaranteeing `principal_amount + interest_amount = paid_amount` while factoring in interest already collected on the parent `payments` row and sibling `sub_due` rows.
- **Execution Logic:**
  - If `paid_amount = 0.00`, sets both `principal_amount` and `interest_amount` to `0.00`.
  - If only one of `principal_amount` or `interest_amount` is given, derives the complement (`paid_amount - provided`).
  - If both are omitted on `INSERT` (or `paid_amount` changes alone on `UPDATE`), reads `parent.interest_amount` from `payments` plus sum of active sibling `sub_due.interest_amount`, resolves contractual EMI via `fn_get_loan_installment_parts`, and calls `fn_split_amount_interest_first(..., already_paid_interest = parent_int + sibling_int)`.
  - Validates non-negativity and `ROUND(principal_amount + interest_amount, 2) = v_paid_amt`; raises `SQLSTATE 23514` on violation.
- **Tables Read:** `public.payments`, `public.sub_due`, `public.loans (via fn_get_loan_installment_parts)`
- **Tables Modified:** `public.sub_due (NEW.principal_amount, NEW.interest_amount)`
- **Related Triggers:** `trg_sub_due_pi_sync` (`sub_due`)
- **Function Dependencies:** `public.fn_get_loan_installment_parts()`, `public.fn_split_amount_interest_first()`
- **Edge Cases & Error Handling:** Ensures a single installment never over-collects interest across multiple partial `sub_due` receipts.

<a id="fn-fn-trg-track-ptp-broken"></a>
#### `public.fn_trg_track_ptp_broken`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5873–5884)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Automatically increments `promise_to_pay.broken_count` by 1 whenever a PTP transitions into `'broken'` status.
- **Execution Logic:**
  - When `NEW.ptp_status = 'broken' AND OLD.ptp_status <> 'broken'`, sets `NEW.broken_count := OLD.broken_count + 1`.
  - Always stamps `NEW.updated_at := CURRENT_TIMESTAMP` and returns `NEW`.
- **Tables Read:** None
- **Tables Modified:** `public.promise_to_pay (NEW.broken_count, NEW.updated_at)`
- **Related Triggers:** `trg_track_ptp_broken` (`promise_to_pay`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Directly feeds `fn_get_customer_risk_score` (10 risk points per broken promise, capped at 20).

<a id="fn-fn-calculate-customer-due-summary"></a>
#### `public.fn_calculate_customer_due_summary`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 630–732)
- **Parameters:** `p_customer_id uuid, p_as_of_date date DEFAULT CURRENT_DATE`
- **Return Type:** `TABLE(finance_id uuid, loan_id uuid, loan_status loan_status_enum, primary_phone character varying, phone_e164 character varying, is_phone_dnc boolean, installment_amount numeric, total_installments integer, total_contractual_due numeric, total_paid numeric, total_balance_amount numeric, due_so_far integer, installments_covered integer, pending_emi_count integer, overdue_amount numeric, earliest_unpaid_due_date date, next_due_date date, days_overdue integer)`
- **Language & Attributes:** `plpgsql` | STABLE
- **Purpose:** Computes a customer-level rolled-up due summary (primary loan, phone E.164, DNC flag, contractual due, paid total, balance, pending EMIs, overdue amount, next due date, days overdue) by aggregating `fn_calculate_loan_ledger_summary`.
- **Execution Logic:**
  - Fail-Closed Role Guard: when invoked as `autofinex_voice_ro`, requires `app.current_finance_id` session setting and verifies the customer belongs to that tenant (`SQLSTATE 42501` on mismatch).
  - Defaults `v_eval_date` to current IST date (`Asia/Kolkata`).
  - Selects the customer's highest-priority phone from `contacts` (preferring `contact_type = 'customer'` and `type = 'mobile'`), normalizing to E.164 via `fn_normalize_indian_phone_e164`.
  - Calls `fn_calculate_loan_ledger_summary(v_cust.finance_id, p_customer_id, NULL, v_eval_date)` and rolls up sums/mins/maxes across loans, picking the highest-overdue loan as `primary_loan_id`.
  - Returns a zeroed tuple if the customer has no loans; otherwise returns the rolled-up 18-column summary.
- **Tables Read:** `public.customers`, `public.contacts`, (via fn_calculate_loan_ledger_summary: loans, payments, sub_due, penalties)
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_normalize_indian_phone_e164()`, `public.fn_calculate_loan_ledger_summary()`
- **Edge Cases & Error Handling:** Marked `STABLE`. **Customer App Tip:** Ideal read function for populating a customer's cross-loan EMI summary card per `customer_id`.

<a id="fn-fn-calculate-loan-ledger-summary"></a>
#### `public.fn_calculate_loan_ledger_summary`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 735–995)
- **Parameters:** `p_finance_id uuid, p_customer_id uuid DEFAULT NULL::uuid, p_loan_id uuid DEFAULT NULL::uuid, p_as_of_date date DEFAULT NULL::date`
- **Return Type:** `TABLE(finance_id uuid, customer_id uuid, loan_id uuid, hplno bigint, loan_status loan_status_enum, anchor_date date, installment_amount numeric, total_installments integer, total_contractual_due numeric, valid_emi_paid numeric, total_penalty_paid numeric, total_amount_paid numeric, matured_installments integer, installments_covered integer, partial_shortfall_amount numeric, pending_emi_count integer, current_overdue_emi_amount numeric, remaining_scheduled_emi_amount numeric, outstanding_principal numeric, outstanding_interest numeric, outstanding_penalty_amount numeric, total_outstanding_loan_balance numeric, remaining_amount_payable numeric, earliest_unpaid_due_date date, next_emi_due_date date, days_overdue integer)`
- **Language & Attributes:** `plpgsql` | STABLE
- **Purpose:** Master financial ledger computation engine (26 columns per loan) calculating contractual schedule, matured EMIs, installments covered, partial shortfall, overdue EMI amount, principal/interest/penalty breakdown, earliest unpaid due date, next EMI date, and days overdue.
- **Execution Logic:**
  - Enforces `autofinex_voice_ro` session tenant check (`app.current_finance_id = p_finance_id`, `SQLSTATE 42501`).
  - Evaluates dates in IST (`Asia/Kolkata`) via `eval_ctx`.
  - `base_loans` CTE: loads matching loans joined with `customers`, resolves `anchor_date = COALESCE(due_date, hp_date)` and `inst_amt`, and ranks loans per customer (`loan_rank = 1` for latest loan so customer-scoped `payments`/`sub_due` are never double-counted).
  - `pay_agg` CTE: aggregates non-cancelled `payments.amount`, `payments.principal_amount`, `sub_due.paid_amount`, `sub_due.principal_amount`, and `payments.penalty` on `loan_rank = 1`, plus unsettled rows in `penalties` (`settled_payment_id IS NULL`) per `loan_id`.
  - `sched` CTE: calculates `contractual_due` (`raw_net_payable` if `> 0`, else `total_installments * inst_amt`), `matured_cnt` via `generate_series(1, total_installments)` where `fn_clamped_installment_date(anchor_date, k) < today_ist`, and `pen_outstanding`.
  - `calc` & `final_calc` CTEs: zeros balances for closed statuses (`close`, `closed`, `completed`, `settled`), computes `covered_cnt = FLOOR(emi_paid / inst_amt)`, `overdue_emi_amt`, `partial_shortfall_amount`, `pending_emi_count = CEIL(overdue_emi_amt / inst_amt)`, `outstanding_principal`, `outstanding_interest`, `earliest_unpaid_due_date`, `next_emi_due_date`, and `days_overdue`.
- **Tables Read:** `public.customers`, `public.loans`, `public.payments`, `public.sub_due`, `public.penalties`
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_clamped_installment_date()`
- **Edge Cases & Error Handling:** Marked `STABLE`. **CRITICAL Customer App Function:** Use `fn_calculate_loan_ledger_summary` directly for the Customer App's *Due & History Tracking* screen (Total Due, Paid Amount, Remaining Balance, Next EMI Date, Overdue Penalty) instead of re-implementing amortization math in Python!

### 4.5 Tenant Document Numbering & HPL Allocation (6 Functions)

<a id="fn-fn-existing-max-doc-number"></a>
#### `public.fn_existing_max_doc_number`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3715–3794)
- **Parameters:** `p_finance_id uuid, p_doc_type character varying`
- **Return Type:** `integer`
- **Language & Attributes:** `plpgsql` | STABLE
- **Purpose:** Returns the highest existing sequential document number already stored in the tenant's target table for a given `p_doc_type`.
- **Execution Logic:**
  - Returns `0` if `p_finance_id IS NULL`.
  - Dispatches by `p_doc_type`: `'hplno'` (`customers.hplno`), `'deposit_ledger'` (`deposit_ledgers.deposit_no`), `'deposit_receipt'` (`deposit_receipts.receipt_no`), `'binding_loan_ledger'` (`binding_loan_ledgers.loan_no`), `'binding_loan_receipt'` (`binding_loan_receipts.receipt_no`), `'field_posting_batch'` (`field_posting_batches.posting_no`), `'hl_charge_batch'` (`hl_charge_batches.batch_no`).
  - For `'payment_bill'`, scans both `payments.bill_number` and `sub_due.bill_number`, extracting trailing 1–8 digit sequences while ignoring epoch-like `REL-`/`SETTLE-` 10+ digit timestamps.
  - For `'staff_code'`, extracts trailing 1–7 digit numbers from `users_details.staff_code`.
  - Raises `SQLSTATE 22023` for any unsupported `p_doc_type`.
- **Tables Read:** `public.customers`, `public.deposit_ledgers`, `public.deposit_receipts`, `public.binding_loan_ledgers`, `public.binding_loan_receipts`, `public.field_posting_batches`, `public.hl_charge_batches`, `public.payments`, `public.sub_due`, `public.users_details`
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `STABLE`. Raises `22023` on unknown `p_doc_type`.

<a id="fn-fn-next-tenant-doc-number"></a>
#### `public.fn_next_tenant_doc_number`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3939–3996)
- **Parameters:** `p_finance_id uuid, p_doc_type character varying, p_requested_no integer DEFAULT NULL::integer`
- **Return Type:** `integer`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Concurrency-safe per-tenant sequential document number allocator backed by `tenant_document_counters` with lazy first-time seeding.
- **Execution Logic:**
  - Rejects `NULL` `p_finance_id` with `SQLSTATE 23502`.
  - Locks `(p_finance_id, p_doc_type)` in `tenant_document_counters` via `SELECT ... FOR UPDATE`.
  - If the counter row does not exist yet, calls `fn_existing_max_doc_number()` to lazily seed the counter via `INSERT ... ON CONFLICT DO NOTHING`, then re-acquires the `FOR UPDATE` lock.
  - If `p_requested_no > 0` is supplied, advances `last_number` to `GREATEST(v_current_last, p_requested_no)` and returns `p_requested_no`.
  - Otherwise increments `last_number` by 1, updates `tenant_document_counters`, and returns the allocated integer.
- **Tables Read:** `public.tenant_document_counters`, (via fn_existing_max_doc_number on first seed)
- **Tables Modified:** `public.tenant_document_counters`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_existing_max_doc_number()`
- **Edge Cases & Error Handling:** Serializes concurrent allocations for the same `(finance_id, doc_type)` using row locking. Keep transactions short when calling it to avoid lock contention.

<a id="fn-fn-allocate-next-hplno"></a>
#### `public.fn_allocate_next_hplno`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3999–4095)
- **Parameters:** `p_finance_id uuid, p_requested_hplno integer DEFAULT NULL::integer, p_is_manual boolean DEFAULT false`
- **Return Type:** `integer`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Atomically allocates the next unique Hire-Purchase Loan number (`hplno`) for a finance company, supporting both auto-allocation (respecting `finance_settings.loan_range_from`) and manual gap-fill overrides.
- **Execution Logic:**
  - Rejects `NULL` `p_finance_id` with `SQLSTATE 23502`.
  - Upserts and locks the `(p_finance_id, 'hplno')` row in `tenant_document_counters` (`ON CONFLICT DO UPDATE SET updated_at = CURRENT_TIMESTAMP`) to eliminate first-insert race conditions.
  - Reads `MAX(hplno)` from `customers` (O(1) backward B-tree lookup) and `loan_range_from` from `finance_settings`, establishing `v_floor_last = GREATEST(counter, existing_max, range_from - 1)`.
  - Manual mode (`p_is_manual = true`): validates `p_requested_hplno >= 1` (`22023`), verifies uniqueness in `customers` (raising `23505` with `DETAIL = 'hplno_duplicate'` and `HINT = next_available`), advances counter if higher, and returns `p_requested_hplno`.
  - Auto mode (`p_is_manual = false`): accepts `p_requested_hplno` if strictly `> v_floor_last` and unused; otherwise increments from `v_floor_last + 1` until an unused `hplno` is found, updates `tenant_document_counters`, and returns the allocated number.
- **Tables Read:** `public.tenant_document_counters`, `public.customers`, `public.finance_settings`
- **Tables Modified:** `public.tenant_document_counters`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** **Customer App Conversion Rule:** Desktop/backend MUST call `fn_allocate_next_hplno(finance_id)` ONLY when converting an `'approved'` `loan_applications` row into a live `customers` + `loans` record—never during pre-approval submission.

<a id="fn-fn-set-tenant-doc-counter"></a>
#### `public.fn_set_tenant_doc_counter`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4762–4807)
- **Parameters:** `p_finance_id uuid, p_doc_type character varying, p_next_number integer`
- **Return Type:** `integer`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Safely sets or advances a tenant's next starting sequence number in `tenant_document_counters` without allowing rollback below already-issued numbers.
- **Execution Logic:**
  - Rejects `NULL` `p_finance_id` (`SQLSTATE 23502`) or `p_next_number < 1` (`SQLSTATE 22023`).
  - Computes `v_existing_max := fn_existing_max_doc_number(p_finance_id, p_doc_type)` and locks the existing `tenant_document_counters` row (`FOR UPDATE`).
  - Validates `p_next_number >= GREATEST(v_existing_max, v_current_last) + 1`; raises `SQLSTATE 22023` if an attempt is made to reuse or rewind past an issued number.
  - Upserts `last_number = p_next_number - 1` into `tenant_document_counters` and returns `p_next_number`.
- **Tables Read:** `public.tenant_document_counters`, (via fn_existing_max_doc_number)
- **Tables Modified:** `public.tenant_document_counters`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_existing_max_doc_number()`
- **Edge Cases & Error Handling:** Strictly monotonic forward-only counter update.

<a id="fn-fn-trg-assign-doc-number"></a>
#### `public.fn_trg_assign_doc_number`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4915–4939)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Shared `BEFORE INSERT` trigger function that auto-assigns sequential tenant document numbers for 6 ledger/receipt/batch tables via `fn_next_tenant_doc_number`.
- **Execution Logic:**
  - Dispatches on `TG_TABLE_NAME`:
  - - `deposit_ledgers` -> populates `NEW.deposit_no` (`'deposit_ledger'`)
  - - `deposit_receipts` -> populates `NEW.receipt_no` (`'deposit_receipt'`)
  - - `binding_loan_ledgers` -> populates `NEW.loan_no` (`'binding_loan_ledger'`)
  - - `binding_loan_receipts` -> populates `NEW.receipt_no` (`'binding_loan_receipt'`)
  - - `field_posting_batches` -> populates `NEW.posting_no` (`'field_posting_batch'`)
  - - `hl_charge_batches` -> populates `NEW.batch_no` (`'hl_charge_batch'`)
  - Raises an exception if attached to an unsupported table.
- **Tables Read:** `public.tenant_document_counters`
- **Tables Modified:** `public.tenant_document_counters`, `NEW row document number column`
- **Related Triggers:** `trg_binding_loan_ledgers_assign_doc_no` (`binding_loan_ledgers`), `trg_binding_loan_receipts_assign_doc_no` (`binding_loan_receipts`), `trg_deposit_ledgers_assign_doc_no` (`deposit_ledgers`), `trg_deposit_receipts_assign_doc_no` (`deposit_receipts`), `trg_field_posting_batches_assign_doc_no` (`field_posting_batches`), `trg_hl_charge_batches_assign_doc_no` (`hl_charge_batches`)
- **Function Dependencies:** `public.fn_next_tenant_doc_number()`
- **Edge Cases & Error Handling:** If the caller explicitly passes a positive document number, `fn_next_tenant_doc_number` preserves it and advances the counter to at least that value.

<a id="fn-get-next-hplno"></a>
#### `public.get_next_hplno`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5974–6000)
- **Parameters:** `p_finance_id uuid`
- **Return Type:** `integer`
- **Language & Attributes:** `sql` | STABLE
- **Purpose:** Read-only preview helper returning the next candidate HPL number for UI display without consuming or locking the counter.
- **Execution Logic:**
  - Computes `GREATEST(counter.last_number, MAX(customers.hplno), GREATEST(finance_settings.loan_range_from, 1) - 1) + 1`.
- **Tables Read:** `public.tenant_document_counters`, `public.customers`, `public.finance_settings`
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `STABLE` SQL function. Because it does not lock, two concurrent previews may see the same number—always call `fn_allocate_next_hplno()` when persisting a converted loan.

### 4.6 Tenant Isolation & Record Lifecycle Guards (3 Functions)

<a id="fn-fn-trg-enforce-senthur-tenant-guard"></a>
#### `public.fn_trg_enforce_senthur_tenant_guard`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4972–5231)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`).
- **Execution Logic:**
  - Branches on `TG_TABLE_NAME` and verifies every non-null reference belongs to `NEW.finance_id` (and same `customer_id`/`loan_id` where applicable):
  - - `deposit_ledgers` / `binding_loan_ledgers`: checks `address_id` is not already claimed by any other `finance_id` across `finance_detail`, `address_history` (customers/guardians), `deposit_ledgers`, `binding_loan_ledgers`, or `loan_applications`; checks `bank_account_id`, `payment_ledger_id`, `party_ledger_id`, `voucher_id` (plus `customer_id` on `binding_loan_ledgers`).
  - - `deposit_receipts` / `binding_loan_receipts`: verifies parent ledger, `payment_ledger_id`, and `voucher_id` belong to `NEW.finance_id`.
  - - `field_posting_items`: verifies `batch_id`, `customer_id`, `loan_id` (matches both customer and tenant), and optional `payment_id`, `ptp_id`, `seizing_id`.
  - - `hl_charge_batches`: verifies `payment_ledger_id` and `voucher_id`.
  - - `hl_charge_items`: verifies `batch_id`, `customer_id`, `loan_id`, and optional `released_posting_item_id` (matching tenant, customer, and loan).
  - - `bad_debt_records`: verifies `customer_id`, `loan_id`, `credit_ledger_id`, and `voucher_id`.
  - - `vehicle_custody_records`: verifies `customer_id`, `vehicle_id`, and optional `loan_id`.
  - Any cross-tenant or customer/loan mismatch raises `SQLSTATE 23514`.
- **Tables Read:** `public.finance_detail`, `public.address_history`, `public.customers`, `public.guardians`, `public.deposit_ledgers`, `public.binding_loan_ledgers`, `public.loan_applications`, `public.bank_accounts`, `public.acc_ledgers`, `public.acc_vouchers`, `public.field_posting_batches`, `public.loans`, `public.payments`, `public.promise_to_pay`, `public.seizing_vehicle`, `public.hl_charge_batches`, `public.field_posting_items`, `public.vehicle_detail`
- **Tables Modified:** None (read-only)
- **Related Triggers:** `trg_bad_debt_records_tenant_guard` (`bad_debt_records`), `trg_binding_loan_ledgers_tenant_guard` (`binding_loan_ledgers`), `trg_binding_loan_receipts_tenant_guard` (`binding_loan_receipts`), `trg_deposit_ledgers_tenant_guard` (`deposit_ledgers`), `trg_deposit_receipts_tenant_guard` (`deposit_receipts`), `trg_field_posting_items_tenant_guard` (`field_posting_items`), `trg_hl_charge_batches_tenant_guard` (`hl_charge_batches`), `trg_hl_charge_items_tenant_guard` (`hl_charge_items`), `trg_vehicle_custody_records_tenant_guard` (`vehicle_custody_records`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Raises `SQLSTATE 23514` on any cross-tenant pointer. Note that `address_id` reuse across different finance companies is strictly prohibited—create separate `addresses` rows per finance company when a customer applies to multiple lenders.

<a id="fn-fn-trg-guard-closed-record-mutation"></a>
#### `public.fn_trg_guard_closed_record_mutation`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5249–5358)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Immutability guard preventing post-closure edits on `deposit_ledgers`, `binding_loan_ledgers`, `bad_debt_records`, and `vehicle_custody_records`.
- **Execution Logic:**
  - For `deposit_ledgers` and `binding_loan_ledgers`: completely forbids any update once `OLD.status = 'cancelled'` (`SQLSTATE 23514`). When `OLD.status = 'closed'`, permits ONLY a status reopen (`'closed' -> 'active'`) if zero business columns are altered AND sum of active receipt principal (`deposit_receipts` / `binding_loan_receipts`) is strictly less than `OLD.principal_amount` (e.g., after reversing a receipt); rejects all other edits (`23514`).
  - For `bad_debt_records`: forbids any update when `OLD.status IN ('recovered', 'cancelled')` (`23514`).
  - For `vehicle_custody_records`: forbids any update when `OLD.status IN ('released', 'cancelled')` (`23514`).
- **Tables Read:** `public.deposit_receipts`, `public.binding_loan_receipts`
- **Tables Modified:** None (read-only)
- **Related Triggers:** `trg_bad_debt_records_closed_guard` (`bad_debt_records`), `trg_binding_loan_ledgers_closed_guard` (`binding_loan_ledgers`), `trg_deposit_ledgers_closed_guard` (`deposit_ledgers`), `trg_vehicle_custody_records_closed_guard` (`vehicle_custody_records`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Raises `SQLSTATE 23514` on illegal mutations.

<a id="fn-fn-trg-guard-posting-item-lifecycle"></a>
#### `public.fn_trg_guard_posting_item_lifecycle`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5453–5501)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Enforces state machine integrity on `field_posting_items` (`open` -> `released` / `cancelled`) and prevents double-release or reopening while referenced by active HL charge items.
- **Execution Logic:**
  - On `UPDATE` from `OLD.result_status = 'released'`: blocks double release (`OLD.released_at IS NOT NULL`); allows rollback `'released' -> 'open'` ONLY if zero business fields change and no non-cancelled `hl_charge_items` references `OLD.id`, clearing `NEW.released_at := NULL`; rejects all other transitions (`SQLSTATE 23514`).
  - Blocks reopening any `'cancelled'` posting item (`SQLSTATE 23514`).
  - Auto-stamps `NEW.released_at := CURRENT_TIMESTAMP` when transitioning into `'released'` with `released_at IS NULL`.
- **Tables Read:** `public.hl_charge_items`
- **Tables Modified:** `public.field_posting_items (NEW.released_at)`
- **Related Triggers:** `trg_field_posting_items_lifecycle_guard` (`field_posting_items`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Raises `SQLSTATE 23514` on illegal lifecycle transitions.

### 4.7 RBAC & Security Guard Triggers (7 Functions)

<a id="fn-fn-trg-ai-sync-and-tenant-guard"></a>
#### `public.fn_trg_ai_sync_and_tenant_guard`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4849–4912)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default), SET search_path = 'pg_catalog', 'public'
- **Purpose:** Trigger on `agent_invitations` that keeps legacy `assigned_role` enum and RBAC `assigned_role_id` synchronized, blocks inviting `'owner'` roles, and enforces tenant isolation on custom roles.
- **Execution Logic:**
  - Legacy write path (`INSERT` with `assigned_role_id IS NULL`, or `UPDATE` modifying `assigned_role` only): defaults to `'agent'`, blocks `'owner'` (`SQLSTATE 23514`), looks up matching system role in `public.roles` (`23503` if missing), and populates `NEW.assigned_role_id`.
  - RBAC write path (`assigned_role_id` provided): verifies role exists in `public.roles` (`23503`), blocks `slug = 'owner'` (`23514`), blocks cross-tenant roles where `role.finance_id IS NOT NULL AND role.finance_id <> NEW.finance_id` (`23514`), and synchronizes `NEW.assigned_role` to the system role slug or `'agent'` for custom roles.
- **Tables Read:** `public.roles`
- **Tables Modified:** `public.agent_invitations (NEW row)`
- **Related Triggers:** `trg_ai_sync_and_tenant_guard` (`agent_invitations`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Uses `SET search_path TO 'pg_catalog', 'public'`. Raises `23514` (check violation) or `23503` (FK violation).

<a id="fn-fn-trg-block-rbac-truncate"></a>
#### `public.fn_trg_block_rbac_truncate`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4942–4951)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default), SET search_path = 'pg_catalog', 'public'
- **Purpose:** Statement-level safety trigger blocking `TRUNCATE` on core RBAC tables (`roles`, `permissions`, `role_permissions`).
- **Execution Logic:**
  - Unconditionally raises `EXCEPTION 'TRUNCATE is forbidden on RBAC table %.%' USING ERRCODE = '42501'`.
- **Tables Read:** None
- **Tables Modified:** None (read-only)
- **Related Triggers:** `trg_block_permissions_truncate` (`permissions`), `trg_block_role_permissions_truncate` (`role_permissions`), `trg_block_roles_truncate` (`roles`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Protects seeded system roles and permission catalog from accidental mass truncation.

<a id="fn-fn-trg-bump-role-perm-version"></a>
#### `public.fn_trg_bump_role_perm_version`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4954–4969)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default), SET search_path = 'pg_catalog', 'public'
- **Purpose:** Increments `roles.permissions_version` and updates `roles.updated_at` whenever a `role_permissions` mapping is inserted, updated, or deleted.
- **Execution Logic:**
  - Resolves `v_role_id` from `OLD.role_id` on `DELETE` or `NEW.role_id` on `INSERT`/`UPDATE`.
  - Executes `UPDATE public.roles SET permissions_version = permissions_version + 1, updated_at = CURRENT_TIMESTAMP WHERE id = v_role_id`.
  - Returns `NULL` (standard for `AFTER` triggers).
- **Tables Read:** None
- **Tables Modified:** `public.roles`
- **Related Triggers:** `trg_bump_role_perm_version` (`role_permissions`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Enables immediate JWT/permission-cache invalidation whenever role permissions change.

<a id="fn-fn-trg-protect-owner-role-permissions"></a>
#### `public.fn_trg_protect_owner_role_permissions`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5623–5646)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default), SET search_path = 'pg_catalog', 'public'
- **Purpose:** Prevents deleting or altering permissions attached to the locked system owner role (`00000000-0000-4000-8000-000000000001`).
- **Execution Logic:**
  - On `DELETE`: raises `SQLSTATE 42501` if `OLD.role_id = '00000000-0000-4000-8000-000000000001'`.
  - On `UPDATE`: raises `SQLSTATE 42501` if `OLD.role_id` is the locked system owner role and `role_id` or `permission_code` changes.
- **Tables Read:** None
- **Tables Modified:** None (read-only)
- **Related Triggers:** `trg_protect_owner_role_permissions` (`role_permissions`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Uses `SET search_path TO 'pg_catalog', 'public'`.

<a id="fn-fn-trg-protect-system-roles"></a>
#### `public.fn_trg_protect_system_roles`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5649–5681)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default), SET search_path = 'pg_catalog', 'public'
- **Purpose:** Protects system roles (`is_system_role = true`) in `public.roles` from deletion, deactivation, slug mutation, or ownership changes.
- **Execution Logic:**
  - On `DELETE`: raises `SQLSTATE 42501` if `OLD.is_system_role = true`.
  - On `UPDATE`: forbids altering `is_system_role` or `finance_id` on any role (`42501`), and for system roles also forbids changing `slug` or setting `is_active <> true` (`42501`).
- **Tables Read:** None
- **Tables Modified:** None (read-only)
- **Related Triggers:** `trg_protect_system_roles` (`roles`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Allows updating `permissions_version`, `description`, or `updated_at` on system roles.

<a id="fn-fn-trg-rbac-touch-updated-at"></a>
#### `public.fn_trg_rbac_touch_updated_at`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5684–5693)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default), SET search_path = 'pg_catalog', 'public'
- **Purpose:** Sets `NEW.updated_at := CURRENT_TIMESTAMP` on `roles` and `permissions` updates with hardened `search_path`.
- **Execution Logic:**
  - Assigns `NEW.updated_at := CURRENT_TIMESTAMP` and returns `NEW`.
- **Tables Read:** None
- **Tables Modified:** NEW.updated_at on roles / permissions
- **Related Triggers:** `trg_permissions_touch_updated_at` (`permissions`), `trg_roles_touch_updated_at` (`roles`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Uses `SET search_path TO 'pg_catalog', 'public'`.

<a id="fn-fn-trg-uac-sync-and-tenant-guard"></a>
#### `public.fn_trg_uac_sync_and_tenant_guard`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5887–5942)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default), SET search_path = 'pg_catalog', 'public'
- **Purpose:** Synchronizes legacy `user_allowed_companies.role` enum with `role_id` and blocks assigning custom roles belonging to another finance company.
- **Execution Logic:**
  - Legacy write path (`role_id IS NULL` on `INSERT`, or `role` changed without `role_id` changing on `UPDATE`): defaults `role` to `'agent'`, resolves system role ID from `public.roles` (`SQLSTATE 23503` if missing), and sets `NEW.role_id`.
  - RBAC write path: verifies `NEW.role_id` exists in `public.roles` (`23503`), blocks cross-tenant custom roles (`role.finance_id IS NOT NULL AND role.finance_id <> NEW.finance_id`, `SQLSTATE 23514`), and mirrors system role slug into `NEW.role` (or `'agent'` for custom roles).
- **Tables Read:** `public.roles`
- **Tables Modified:** `public.user_allowed_companies (NEW.role, NEW.role_id)`
- **Related Triggers:** `trg_uac_sync_and_tenant_guard` (`user_allowed_companies`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Uses `SET search_path TO 'pg_catalog', 'public'`.

### 4.8 Field Operations, Staff & Payroll (7 Functions)

<a id="fn-fn-assign-bulk-customers-to-agent"></a>
#### `public.fn_assign_bulk_customers_to_agent`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3349–3375)
- **Parameters:** `p_finance_id uuid, p_customer_ids uuid[], p_agent_id uuid, p_assigned_by uuid DEFAULT NULL::uuid, p_priority assignment_priority_enum DEFAULT 'medium'::assignment_priority_enum, p_notes text DEFAULT NULL::text`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Assigns an array of customers to a collection agent in a single transaction by delegating each customer to `fn_assign_customer_to_agent`.
- **Execution Logic:**
  - Iterates over `p_customer_ids` with `FOREACH`.
  - Calls `fn_assign_customer_to_agent(p_finance_id, v_cust_id, p_agent_id, p_assigned_by, p_priority, p_notes)` for every customer ID.
  - Tracks total count and processed UUID array, returning a JSONB summary object (`status`, `assigned_count`, `customer_ids`, `agent_id`, `timestamp`).
- **Tables Read:** `public.loans`
- **Tables Modified:** `public.customer_agent_assignments`, `public.assignment_history (via trigger)`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_assign_customer_to_agent()`
- **Edge Cases & Error Handling:** All-or-nothing within the caller's transaction; if any single customer violates FK constraints, the entire batch rolls back.

<a id="fn-fn-assign-customer-to-agent"></a>
#### `public.fn_assign_customer_to_agent`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3378–3424)
- **Parameters:** `p_finance_id uuid, p_customer_id uuid, p_agent_id uuid, p_assigned_by uuid DEFAULT NULL::uuid, p_priority assignment_priority_enum DEFAULT 'medium'::assignment_priority_enum, p_notes text DEFAULT NULL::text, p_loan_id uuid DEFAULT NULL::uuid`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Reassigns any open agent assignment for a customer and creates a fresh `'pending'` assignment row for the target field agent.
- **Execution Logic:**
  - If `p_loan_id` is `NULL`, selects the latest loan (`ORDER BY id DESC LIMIT 1`) for `p_customer_id` to capture `due_amount`; otherwise reads `due_amount` from the specified loan.
  - Updates any existing `customer_agent_assignments` rows for `p_customer_id` in status `('pending', 'visited')` to `status = 'reassigned'` and sets `unassigned_at = CURRENT_TIMESTAMP`.
  - Inserts a new `'pending'` row into `customer_agent_assignments` with `due_amount`, `priority`, `notes`, and `assigned_at = CURRENT_TIMESTAMP` (which also fires `trg_assignment_history_log`).
  - Returns JSONB metadata including `assignment_id`, `customer_id`, `agent_id`, `due_amount`, `priority`, and `assigned_at`.
- **Tables Read:** `public.loans`
- **Tables Modified:** `public.customer_agent_assignments`, `public.assignment_history (via trigger)`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Uses `COALESCE(due_amount, 0.00)` when the customer has no loans yet. Fires `trg_assignment_history_log` on both the reassignment UPDATE and new INSERT.

<a id="fn-fn-calculate-staff-monthly-payroll"></a>
#### `public.fn_calculate_staff_monthly_payroll`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3502–3632)
- **Parameters:** `p_finance_id uuid, p_user_id uuid, p_month character varying, p_working_days integer DEFAULT 30, p_present_days integer DEFAULT 30, p_bonus numeric DEFAULT 0.00, p_processed_by uuid DEFAULT NULL::uuid`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Calculates and upserts a draft monthly payroll record in `staff_payroll_records` combining base salary, attendance proration, payment collection commissions, daily allowances, bonuses, salary advances, cash variances, and PF/ESI deductions.
- **Execution Logic:**
  - Parses `p_month` (`YYYY-MM`) into month start and end dates.
  - Reads active salary structure from `staff_salary_structures`; if none is found, falls back to `users_details` (`basic_salary`, `daily_allowance`, `commission_percent`).
  - Aggregates `COUNT(id)` and `SUM(amount)` from `payments` where `collected_by_id = p_user_id` within the target month.
  - Computes `commission_earned = (collection_amount * comm_percent / 100) + (collection_count * incentive_per_collection)` and `allowance_amount = daily_allowance * p_present_days`.
  - Prorates `base_salary` by `p_present_days / p_working_days` (if `p_working_days > 0`) and adds commission, allowance, and `p_bonus` to form `gross_salary`.
  - Sums scheduled monthly advance deductions from `staff_salary_advances` (`status = 'disbursed'`, `remaining_balance > 0`) and positive `variance_amount` rows from `cash_variance_records` (`status = 'variance'`).
  - Computes `net_salary = GREATEST(0.00, gross_salary - (advance + variance + pf + esi))` and upserts into `staff_payroll_records` on `(finance_id, user_id, payroll_month)` with `payment_status = 'draft'`.
  - Returns a JSONB payroll breakdown including `payroll_id`.
- **Tables Read:** `public.staff_salary_structures`, `public.users_details`, `public.users`, `public.payments`, `public.staff_salary_advances`, `public.cash_variance_records`
- **Tables Modified:** `public.staff_payroll_records`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Overwrites draft values on conflict for `(finance_id, user_id, payroll_month)`—application layer should prevent recalculating already `'paid'` payroll months. Note that `payments` scan does not filter `payment_status <> 'cancelled'` in this function.

<a id="fn-fn-disburse-staff-salary"></a>
#### `public.fn_disburse_staff_salary`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 3664–3712)
- **Parameters:** `p_payroll_id uuid, p_disbursed_by uuid, p_payment_mode pay_mode_enum DEFAULT 'bank'::pay_mode_enum, p_transaction_ref character varying DEFAULT NULL::character varying, p_voucher_id uuid DEFAULT NULL::uuid`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Marks a staff payroll record as `'paid'` and deducts any scheduled salary advance recovery from open `staff_salary_advances` rows.
- **Execution Logic:**
  - Loads `user_id`, `finance_id`, `advance_deduction`, and `net_salary` from `staff_payroll_records`; returns `{status: 'error', message: 'Payroll record not found'}` if missing.
  - Updates `staff_payroll_records` to `payment_status = 'paid'`, `payment_date = CURRENT_DATE`, storing `payment_mode`, `transaction_ref`, `voucher_id`, and `processed_by`.
  - If `v_adv_deduct > 0`, reduces `remaining_balance` across open `'disbursed'` rows in `staff_salary_advances`, transitioning status to `'deducted'` once balance reaches `<= 0`.
  - Returns a JSONB confirmation payload.
- **Tables Read:** `public.staff_payroll_records`
- **Tables Modified:** `public.staff_payroll_records`, `public.staff_salary_advances`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** If a staff member has multiple active disbursed advances, `v_adv_deduct` is subtracted from every matching active advance row simultaneously—application code should maintain one active advance per staff member or reconcile carefully.

<a id="fn-fn-record-agent-live-location"></a>
#### `public.fn_record_agent_live_location`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 4655–4685)
- **Parameters:** `p_user_id uuid, p_latitude numeric, p_longitude numeric, p_speed numeric DEFAULT NULL::numeric, p_accuracy numeric DEFAULT NULL::numeric, p_device_id character varying DEFAULT NULL::character varying, p_device_model character varying DEFAULT NULL::character varying, p_battery_level integer DEFAULT NULL::integer, p_is_online boolean DEFAULT true`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Upserts a collection agent's latest GPS coordinates, speed, accuracy, battery level, device metadata, and online status into `agent_locations`.
- **Execution Logic:**
  - Executes `INSERT INTO agent_locations ... ON CONFLICT (user_id) DO UPDATE` preserving prior `device_id`/`device_model` via `COALESCE` when omitted.
  - Updates `last_updated_at = CURRENT_TIMESTAMP` and returns JSONB `{status: 'success', user_id, is_online, timestamp}`.
- **Tables Read:** None
- **Tables Modified:** `public.agent_locations`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Requires `p_user_id` to exist in `users` (FK constraint). Stores latest location only (1 row per `user_id`).

<a id="fn-fn-trg-log-assignment-history"></a>
#### `public.fn_trg_log_assignment_history`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5504–5528)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Automatically appends an audit row to `assignment_history` whenever a `customer_agent_assignments` row is inserted or changes `status` or `agent_id`.
- **Execution Logic:**
  - On `INSERT`, or on `UPDATE` where `OLD.status IS DISTINCT FROM NEW.status OR OLD.agent_id IS DISTINCT FROM NEW.agent_id`, inserts a snapshot row into `assignment_history` with `assignment_id`, `finance_id`, `user_id = NEW.agent_id`, `customer_id`, `status`, `notes`, `due_amount`, `changed_by = NEW.assigned_by`, and `changed_at = CURRENT_TIMESTAMP`.
- **Tables Read:** None
- **Tables Modified:** `public.assignment_history`
- **Related Triggers:** `trg_assignment_history_log` (`customer_agent_assignments`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Updates that only touch `notes` or `priority` without changing `status` or `agent_id` do not generate extra history rows.

<a id="fn-fn-unassign-customer"></a>
#### `public.fn_unassign_customer`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5945–5971)
- **Parameters:** `p_customer_id uuid, p_unassigned_by uuid DEFAULT NULL::uuid, p_reason text DEFAULT NULL::text`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Marks active (`'pending'` / `'visited'`) field-agent assignments for a customer as `'failed'` and appends an optional unassignment reason.
- **Execution Logic:**
  - Updates `customer_agent_assignments` rows for `p_customer_id` in `('pending', 'visited')` to `status = 'failed'`, `unassigned_at = CURRENT_TIMESTAMP`, appending `'Unassigned: ' || p_reason` to `notes` if provided.
  - Returns JSONB `{status: 'success', unassigned_count, customer_id, timestamp}`.
- **Tables Read:** None
- **Tables Modified:** `public.customer_agent_assignments`, `public.assignment_history (via trigger)`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** `p_unassigned_by` parameter is accepted for signature parity but is not written to the table inside the function body.

### 4.9 Accounting & GST Engine (3 Functions)

<a id="fn-fn-next-gst-doc-number"></a>
#### `public.fn_next_gst_doc_number`

- **Source File:** `Autofinex_account_schema.sql` (Lines 870–898)
- **Parameters:** `p_finance_id uuid, p_financial_year character varying, p_doc_type character varying`
- **Return Type:** `integer`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Atomically increments and returns the next sequential GST invoice/credit-note/debit-note number for a `(finance_id, financial_year, doc_type)` tuple.
- **Execution Logic:**
  - Executes `INSERT INTO public.gst_document_counters (..., last_number = 1) ON CONFLICT (finance_id, financial_year, doc_type) DO UPDATE SET last_number = last_number + 1, updated_at = CURRENT_TIMESTAMP RETURNING last_number`.
- **Tables Read:** `public.gst_document_counters`
- **Tables Modified:** `public.gst_document_counters`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Atomic single-statement upsert safe under high concurrency. Resets automatically for each new `financial_year` string (e.g., `'2026-2027'`).

<a id="fn-fn-trg-update-ledger-balance-after-insert"></a>
#### `public.fn_trg_update_ledger_balance_after_insert`

- **Source File:** `Autofinex_account_schema.sql` (Lines 901–929)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Automatically accumulates Debit (`period_dr`) and Credit (`period_cr`) totals in `acc_ledger_balances` immediately when a double-entry line is inserted into `acc_voucher_entries`.
- **Execution Logic:**
  - Reads `financial_year` from `acc_vouchers` for `NEW.voucher_id`.
  - If `v_fy IS NOT NULL`, splits `NEW.amount` into `v_dr` (`entry_type = 'Dr'`) or `v_cr` (`entry_type = 'Cr'`).
  - Upserts `(finance_id, ledger_id, financial_year)` in `acc_ledger_balances`, incrementing `period_dr` / `period_cr` (which automatically updates generated columns `closing_dr` and `closing_cr`).
- **Tables Read:** `public.acc_vouchers`
- **Tables Modified:** `public.acc_ledger_balances`
- **Related Triggers:** `trg_update_ledger_balance_after_insert` (`acc_voucher_entries`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** **Accounting Warning:** Only handles `INSERT`—there is NO `UPDATE` or `DELETE` rollback trigger on `acc_voucher_entries`. Always reverse accounting vouchers with a contra/reversal voucher rather than deleting/editing posted lines!

<a id="fn-fn-trg-voucher-entry-balance-check"></a>
#### `public.fn_trg_voucher_entry_balance_check`

- **Source File:** `Autofinex_account_schema.sql` (Lines 932–960)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Enforces double-entry balance (`|SUM(Dr) - SUM(Cr)| <= 0.01`) on `acc_voucher_entries` whenever the parent voucher is in `'Posted'` status.
- **Execution Logic:**
  - Reads `status` from `acc_vouchers` for `NEW.voucher_id`.
  - If `status = 'Posted'`, aggregates `SUM(Dr)` and `SUM(Cr)` across all `acc_voucher_entries` for `NEW.voucher_id`.
  - Raises an exception `'Voucher imbalance: Debit total (%) must equal Credit total (%)'` if `ABS(total_dr - total_cr) > 0.01`.
- **Tables Read:** `public.acc_vouchers`, `public.acc_voucher_entries`
- **Tables Modified:** None (read-only)
- **Related Triggers:** `trg_voucher_entry_balance_check` (`acc_voucher_entries`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Because this trigger fires per row (`AFTER INSERT OR UPDATE FOR EACH ROW`), multi-line vouchers MUST be inserted with `acc_vouchers.status = 'Draft'` first and transitioned to `'Posted'` only after all debit and credit lines are inserted!

### 4.10 AI & Voice Telecalling Engine (31 Functions)

<a id="fn-fn-check-voice-call-eligibility"></a>
#### `public.fn_check_voice_call_eligibility`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 998–1282)
- **Parameters:** `p_finance_id uuid, p_customer_id uuid, p_loan_id uuid DEFAULT NULL::uuid, p_now timestamp with time zone DEFAULT now()`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | STABLE
- **Purpose:** Pre-dial compliance & policy gatekeeper checking 7 sequential criteria (tenant context, active tenant/loan, live overdue balance, DNC/suppression lists, active in-flight call, tenant calling window, daily attempt cap & cooldown) before allowing an AI voice call.
- **Execution Logic:**
  - 0. Fail-closed tenant guard checking `app.current_finance_id` against `p_finance_id` (especially strict for `autofinex_voice_ro`).
  - 1. Validates customer exists under `p_finance_id`, `finance_detail.is_active = 1`, and optional `p_loan_id` belongs to the customer.
  - 2. Reads tenant policy overrides from `ai_settings.voice_config` (timezone default `'Asia/Kolkata'`, calling window default `09:00–18:00`, `max_attempts_per_day` clamped `1..10` default `2`, `attempt_cooldown_minutes` clamped `0..1440` default `120`).
  - 3. Calls `fn_calculate_customer_due_summary`; rejects `loan_closed`, `vehicle_seized`, `no_overdue_balance`, or `invalid_or_missing_phone`.
  - 4. Checks `contacts.is_dnc`, `ai_telecalling_leads.is_suppressed`, and active `voice_contact_suppressions` (`ai_voice_calls`/`all_automated`); rejects `contact_suppressed`.
  - 5. Checks in-flight calls (`call_status IN ('connecting','speaking')`, active lease lock, or recent `< 30 min` active row in `ai_telecalling_call_logs`); rejects `call_already_in_progress`.
  - 6. Enforces local-time calling window (`outside_calling_window`).
  - 7. Enforces daily attempt cap (`max_daily_attempts_reached`) and retry cooldown (`cooldown_active`), returning `next_eligible_at` and remaining seconds.
  - Returns `{eligible: true, reason_code: 'ok', ...}` with resolved model keys (`tts_model`, `stt_model`, `llm_model`) when all checks pass.
- **Tables Read:** `public.customers`, `public.finance_detail`, `public.loans`, `public.ai_settings`, `public.ai_telecalling_leads`, `public.voice_contact_suppressions`, `public.ai_telecalling_call_logs`, `pg_timezone_names`, (via fn_calculate_customer_due_summary)
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_calculate_customer_due_summary()`
- **Edge Cases & Error Handling:** Marked `STABLE`. Always returns structured JSONB with `eligible` boolean and machine-readable `reason_code` rather than throwing on policy rejections.

<a id="fn-fn-claim-due-voice-leads"></a>
#### `public.fn_claim_due_voice_leads`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 1285–1407)
- **Parameters:** `p_worker_id character varying, p_batch_size integer DEFAULT 10, p_lease_seconds integer DEFAULT 180, p_finance_id uuid DEFAULT NULL::uuid`
- **Return Type:** `SETOF ai_telecalling_leads`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Concurrency-safe distributed queue worker claim function (`FOR UPDATE SKIP LOCKED`) that leases a fair per-tenant batch of due AI voice telecalling leads.
- **Execution Logic:**
  - `tenant_limits` CTE: filters active finance companies holding `has_feature(owner_id, 'ai_voice_agent')`, loads per-tenant calling window (hard-clamped inside `08:00–19:00`), concurrency cap (`max_concurrent_calls`, default 3), daily call cap (default 100), daily per-customer cap (default 2), cooldown gap (default 180 min), and counts current active/daily calls.
  - `ranked_candidates` CTE: selects unsuppressed overdue leads with valid `phone_e164`, free lease, due schedule, no active `voice_contact_suppressions`, within daily/cooldown limits; ranks per tenant by `callback_requested DESC, priority DESC, due_ts ASC`.
  - `eligible` CTE: enforces per-tenant available concurrency slots (`tenant_rank <= avail_tenant_slots`), round-robin orders across tenants (`tenant_rank ASC`), and locks up to `p_batch_size` rows via `FOR UPDATE OF a SKIP LOCKED`.
  - Updates claimed leads to `call_status = 'connecting'`, `locked_by = p_worker_id`, `lock_expires_at = NOW() + p_lease_seconds`, increments `attempt_count` and IST-date-scoped `daily_attempt_count`, and returns `SETOF ai_telecalling_leads`.
- **Tables Read:** `public.finance_detail`, `public.ai_settings`, `public.ai_telecalling_leads`, `public.ai_telecalling_call_logs`, `public.voice_contact_suppressions`, `public.owner_features (via has_feature)`
- **Tables Modified:** `public.ai_telecalling_leads`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.has_feature()`
- **Edge Cases & Error Handling:** Enforces regulatory hard bounds (`08:00`–`19:00`) regardless of tenant config. Safe to run across multiple parallel voice worker replicas.

<a id="fn-fn-complete-voice-call"></a>
#### `public.fn_complete_voice_call`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 1410–1759)
- **Parameters:** `p_lead_id uuid, p_provider_call_id character varying, p_call_status lead_call_status_enum, p_duration_seconds integer, p_language_used character varying DEFAULT 'ta-IN'::character varying, p_sentiment ai_sentiment_enum DEFAULT 'neutral'::ai_sentiment_enum, p_identity_verified boolean DEFAULT false, p_transcript jsonb DEFAULT '[]'::jsonb, p_disposition character varying DEFAULT NULL::character varying, p_outcome_note text DEFAULT NULL::text, p_audio_url character varying DEFAULT NULL::character varying, p_summary_short character varying DEFAULT NULL::character varying, p_stated_reason character varying DEFAULT NULL::character varying, p_commitment_summary character varying DEFAULT NULL::character varying, p_observable_tone character varying DEFAULT 'calm'::character varying, p_stated_facts jsonb DEFAULT '{}'::jsonb, p_ai_inferences jsonb DEFAULT '{}'::jsonb, p_summary_tokens integer DEFAULT 0, p_rolling_summary text DEFAULT NULL::text, p_communication_style character varying DEFAULT NULL::character varying, p_preferred_call_time character varying DEFAULT NULL::character varying, p_language_confirmed boolean DEFAULT NULL::boolean, p_recent_interaction_digest character varying DEFAULT NULL::character varying, p_explicit_opt_out boolean DEFAULT false, p_opt_out_excerpt character varying DEFAULT NULL::character varying, p_promised_amount numeric DEFAULT NULL::numeric, p_promised_date date DEFAULT NULL::date, p_promised_time_text character varying DEFAULT NULL::character varying, p_callback_at timestamp with time zone DEFAULT NULL::timestamp with time zone, p_observation jsonb DEFAULT NULL::jsonb, p_config_version bigint DEFAULT NULL::bigint, p_policy_version integer DEFAULT NULL::integer, p_memory_tokens integer DEFAULT 0, p_prompt_tokens integer DEFAULT 0, p_completion_tokens integer DEFAULT 0, p_greeting_latency_ms integer DEFAULT NULL::integer, p_turn_latency_p50_ms integer DEFAULT NULL::integer, p_barge_in_count integer DEFAULT 0, p_call_lifecycle_status character varying DEFAULT NULL::character varying, p_answered boolean DEFAULT NULL::boolean, p_customer_spoke boolean DEFAULT NULL::boolean, p_recording_s3_key character varying DEFAULT NULL::character varying, p_recording_status character varying DEFAULT NULL::character varying, p_recording_duration_seconds integer DEFAULT NULL::integer, p_recording_size_bytes bigint DEFAULT NULL::bigint, p_error_detail text DEFAULT NULL::text, p_total_tokens integer DEFAULT NULL::integer, p_tts_characters integer DEFAULT 0, p_stt_seconds numeric DEFAULT 0.00, p_llm_model character varying DEFAULT NULL::character varying, p_tts_model character varying DEFAULT NULL::character varying, p_stt_model character varying DEFAULT NULL::character varying`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Idempotent end-of-call persistence orchestrator (52 parameters) that atomically saves the call log, Promise-to-Pay, callback schedule, Level-2 call summary, Level-3 rolling memory, DNC opt-out suppression, lead state update, and transactional outbox event.
- **Execution Logic:**
  - Locks `ai_telecalling_leads` (`FOR UPDATE`); returns error JSONB if lead not found.
  - Normalizes lifecycle status, `customer_spoke` (inspecting transcript JSONB if omitted), `answered`, `recording_status`, and `total_tokens`.
  - 1. Upserts into `ai_telecalling_call_logs` on partial unique index `(provider_call_id)` so retried webhooks are strictly idempotent (preserving max durations/tokens and non-empty transcripts).
  - 2. If `p_promised_amount > 0` and `p_promised_date IS NOT NULL`, upserts a `'pending'` row into `promise_to_pay` keyed by `idempotency_key = 'postcall_ptp:' || v_log_id`.
  - 3. If `p_callback_at IS NOT NULL` and not opted out, supersedes prior open `voice_callbacks` for the customer and upserts a `'scheduled'` callback (`'postcall_cbk:' || v_log_id`).
  - 4. If `p_summary_short` is provided, supersedes prior PTP summaries (when a new PTP was captured) and upserts Level-2 structured summary + observation flags into partitioned `voice_call_summaries`.
  - 5. Updates Level-3 rolling customer profile (`voice_customer_memory`) with language, communication style, digest, delay reason, and rolling summary.
  - 6. If `p_explicit_opt_out` or disposition in `('opt_out', 'wrong_number')`, inserts an `'active'` suppression into `voice_contact_suppressions` (which triggers DNC sync) and forces lead status to `'suppressed'`.
  - 7. Releases worker lease (`locked_by = NULL`, `lock_expires_at = NULL`) and updates `ai_telecalling_leads`.
  - 8. Emits a `'voice.call.completed'` event into `voice_outbox_events` (`ON CONFLICT DO NOTHING`) and returns JSONB with created IDs.
- **Tables Read:** `public.ai_telecalling_leads`
- **Tables Modified:** `public.ai_telecalling_call_logs`, `public.promise_to_pay`, `public.voice_callbacks`, `public.voice_call_summaries`, `public.voice_customer_memory`, `public.voice_contact_suppressions`, `public.ai_telecalling_leads`, `public.voice_outbox_events`, (triggers also populate ai_conversations, ai_messages, contacts.is_dnc)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Fully idempotent via `provider_call_id` and deterministic `idempotency_key` prefixes (`postcall_ptp:`, `postcall_cbk:`, `supp:`, `call_completed:`).

<a id="fn-fn-ensure-voice-monthly-partitions"></a>
#### `public.fn_ensure_voice_monthly_partitions`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 1762–1815)
- **Parameters:** `p_months_back integer DEFAULT 1, p_months_ahead integer DEFAULT 3`
- **Return Type:** `integer`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Provisions IST-aligned monthly range partitions (`_yYYYYmMM`) and fallback `_default` partitions for `voice_call_summaries` and `voice_call_biometrics`.
- **Execution Logic:**
  - Computes the 1st of the current IST month (`Asia/Kolkata`).
  - Loops from `-p_months_back` to `+p_months_ahead`, constructing `[YYYY-MM-01 00:00:00+05:30, next_month 00:00:00+05:30)` bounds.
  - For both `voice_call_summaries` and `voice_call_biometrics`, checks `to_regclass` and dynamically executes `CREATE TABLE IF NOT EXISTS ... PARTITION OF ...` when missing.
  - Ensures `_default` partitions exist for both tables and returns the count of newly created partitions.
- **Tables Read:** `pg_catalog (via to_regclass)`
- **Tables Modified:** DDL: creates monthly & default child partition tables of voice_call_summaries and voice_call_biometrics
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Automatically invoked by `fn_refresh_daily_overdue_leads` (`p_after_customer_id IS NULL`) so partitions stay pre-created 3 months ahead.

<a id="fn-fn-expire-broken-ptps"></a>
#### `public.fn_expire_broken_ptps`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 1818–1838)
- **Parameters:** `(none)`
- **Return Type:** `integer`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Scheduled daily sweep marking overdue unfulfilled Promise-to-Pay rows as `'broken'`.
- **Execution Logic:**
  - Executes a set-based `UPDATE promise_to_pay SET ptp_status = 'broken', updated_at = CURRENT_TIMESTAMP WHERE ptp_status = 'pending' AND is_superseded = FALSE AND promised_date < CURRENT_DATE`.
  - Returns the integer count of expired rows (each updated row fires `trg_track_ptp_broken` and `trg_voice_ptp_after_status`).
- **Tables Read:** None
- **Tables Modified:** `public.promise_to_pay`, `public.voice_customer_memory (via trigger)`, `public.ai_telecalling_leads (via trigger)`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Firing `trg_voice_ptp_after_status` automatically bumps priority (+2, capped at 10) and re-queues unsuppressed leads for follow-up.

<a id="fn-fn-get-precall-memory-bundle"></a>
#### `public.fn_get_precall_memory_bundle`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 1841–2002)
- **Parameters:** `p_finance_id uuid, p_customer_id uuid`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | STABLE
- **Purpose:** Single-round-trip read aggregator assembling the 3-tier AI Voice Agent context payload (Stage-1 pre-auth greeting info, Level-1 live loan/PTP/callback facts, Level-2 recent call summaries, Level-3 customer memory + atomic facts, and tenant policies).
- **Execution Logic:**
  - Enforces `autofinex_voice_ro` session tenant check (`app.current_finance_id = p_finance_id`, `SQLSTATE 42501`).
  - Loads customer, finance name, and vehicle details (`customers` + `finance_detail` + `vehicle_detail` + `vehicle_info`).
  - Calls `fn_calculate_customer_due_summary(p_customer_id, CURRENT_DATE)` for authoritative live balances.
  - Reads `ai_settings` (clamping `memory_recent_calls_limit` to `1..6` default 5, and `memory_token_budget` to `150..1000` default 450).
  - Fetches latest non-superseded `promise_to_pay`, earliest upcoming `voice_callbacks`, latest N non-superseded `voice_call_summaries`, `voice_customer_memory` profile, and up to 5 active `ai_customer_memory` atomic facts.
  - Returns a structured JSONB bundle with `stage_1_pre_auth`, `level_1_live_facts`, `level_2_recent_summaries`, `level_3_customer_memory`, `collection_policy`, and `tenant_settings`.
- **Tables Read:** `public.customers`, `public.finance_detail`, `public.vehicle_detail`, `public.vehicle_info`, `public.ai_settings`, `public.promise_to_pay`, `public.voice_callbacks`, `public.voice_call_summaries`, `public.voice_customer_memory`, `public.ai_customer_memory`, (via fn_calculate_customer_due_summary)
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_calculate_customer_due_summary()`
- **Edge Cases & Error Handling:** Marked `STABLE`. Separates `stage_1_pre_auth` from `level_1_live_facts` so the Voice AI never leaks overdue amounts prior to caller identity verification.

<a id="fn-fn-get-voice-loan-financial-facts"></a>
#### `public.fn_get_voice_loan_financial_facts`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2005–2101)
- **Parameters:** `p_finance_id uuid, p_customer_id uuid, p_loan_id uuid DEFAULT NULL::uuid`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | STABLE
- **Purpose:** Returns a concise JSONB financial fact sheet for a single loan (live ledger totals + latest 5 non-cancelled payments including `sub_due` top-ups) for real-time AI tool calls.
- **Execution Logic:**
  - Enforces `autofinex_voice_ro` tenant context and verifies customer ownership (`SQLSTATE 42501`).
  - Queries `fn_calculate_loan_ledger_summary(p_finance_id, p_customer_id, p_loan_id, today_ist)` picking the highest-overdue loan (`LIMIT 1`); returns `NULL` if none found.
  - Fetches up to 5 most recent non-cancelled `payments` rows, summing each row's `amount` with non-cancelled `sub_due.paid_amount`.
  - Returns JSONB containing installment metrics, overdue/remaining balances, `last_payment`, and `recent_payments`.
- **Tables Read:** `public.customers`, `public.payments`, `public.sub_due`, (via fn_calculate_loan_ledger_summary)
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_calculate_loan_ledger_summary()`
- **Edge Cases & Error Handling:** Marked `STABLE`. Also useful as a read-only helper for the Customer AI Assistant when answering personal EMI balance queries.

<a id="fn-fn-normalize-indian-phone-e164"></a>
#### `public.fn_normalize_indian_phone_e164`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2104–2127)
- **Parameters:** `p_raw text`
- **Return Type:** `character varying`
- **Language & Attributes:** `plpgsql` | IMMUTABLE
- **Purpose:** Normalizes raw Indian phone strings into strict E.164 format (`+91XXXXXXXXXX`) or international `+` strings (`10..15` digits), returning `NULL` for invalid inputs.
- **Execution Logic:**
  - Returns `NULL` for `NULL` or blank strings; strips all non-digit characters via `regexp_replace`.
  - 10 digits starting with `[6-9]` -> `'+91' || digits`.
  - 11 digits starting with `'0'` followed by `[6-9]` -> `'+91' || substr(digits, 2)`.
  - 12 digits starting with `'91'` followed by `[6-9]` -> `'+' || digits`.
  - Input starting with `'+'` and `10..15` digits -> `'+' || digits`.
  - All other patterns return `NULL`.
- **Tables Read:** None
- **Tables Modified:** None (read-only)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Marked `IMMUTABLE`. Powers `trg_voice_contact_normalize` on `contacts`.

<a id="fn-fn-reconcile-customer-voice-state"></a>
#### `public.fn_reconcile_customer_voice_state`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2130–2309)
- **Parameters:** `p_customer_id uuid, p_payment_id uuid DEFAULT NULL::uuid`
- **Return Type:** `void`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Real-time event-driven state reconciler synchronizing a customer's live EMI ledger with `promise_to_pay`, `voice_callbacks`, `ai_telecalling_leads`, and `voice_outbox_events`.
- **Execution Logic:**
  - Returns immediately if `p_customer_id IS NULL` or `fn_calculate_customer_due_summary` finds no finance record.
  - 1. Reconciles active `'pending'` non-superseded `promise_to_pay` rows: computes `v_paid_delta = GREATEST(0, total_paid - baseline_paid_amount)`; marks `'paid'` with `verified_at = NOW()` when `v_paid_delta >= promised_amount` or `overdue_amount <= 0`, otherwise updates `verified_paid_amount`.
  - 2. Evaluates suppression priority: `loan_status = 'close'` (`loan_closed`), `loan_status = 'seized'` (`vehicle_seized`), or active `voice_contact_suppressions` / `contacts.is_dnc` (`contact_suppressed`).
  - 3. Maps `days_overdue` to lead priority (`>=30 -> 9`, `>=15 -> 8`, `>=7 -> 7`, `>=1 -> 6`, else `5`).
  - 4. Cleared / Closed Path (`overdue_amount <= 0` or `loan_status = 'close'`): cancels open `voice_callbacks` (`'cancelled_paid'`), emits `'customer.payment.reconciled'` into `voice_outbox_events` if payment or cancellation occurred, and updates `ai_telecalling_leads` to `overdue_amount = 0`, auto-closing open lead statuses to `'completed'`.
  - 5. Overdue Path (`overdue_amount > 0` and `loan_id IS NOT NULL`): upserts into `ai_telecalling_leads` on `(finance_id, customer_id)`, updating overdue metrics, upgrading priority, applying suppression, or reopening yesterday's `'completed'` leads to `'uncalled'` when no active future PTP exists.
- **Tables Read:** `public.promise_to_pay`, `public.voice_contact_suppressions`, (via fn_calculate_customer_due_summary)
- **Tables Modified:** `public.promise_to_pay`, `public.voice_callbacks`, `public.voice_outbox_events`, `public.ai_telecalling_leads`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_calculate_customer_due_summary()`
- **Edge Cases & Error Handling:** Invoked automatically by 11 cross-file triggers across `customers`, `loans`, `payments`, `sub_due`, `contacts`, and `qr_payment_requests`. Means whenever a Customer App EMI payment hits `payments`/`sub_due`, AI collection calls and callbacks cancel automatically in the same transaction!

<a id="fn-fn-record-telecall-outcome"></a>
#### `public.fn_record_telecall_outcome`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2312–2385)
- **Parameters:** `p_lead_id uuid, p_call_status lead_call_status_enum, p_duration_seconds integer DEFAULT 0, p_outcome_note text DEFAULT NULL::text, p_transcript jsonb DEFAULT '[]'::jsonb, p_disposition character varying DEFAULT NULL::character varying, p_scheduled_time timestamp without time zone DEFAULT NULL::timestamp without time zone, p_schedule_preset character varying DEFAULT NULL::character varying, p_promised_amount numeric DEFAULT NULL::numeric, p_promised_date date DEFAULT NULL::date, p_called_by_user_id uuid DEFAULT NULL::uuid`
- **Return Type:** `jsonb`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Lightweight telecalling outcome logger (used by human agents or legacy telecaller flows) that inserts an `ai_telecalling_call_logs` row, optionally creates a `promise_to_pay`, and updates `ai_telecalling_leads`.
- **Execution Logic:**
  - Locks `ai_telecalling_leads` (`FOR UPDATE`); returns error JSONB if missing.
  - Formats duration (`Xm Ys`), inserts into `ai_telecalling_call_logs` with `caller_type = 'agent'` if `p_called_by_user_id IS NOT NULL` else `'ai_bot'`.
  - If `p_promised_amount > 0` and `p_promised_date IS NOT NULL`, inserts a `'pending'` row into `promise_to_pay`.
  - Updates `ai_telecalling_leads` status, duration, schedule, `ptp_id`, releases worker lock, and returns JSONB result.
- **Tables Read:** `public.ai_telecalling_leads`
- **Tables Modified:** `public.ai_telecalling_call_logs`, `public.promise_to_pay`, `public.ai_telecalling_leads`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Unlike `fn_complete_voice_call`, this function does NOT require `provider_call_id`, does not write `voice_call_summaries` or `voice_outbox_events`, and is not webhook-idempotent.

<a id="fn-fn-refresh-daily-overdue-leads"></a>
#### `public.fn_refresh_daily_overdue_leads`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2388–2485)
- **Parameters:** `p_finance_id uuid DEFAULT NULL::uuid, p_force_full boolean DEFAULT false, p_batch_size integer DEFAULT NULL::integer, p_after_customer_id uuid DEFAULT NULL::uuid`
- **Return Type:** `integer`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Daily cron scheduler that ensures future voice partitions exist, rolls forward `days_overdue`/priority on existing overdue leads in one set-based SQL update, and reconciles only today's due-day loans (`~3.3%` daily slice) via functional index `idx_loans_anchor_due_day`.
- **Execution Logic:**
  - When `p_after_customer_id IS NULL`, calls `fn_ensure_voice_monthly_partitions(0, 3)`.
  - Full backfill mode (`p_force_full = true`): iterates active customers (with optional `p_finance_id`, keyset cursor `p_after_customer_id`, and `p_batch_size`), calling `fn_reconcile_customer_voice_state(cid, NULL)` for each.
  - Incremental daily mode (`p_force_full = false`):
  - - Step 1: set-based `UPDATE` on `ai_telecalling_leads` advancing `days_overdue`, bumping priority thresholds (`30/15/7/1`), and reopening stale `'completed'` leads without an active future PTP.
  - - Step 2: scans only loans whose `fn_loan_anchor_due_day(due_date, hp_date)` matches today's day-of-month (or `>= today` on month-end days like Feb 28/Apr 30) and calls `fn_reconcile_customer_voice_state`.
  - Returns total customers reconciled.
- **Tables Read:** `public.customers`, `public.finance_detail`, `public.loans`, `public.promise_to_pay`
- **Tables Modified:** `public.ai_telecalling_leads`, (via fn_reconcile_customer_voice_state and fn_ensure_voice_monthly_partitions)
- **Related Triggers:** None (callable function)
- **Function Dependencies:** `public.fn_ensure_voice_monthly_partitions()`, `public.fn_reconcile_customer_voice_state()`, `public.fn_loan_anchor_due_day()`
- **Edge Cases & Error Handling:** Supports keyset pagination (`p_batch_size`, `p_after_customer_id`) so large deployments can chunk full audits without long transactions.

<a id="fn-fn-trg-voice-call-log-after-insert"></a>
#### `public.fn_trg_voice_call_log_after_insert`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2488–2572)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Trigger on `ai_telecalling_call_logs` that explodes call transcript turns into `ai_messages` and updates call counters in `voice_customer_memory`.
- **Execution Logic:**
  - On `INSERT` (or on `UPDATE` when `conversation_id` transitions from `NULL` to non-null): iterates `NEW.transcript` JSONB array, maps speaker (`customer`/`user` -> `'customer'`, others -> `'ai'`), and inserts non-empty turns into `public.ai_messages`.
  - On `INSERT`: upserts `voice_customer_memory` incrementing `total_calls` (unless `call_lifecycle_status = 'cancelled'`) and `answered_calls`, updating `last_call_log_id`, `last_outcome`, and `last_called_at`.
  - On `UPDATE`: increments `answered_calls` only if answered state flipped `false -> true`, and refreshes `last_call_log_id` and `last_outcome`.
- **Tables Read:** None
- **Tables Modified:** `public.ai_messages`, `public.voice_customer_memory`
- **Related Triggers:** `trg_voice_call_log_after_insert` (`ai_telecalling_call_logs`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Paired with `fn_trg_voice_call_log_before_insert`, which creates `NEW.conversation_id` first when a non-empty transcript exists.

<a id="fn-fn-trg-voice-call-log-before-insert"></a>
#### `public.fn_trg_voice_call_log_before_insert`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2575–2618)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Pre-insert/update trigger on `ai_telecalling_call_logs` that computes `total_tokens` floor and auto-creates a parent `ai_conversations` record whenever a transcript is present without a `conversation_id`.
- **Execution Logic:**
  - Enforces `NEW.total_tokens := GREATEST(COALESCE(NEW.total_tokens, 0), memory_tokens + prompt_tokens + completion_tokens)`.
  - If `NEW.conversation_id IS NULL` and `NEW.transcript` is a non-empty JSON array, inserts a `'voice_call'` row into `public.ai_conversations` (mapping disposition `'dispute'`/`'escalated'` -> `'escalated'`, `call_status = 'completed'` -> `'resolved'`, else `'pending'`, and tagging `fn_get_customer_risk_score`), then assigns `NEW.conversation_id`.
- **Tables Read:** (via fn_get_customer_risk_score)
- **Tables Modified:** `public.ai_conversations`, `public.ai_telecalling_call_logs (NEW.total_tokens, NEW.conversation_id)`
- **Related Triggers:** `trg_voice_call_log_before_insert` (`ai_telecalling_call_logs`)
- **Function Dependencies:** `public.fn_get_customer_risk_score()`
- **Edge Cases & Error Handling:** Ensures every transcribed voice call is automatically browsable in the unified AI Conversations view.

<a id="fn-fn-trg-voice-contact-normalize"></a>
#### `public.fn_trg_voice_contact_normalize`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2621–2636)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Trigger on `contacts` that auto-populates `phone_e164` from `number` and stamps `dnc_updated_at` whenever `is_dnc` is enabled.
- **Execution Logic:**
  - Computes `NEW.phone_e164 := fn_normalize_indian_phone_e164(NEW.number)`.
  - On `INSERT` with `is_dnc = TRUE` (when `dnc_updated_at IS NULL`), or on `UPDATE` flipping `is_dnc` to `TRUE`, sets `NEW.dnc_updated_at := NOW()`.
- **Tables Read:** None
- **Tables Modified:** `public.contacts (NEW.phone_e164, NEW.dnc_updated_at)`
- **Related Triggers:** `trg_voice_contact_normalize` (`contacts`)
- **Function Dependencies:** `public.fn_normalize_indian_phone_e164()`
- **Edge Cases & Error Handling:** Customer App contact creation automatically gets E.164 normalization without manual formatting.

<a id="fn-fn-trg-voice-contact-sync-lead-ins"></a>
#### `public.fn_trg_voice_contact_sync_lead_ins`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2639–2655)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER INSERT` trigger on `contacts` that reconciles Voice AI lead state for all inserted customers via transition table `new_rows`.
- **Execution Logic:**
  - Iterates `SELECT DISTINCT customer_id FROM new_rows WHERE customer_id IS NOT NULL` and calls `fn_reconcile_customer_voice_state(v_cid, NULL)`.
- **Tables Read:** Transition table: new_rows (public.contacts)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_contact_sync_lead_ins` (`contacts`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Batch-friendly statement trigger; avoids N×redundant recalculations during bulk imports.

<a id="fn-fn-trg-voice-contact-sync-lead-upd"></a>
#### `public.fn_trg_voice_contact_sync_lead_upd`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2658–2679)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER UPDATE` trigger on `contacts` that reconciles Voice AI leads whenever `number` or `is_dnc` changes.
- **Execution Logic:**
  - Joins transition tables `new_rows` and `old_rows` on `id`, selecting distinct `customer_id` where `number` or `is_dnc` changed, and invokes `fn_reconcile_customer_voice_state(v_cid, NULL)`.
- **Tables Read:** Transition tables: new_rows, old_rows (public.contacts)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_contact_sync_lead_upd` (`contacts`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Ignores unrelated updates on `contacts`.

<a id="fn-fn-trg-voice-ptp-after-status"></a>
#### `public.fn_trg_voice_ptp_after_status`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2682–2717)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Trigger on `promise_to_pay` status resolution (`'paid'` or `'broken'`) that updates `voice_customer_memory` kept/broken counters and escalates broken PTPs back into the AI calling queue.
- **Execution Logic:**
  - Upserts `voice_customer_memory` incrementing `ptp_kept_count` (when `'paid'`) or `ptp_broken_count` (when `'broken'`).
  - When `NEW.ptp_status = 'broken'`, updates unsuppressed overdue `ai_telecalling_leads` rows to `call_status = 'scheduled'`, `scheduled_time = CURRENT_TIMESTAMP`, `priority = LEAST(10, priority + 2)`, and notes the broken promise.
- **Tables Read:** None
- **Tables Modified:** `public.voice_customer_memory`, `public.ai_telecalling_leads`
- **Related Triggers:** `trg_voice_ptp_after_status` (`promise_to_pay`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Fires only when `WHEN` clause matches (`ptp_status` changed to `'paid'` or `'broken'`).

<a id="fn-fn-trg-voice-ptp-before-insert"></a>
#### `public.fn_trg_voice_ptp_before_insert`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2720–2751)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Pre-insert trigger on `promise_to_pay` that snapshots the customer's baseline paid total, detects partial promises, and supersedes older `'pending'` PTP rows.
- **Execution Logic:**
  - Calls `fn_calculate_customer_due_summary(NEW.customer_id, CURRENT_DATE)` to fill `NEW.loan_id` (if NULL), `NEW.baseline_paid_amount` (if `<= 0`), and `NEW.is_partial_payment = TRUE` (when `promised_amount < overdue_amount`).
  - Updates all prior non-superseded `'pending'` PTP rows for `(NEW.finance_id, NEW.customer_id)` to `is_superseded = TRUE` so AI memory never quotes stale promises.
- **Tables Read:** (via fn_calculate_customer_due_summary)
- **Tables Modified:** `public.promise_to_pay (NEW row + prior pending rows)`
- **Related Triggers:** `trg_voice_ptp_before_insert` (`promise_to_pay`)
- **Function Dependencies:** `public.fn_calculate_customer_due_summary()`
- **Edge Cases & Error Handling:** Prevents multiple conflicting active promises for the same customer.

<a id="fn-fn-trg-voice-qr-paid-sync"></a>
#### `public.fn_trg_voice_qr_paid_sync`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2754–2762)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Trigger on `qr_payment_requests` that immediately reconciles Voice AI state when a QR payment transitions to `'paid'`.
- **Execution Logic:**
  - Calls `fn_reconcile_customer_voice_state(NEW.customer_id, NEW.payment_id)` and returns `NEW`.
- **Tables Read:** (via fn_reconcile_customer_voice_state)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_qr_paid_sync` (`qr_payment_requests`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Triggered only when `NEW.status = 'paid' AND OLD.status <> 'paid'`.

<a id="fn-fn-trg-voice-reconcile-on-customer-status"></a>
#### `public.fn_trg_voice_reconcile_on_customer_status`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2765–2773)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Trigger on `customers.loan_status` changes (e.g., `active` -> `close` or `seized`) that immediately updates Voice AI suppression and lead state.
- **Execution Logic:**
  - Calls `fn_reconcile_customer_voice_state(NEW.id, NULL)` and returns `NEW`.
- **Tables Read:** (via fn_reconcile_customer_voice_state)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_customer_status` (`customers`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Guarded by `WHEN (new.loan_status IS DISTINCT FROM old.loan_status)`.

<a id="fn-fn-trg-voice-reconcile-on-loan-del"></a>
#### `public.fn_trg_voice_reconcile_on_loan_del`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2776–2792)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER DELETE` trigger on `loans` reconciling affected customers' Voice AI state via `old_rows`.
- **Execution Logic:**
  - Iterates `SELECT DISTINCT customer_id FROM old_rows WHERE customer_id IS NOT NULL` and invokes `fn_reconcile_customer_voice_state(v_cid, NULL)`.
- **Tables Read:** Transition table: old_rows (public.loans)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_loan_del` (`loans`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Statement-level batch trigger.

<a id="fn-fn-trg-voice-reconcile-on-loan-ins"></a>
#### `public.fn_trg_voice_reconcile_on_loan_ins`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2795–2811)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER INSERT` trigger on `loans` reconciling newly created/converted loans in the Voice AI engine via `new_rows`.
- **Execution Logic:**
  - Iterates `SELECT DISTINCT customer_id FROM new_rows WHERE customer_id IS NOT NULL` and invokes `fn_reconcile_customer_voice_state(v_cid, NULL)`.
- **Tables Read:** Transition table: new_rows (public.loans)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_loan_ins` (`loans`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Statement-level batch trigger.

<a id="fn-fn-trg-voice-reconcile-on-loan-upd"></a>
#### `public.fn_trg_voice_reconcile_on_loan_upd`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2814–2852)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER UPDATE` trigger on `loans` reconciling Voice AI state whenever any contractual loan term (`hp_amount`, `hp_date`, `due_date`, `due_month`, `interest_rate`, `due_amount`, `principle_part`, `interest_part`, `net_payable`, or `customer_id`) changes.
- **Execution Logic:**
  - Joins `new_rows` and `old_rows` on `id`, collects distinct `customer_id`s (both new and old if `customer_id` changed) where any financial term changed, and invokes `fn_reconcile_customer_voice_state(v_cid, NULL)`.
- **Tables Read:** Transition tables: new_rows, old_rows (public.loans)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_loan_upd` (`loans`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Avoids firing on non-financial column updates (such as `document_status`).

<a id="fn-fn-trg-voice-reconcile-on-payment-del"></a>
#### `public.fn_trg_voice_reconcile_on_payment_del`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2855–2871)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER DELETE` trigger on `payments` reconciling affected customers' overdue balances and Voice AI leads.
- **Execution Logic:**
  - Iterates `SELECT DISTINCT customer_id FROM old_rows WHERE customer_id IS NOT NULL` and invokes `fn_reconcile_customer_voice_state(v_cid, NULL)`.
- **Tables Read:** Transition table: old_rows (public.payments)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_payment_del` (`payments`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Statement-level batch trigger.

<a id="fn-fn-trg-voice-reconcile-on-payment-ins"></a>
#### `public.fn_trg_voice_reconcile_on_payment_ins`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2874–2893)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER INSERT` trigger on `payments` that immediately reconciles PTP verification, cancels paid voice callbacks, and updates Voice AI leads.
- **Execution Logic:**
  - Selects `DISTINCT ON (customer_id)` latest `payment_id` from `new_rows` (`ORDER BY customer_id, id DESC`) and calls `fn_reconcile_customer_voice_state(customer_id, payment_id)`.
- **Tables Read:** Transition table: new_rows (public.payments)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_payment_ins` (`payments`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Fires automatically on every Customer App EMI payment inserted via `fn_process_customer_payment`.

<a id="fn-fn-trg-voice-reconcile-on-payment-upd"></a>
#### `public.fn_trg_voice_reconcile_on_payment_upd`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2896–2931)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER UPDATE` trigger on `payments` reconciling Voice AI state when `amount`, `status`, `payment_status`, or `customer_id` changes.
- **Execution Logic:**
  - Joins `new_rows` and `old_rows` on `id`, aggregates affected `customer_id`s (and latest `payment_id`) whenever `amount`, `status`, `payment_status`, or `customer_id` changed, and calls `fn_reconcile_customer_voice_state(customer_id, payment_id)`.
- **Tables Read:** Transition tables: new_rows, old_rows (public.payments)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_payment_upd` (`payments`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Handles payment cancellations (`payment_status = 'cancelled'`) automatically by reopening overdue leads.

<a id="fn-fn-trg-voice-reconcile-on-sub-due-del"></a>
#### `public.fn_trg_voice_reconcile_on_sub_due_del`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2934–2950)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER DELETE` trigger on `sub_due` reconciling affected customers' Voice AI state.
- **Execution Logic:**
  - Iterates `SELECT DISTINCT customer_id FROM old_rows WHERE customer_id IS NOT NULL` and invokes `fn_reconcile_customer_voice_state(v_cid, NULL)`.
- **Tables Read:** Transition table: old_rows (public.sub_due)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_sub_due_del` (`sub_due`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Statement-level batch trigger.

<a id="fn-fn-trg-voice-reconcile-on-sub-due-ins"></a>
#### `public.fn_trg_voice_reconcile_on_sub_due_ins`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2953–2972)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER INSERT` trigger on `sub_due` reconciling Voice AI state when partial EMI top-ups are recorded.
- **Execution Logic:**
  - Selects `DISTINCT ON (customer_id)` latest `payment_id` from `new_rows` and calls `fn_reconcile_customer_voice_state(customer_id, payment_id)`.
- **Tables Read:** Transition table: new_rows (public.sub_due)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_sub_due_ins` (`sub_due`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Fires automatically when `fn_process_customer_payment` clears prior partial dues via `sub_due`.

<a id="fn-fn-trg-voice-reconcile-on-sub-due-upd"></a>
#### `public.fn_trg_voice_reconcile_on_sub_due_upd`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 2975–3009)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Statement-level `AFTER UPDATE` trigger on `sub_due` reconciling Voice AI state when `paid_amount`, `status`, or `customer_id` changes.
- **Execution Logic:**
  - Joins `new_rows` and `old_rows` on `id`, aggregates affected `customer_id`s and latest `payment_id` when `paid_amount`, `status`, or `customer_id` changed, and invokes `fn_reconcile_customer_voice_state(customer_id, payment_id)`.
- **Tables Read:** Transition tables: new_rows, old_rows (public.sub_due)
- **Tables Modified:** (via fn_reconcile_customer_voice_state)
- **Related Triggers:** `trg_voice_reconcile_on_sub_due_upd` (`sub_due`)
- **Function Dependencies:** `public.fn_reconcile_customer_voice_state()`
- **Edge Cases & Error Handling:** Handles partial-payment cancellations seamlessly.

<a id="fn-fn-trg-voice-suppression-sync"></a>
#### `public.fn_trg_voice_suppression_sync`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 3012–3071)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Propagates authoritative DNC / opt-out rows in `voice_contact_suppressions` across `contacts.is_dnc`, `voice_callbacks`, and `ai_telecalling_leads`.
- **Execution Logic:**
  - Acts when `NEW.channel IN ('ai_voice_calls', 'all_automated')`.
  - When `NEW.status = 'active'`: sets `contacts.is_dnc = TRUE` (with `dnc_reason = NEW.suppression_source`), cancels scheduled/claimed `voice_callbacks` (`'cancelled_suppressed'`), and suppresses `ai_telecalling_leads` (clearing locks/callbacks and transitioning open statuses to `'suppressed'`).
  - When `NEW.status = 'lifted'`: verifies no other `'active'` suppression exists for the same `(finance_id, phone_e164)` across voice/automated channels before resetting `contacts.is_dnc = FALSE`.
- **Tables Read:** `public.voice_contact_suppressions`
- **Tables Modified:** `public.contacts`, `public.voice_callbacks`, `public.ai_telecalling_leads`
- **Related Triggers:** `trg_voice_suppression_sync` (`voice_contact_suppressions`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Guarantees immediate zero-dial compliance across all voice queues upon opt-out.

<a id="fn-fn-record-ai-voice-usage"></a>
#### `public.fn_record_ai_voice_usage`

- **Source File:** `AutoFinex_ai_voice_schema.sql` (Lines 3074–3208)
- **Parameters:** `p_owner_id uuid, p_finance_id uuid, p_billing_month date, p_delta_turns integer DEFAULT 1, p_delta_llm_input bigint DEFAULT 0, p_delta_llm_output bigint DEFAULT 0, p_delta_llm_thinking bigint DEFAULT 0, p_delta_stt_seconds integer DEFAULT 0, p_delta_tts_chars bigint DEFAULT 0, p_llm_model character varying DEFAULT 'gemini-2.5-flash-lite', p_tts_model character varying DEFAULT 'bulbul:v4-flash', p_allocated_budget_credits bigint DEFAULT 10000`
- **Return Type:** `TABLE( finance_consumed_credits bigint, owner_consumed_credits bigint, allocated_budget_credits bigint, usage_percent integer )`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Atomically meters monthly AI assistant & voice usage (turns, LLM input/output/thinking tokens, STT seconds, TTS characters) per finance company, calculates credit consumption from `ai_voice_pricing_rates`, and returns owner-wide credit utilization percentage.
- **Execution Logic:**
  - Truncates `p_billing_month` to the first day of the calendar month.
  - Looks up active per-modality unit-rate divisors from `ai_voice_pricing_rates` for `p_llm_model` (`category = 'llm'`), `'saaras:v3'` (`category = 'stt'`), and `p_tts_model` (`category = 'tts'`), applying internal built-in fallback rate constants if no active table row matches.
  - Upserts `(finance_id, billing_month)` in `ai_voice_usage_monthly`, atomically adding positive deltas for turns, tokens, STT seconds, and TTS characters, and updating `allocated_budget_credits` and last-used model names.
  - Recomputes ceiling-rounded integer credit/cost buckets per modality (`llm`, `stt`, `tts`), updates `consumed_credits` on `ai_voice_usage_monthly`, and aggregates `SUM(consumed_credits)` across all finance companies under `p_owner_id` for that month.
  - Computes `usage_percent = LEAST(100, (owner_consumed * 100) / allocated_budget)` and returns `(finance_consumed_credits, owner_consumed_credits, allocated_budget_credits, usage_percent)`.
- **Tables Read:** `public.ai_voice_pricing_rates`, `public.ai_voice_usage_monthly`
- **Tables Modified:** `public.ai_voice_usage_monthly`
- **Related Triggers:** None (callable function)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Internal unit tariff numbers are intentionally managed by the database/platform billing administrator and MUST NOT be exposed in Customer App API payloads. Under Master Plan v3.1, metering tracks both free monthly text-query quotas and Pay-As-You-Go credit usage.

### 4.11 Utility & Housekeeping Triggers (1 Functions)

<a id="fn-fn-trg-touch-updated-at"></a>
#### `public.fn_trg_touch_updated_at`

- **Source File:** `AutoFinex_final_schema.sql` (Lines 5862–5870)
- **Parameters:** `(none)`
- **Return Type:** `trigger`
- **Language & Attributes:** `plpgsql` | VOLATILE (default)
- **Purpose:** Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables.
- **Execution Logic:**
  - Sets `NEW.updated_at := CURRENT_TIMESTAMP` and returns `NEW`.
- **Tables Read:** None
- **Tables Modified:** NEW.updated_at on target table
- **Related Triggers:** `trg_bad_debt_records_touch_updated_at` (`bad_debt_records`), `trg_bank_accounts_touch_updated_at` (`bank_accounts`), `trg_binding_loan_ledgers_touch_updated_at` (`binding_loan_ledgers`), `trg_binding_loan_receipts_touch_updated_at` (`binding_loan_receipts`), `trg_deposit_ledgers_touch_updated_at` (`deposit_ledgers`), `trg_deposit_receipts_touch_updated_at` (`deposit_receipts`), `trg_field_posting_batches_touch_updated_at` (`field_posting_batches`), `trg_field_posting_items_touch_updated_at` (`field_posting_items`), `trg_hl_charge_batches_touch_updated_at` (`hl_charge_batches`), `trg_hl_charge_items_touch_updated_at` (`hl_charge_items`), `trg_loan_applications_touch_updated_at` (`loan_applications`), `trg_vehicle_custody_records_touch_updated_at` (`vehicle_custody_records`)
- **Function Dependencies:** None
- **Edge Cases & Error Handling:** Attached to `bad_debt_records`, `bank_accounts`, `binding_loan_ledgers`, `binding_loan_receipts`, `deposit_ledgers`, `deposit_receipts`, `field_posting_batches`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `loan_applications`, and `vehicle_custody_records` (12 tables total).

---

## 5. Complete PostgreSQL Triggers Catalog (All 72 Triggers)

Every trigger defined across all three SQL schema files, grouped by source file and ordered alphabetically by table and trigger name.

### 5.1 `AutoFinex_final_schema.sql` — Core Platform, Loans, Payments, RBAC & Operational Triggers (51 Triggers)

| # | Trigger Name | Table | Timing | Event(s) | Granularity & Transition Tables | `WHEN` Condition | Referenced Function | Behavior Summary |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `trg_ai_sync_and_tenant_guard` | `public.agent_invitations` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_ai_sync_and_tenant_guard()`](#fn-fn-trg-ai-sync-and-tenant-guard) | Trigger on `agent_invitations` that keeps legacy `assigned_role` enum and RBAC `assigned_role_id` synchronized, blocks inviting `'owner'` roles, and enforces tenant isolation on custom roles. |
| 2 | `trg_bad_debt_records_closed_guard` | `public.bad_debt_records` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_guard_closed_record_mutation()`](#fn-fn-trg-guard-closed-record-mutation) | Immutability guard preventing post-closure edits on `deposit_ledgers`, `binding_loan_ledgers`, `bad_debt_records`, and `vehicle_custody_records`. |
| 3 | `trg_bad_debt_records_tenant_guard` | `public.bad_debt_records` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_enforce_senthur_tenant_guard()`](#fn-fn-trg-enforce-senthur-tenant-guard) | Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`). |
| 4 | `trg_bad_debt_records_touch_updated_at` | `public.bad_debt_records` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 5 | `trg_bank_accounts_touch_updated_at` | `public.bank_accounts` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 6 | `trg_binding_loan_ledgers_assign_doc_no` | `public.binding_loan_ledgers` | `BEFORE` | `INSERT` | `FOR EACH ROW` | None | [`fn_trg_assign_doc_number()`](#fn-fn-trg-assign-doc-number) | Shared `BEFORE INSERT` trigger function that auto-assigns sequential tenant document numbers for 6 ledger/receipt/batch tables via `fn_next_tenant_doc_number`. |
| 7 | `trg_binding_loan_ledgers_closed_guard` | `public.binding_loan_ledgers` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_guard_closed_record_mutation()`](#fn-fn-trg-guard-closed-record-mutation) | Immutability guard preventing post-closure edits on `deposit_ledgers`, `binding_loan_ledgers`, `bad_debt_records`, and `vehicle_custody_records`. |
| 8 | `trg_binding_loan_ledgers_tenant_guard` | `public.binding_loan_ledgers` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_enforce_senthur_tenant_guard()`](#fn-fn-trg-enforce-senthur-tenant-guard) | Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`). |
| 9 | `trg_binding_loan_ledgers_touch_updated_at` | `public.binding_loan_ledgers` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 10 | `trg_binding_loan_receipts_assign_doc_no` | `public.binding_loan_receipts` | `BEFORE` | `INSERT` | `FOR EACH ROW` | None | [`fn_trg_assign_doc_number()`](#fn-fn-trg-assign-doc-number) | Shared `BEFORE INSERT` trigger function that auto-assigns sequential tenant document numbers for 6 ledger/receipt/batch tables via `fn_next_tenant_doc_number`. |
| 11 | `trg_binding_loan_receipts_tenant_guard` | `public.binding_loan_receipts` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_enforce_senthur_tenant_guard()`](#fn-fn-trg-enforce-senthur-tenant-guard) | Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`). |
| 12 | `trg_binding_loan_receipts_touch_updated_at` | `public.binding_loan_receipts` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 13 | `trg_assignment_history_log` | `public.customer_agent_assignments` | `AFTER` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_log_assignment_history()`](#fn-fn-trg-log-assignment-history) | Automatically appends an audit row to `assignment_history` whenever a `customer_agent_assignments` row is inserted or changes `status` or `agent_id`. |
| 14 | `trg_customers_auto_link` | `public.customers` | `AFTER` | `INSERT OR UPDATE OF aadhar_id` | `FOR EACH ROW` | None | [`fn_auto_link_mob_customer()`](#fn-fn-auto-link-mob-customer) | Trigger function that automatically links a newly created/updated finance-company `customers` row to an existing Customer Mobile App account (`customer_accounts`) whenever they share the same Aadhaar ID. |
| 15 | `trg_deposit_ledgers_assign_doc_no` | `public.deposit_ledgers` | `BEFORE` | `INSERT` | `FOR EACH ROW` | None | [`fn_trg_assign_doc_number()`](#fn-fn-trg-assign-doc-number) | Shared `BEFORE INSERT` trigger function that auto-assigns sequential tenant document numbers for 6 ledger/receipt/batch tables via `fn_next_tenant_doc_number`. |
| 16 | `trg_deposit_ledgers_closed_guard` | `public.deposit_ledgers` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_guard_closed_record_mutation()`](#fn-fn-trg-guard-closed-record-mutation) | Immutability guard preventing post-closure edits on `deposit_ledgers`, `binding_loan_ledgers`, `bad_debt_records`, and `vehicle_custody_records`. |
| 17 | `trg_deposit_ledgers_tenant_guard` | `public.deposit_ledgers` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_enforce_senthur_tenant_guard()`](#fn-fn-trg-enforce-senthur-tenant-guard) | Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`). |
| 18 | `trg_deposit_ledgers_touch_updated_at` | `public.deposit_ledgers` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 19 | `trg_deposit_receipts_assign_doc_no` | `public.deposit_receipts` | `BEFORE` | `INSERT` | `FOR EACH ROW` | None | [`fn_trg_assign_doc_number()`](#fn-fn-trg-assign-doc-number) | Shared `BEFORE INSERT` trigger function that auto-assigns sequential tenant document numbers for 6 ledger/receipt/batch tables via `fn_next_tenant_doc_number`. |
| 20 | `trg_deposit_receipts_tenant_guard` | `public.deposit_receipts` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_enforce_senthur_tenant_guard()`](#fn-fn-trg-enforce-senthur-tenant-guard) | Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`). |
| 21 | `trg_deposit_receipts_touch_updated_at` | `public.deposit_receipts` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 22 | `trg_field_posting_batches_assign_doc_no` | `public.field_posting_batches` | `BEFORE` | `INSERT` | `FOR EACH ROW` | None | [`fn_trg_assign_doc_number()`](#fn-fn-trg-assign-doc-number) | Shared `BEFORE INSERT` trigger function that auto-assigns sequential tenant document numbers for 6 ledger/receipt/batch tables via `fn_next_tenant_doc_number`. |
| 23 | `trg_field_posting_batches_touch_updated_at` | `public.field_posting_batches` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 24 | `trg_field_posting_items_lifecycle_guard` | `public.field_posting_items` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_guard_posting_item_lifecycle()`](#fn-fn-trg-guard-posting-item-lifecycle) | Enforces state machine integrity on `field_posting_items` (`open` -> `released` / `cancelled`) and prevents double-release or reopening while referenced by active HL charge items. |
| 25 | `trg_field_posting_items_tenant_guard` | `public.field_posting_items` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_enforce_senthur_tenant_guard()`](#fn-fn-trg-enforce-senthur-tenant-guard) | Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`). |
| 26 | `trg_field_posting_items_touch_updated_at` | `public.field_posting_items` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 27 | `trg_enforce_single_primary_bank` | `public.finance_bank_accounts` | `BEFORE` | `INSERT OR UPDATE OF is_primary` | `FOR EACH ROW` | `(new.is_primary = true)` | [`fn_trg_enforce_single_primary_bank()`](#fn-fn-trg-enforce-single-primary-bank) | Ensures each finance company has at most one primary settlement bank account (`is_primary = true`) in `finance_bank_accounts`. |
| 28 | `trg_hl_charge_batches_assign_doc_no` | `public.hl_charge_batches` | `BEFORE` | `INSERT` | `FOR EACH ROW` | None | [`fn_trg_assign_doc_number()`](#fn-fn-trg-assign-doc-number) | Shared `BEFORE INSERT` trigger function that auto-assigns sequential tenant document numbers for 6 ledger/receipt/batch tables via `fn_next_tenant_doc_number`. |
| 29 | `trg_hl_charge_batches_tenant_guard` | `public.hl_charge_batches` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_enforce_senthur_tenant_guard()`](#fn-fn-trg-enforce-senthur-tenant-guard) | Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`). |
| 30 | `trg_hl_charge_batches_touch_updated_at` | `public.hl_charge_batches` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 31 | `trg_hl_charge_items_tenant_guard` | `public.hl_charge_items` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_enforce_senthur_tenant_guard()`](#fn-fn-trg-enforce-senthur-tenant-guard) | Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`). |
| 32 | `trg_hl_charge_items_touch_updated_at` | `public.hl_charge_items` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 33 | `trg_loan_app_stage_log` | `public.loan_applications` | `AFTER` | `UPDATE OF status` | `FOR EACH ROW` | None | [`fn_trg_log_loan_app_stage()`](#fn-fn-trg-log-loan-app-stage) | Automatically logs every `loan_applications.status` transition into `loan_application_stage_history` so the Customer App can display a real-time Application Process timeline. |
| 34 | `trg_loan_applications_preloan_guard` | `public.loan_applications` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_guard_loan_application()`](#fn-fn-trg-guard-loan-application) | Critical pre-loan integrity trigger on `loan_applications` enforcing strict approval-before-conversion rules, terminal-state immutability, automatic decision timestamps, and same-tenant reference checks. |
| 35 | `trg_loan_applications_touch_updated_at` | `public.loan_applications` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |
| 36 | `trg_payments_pi_sync` | `public.payments` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_payments_pi_sync()`](#fn-fn-trg-payments-pi-sync) | Database-enforced invariant trigger on `payments` guaranteeing `principal_amount >= 0`, `interest_amount >= 0`, and `principal_amount + interest_amount = amount` on every `INSERT` and `UPDATE`. |
| 37 | `trg_block_permissions_truncate` | `public.permissions` | `BEFORE` | `TRUNCATE` | `FOR EACH STATEMENT` | None | [`fn_trg_block_rbac_truncate()`](#fn-fn-trg-block-rbac-truncate) | Statement-level safety trigger blocking `TRUNCATE` on core RBAC tables (`roles`, `permissions`, `role_permissions`). |
| 38 | `trg_permissions_touch_updated_at` | `public.permissions` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_rbac_touch_updated_at()`](#fn-fn-trg-rbac-touch-updated-at) | Sets `NEW.updated_at := CURRENT_TIMESTAMP` on `roles` and `permissions` updates with hardened `search_path`. |
| 39 | `trg_track_ptp_broken` | `public.promise_to_pay` | `BEFORE` | `UPDATE OF ptp_status` | `FOR EACH ROW` | None | [`fn_trg_track_ptp_broken()`](#fn-fn-trg-track-ptp-broken) | Automatically increments `promise_to_pay.broken_count` by 1 whenever a PTP transitions into `'broken'` status. |
| 40 | `trg_block_role_permissions_truncate` | `public.role_permissions` | `BEFORE` | `TRUNCATE` | `FOR EACH STATEMENT` | None | [`fn_trg_block_rbac_truncate()`](#fn-fn-trg-block-rbac-truncate) | Statement-level safety trigger blocking `TRUNCATE` on core RBAC tables (`roles`, `permissions`, `role_permissions`). |
| 41 | `trg_bump_role_perm_version` | `public.role_permissions` | `AFTER` | `INSERT OR DELETE OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_bump_role_perm_version()`](#fn-fn-trg-bump-role-perm-version) | Increments `roles.permissions_version` and updates `roles.updated_at` whenever a `role_permissions` mapping is inserted, updated, or deleted. |
| 42 | `trg_protect_owner_role_permissions` | `public.role_permissions` | `BEFORE` | `DELETE OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_protect_owner_role_permissions()`](#fn-fn-trg-protect-owner-role-permissions) | Prevents deleting or altering permissions attached to the locked system owner role (`00000000-0000-4000-8000-000000000001`). |
| 43 | `trg_block_roles_truncate` | `public.roles` | `BEFORE` | `TRUNCATE` | `FOR EACH STATEMENT` | None | [`fn_trg_block_rbac_truncate()`](#fn-fn-trg-block-rbac-truncate) | Statement-level safety trigger blocking `TRUNCATE` on core RBAC tables (`roles`, `permissions`, `role_permissions`). |
| 44 | `trg_protect_system_roles` | `public.roles` | `BEFORE` | `DELETE OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_protect_system_roles()`](#fn-fn-trg-protect-system-roles) | Protects system roles (`is_system_role = true`) in `public.roles` from deletion, deactivation, slug mutation, or ownership changes. |
| 45 | `trg_roles_touch_updated_at` | `public.roles` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_rbac_touch_updated_at()`](#fn-fn-trg-rbac-touch-updated-at) | Sets `NEW.updated_at := CURRENT_TIMESTAMP` on `roles` and `permissions` updates with hardened `search_path`. |
| 46 | `trg_sub_due_parent_status_sync` | `public.sub_due` | `AFTER` | `INSERT OR DELETE OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_sub_due_parent_status_sync()`](#fn-fn-trg-sub-due-parent-status-sync) | Automatically recomputes and synchronizes parent `payments.status` (`paid` / `partial` / `pending`) whenever any `sub_due` partial-settlement row is inserted, updated, moved, or deleted. |
| 47 | `trg_sub_due_pi_sync` | `public.sub_due` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_sub_due_pi_sync()`](#fn-fn-trg-sub-due-pi-sync) | Database-enforced invariant trigger on `sub_due` guaranteeing `principal_amount + interest_amount = paid_amount` while factoring in interest already collected on the parent `payments` row and sibling `sub_due` rows. |
| 48 | `trg_uac_sync_and_tenant_guard` | `public.user_allowed_companies` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_uac_sync_and_tenant_guard()`](#fn-fn-trg-uac-sync-and-tenant-guard) | Synchronizes legacy `user_allowed_companies.role` enum with `role_id` and blocks assigning custom roles belonging to another finance company. |
| 49 | `trg_vehicle_custody_records_closed_guard` | `public.vehicle_custody_records` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_guard_closed_record_mutation()`](#fn-fn-trg-guard-closed-record-mutation) | Immutability guard preventing post-closure edits on `deposit_ledgers`, `binding_loan_ledgers`, `bad_debt_records`, and `vehicle_custody_records`. |
| 50 | `trg_vehicle_custody_records_tenant_guard` | `public.vehicle_custody_records` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_enforce_senthur_tenant_guard()`](#fn-fn-trg-enforce-senthur-tenant-guard) | Multi-table `BEFORE INSERT OR UPDATE` tenant isolation trigger enforcing strict same-`finance_id` consistency across foreign references on 9 financial operations tables (`deposit_ledgers`, `deposit_receipts`, `binding_loan_ledgers`, `binding_loan_receipts`, `field_posting_items`, `hl_charge_batches`, `hl_charge_items`, `bad_debt_records`, `vehicle_custody_records`). |
| 51 | `trg_vehicle_custody_records_touch_updated_at` | `public.vehicle_custody_records` | `BEFORE` | `UPDATE` | `FOR EACH ROW` | None | [`fn_trg_touch_updated_at()`](#fn-fn-trg-touch-updated-at) | Generic `BEFORE UPDATE` timestamp refresher setting `NEW.updated_at := CURRENT_TIMESTAMP` across 11 operational tables. |

### 5.2 `Autofinex_account_schema.sql` — Double-Entry Accounting & Ledger Balance Triggers (2 Triggers)

| # | Trigger Name | Table | Timing | Event(s) | Granularity & Transition Tables | `WHEN` Condition | Referenced Function | Behavior Summary |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `trg_update_ledger_balance_after_insert` | `public.acc_voucher_entries` | `AFTER` | `INSERT` | `FOR EACH ROW` | None | [`fn_trg_update_ledger_balance_after_insert()`](#fn-fn-trg-update-ledger-balance-after-insert) | Automatically accumulates Debit (`period_dr`) and Credit (`period_cr`) totals in `acc_ledger_balances` immediately when a double-entry line is inserted into `acc_voucher_entries`. |
| 2 | `trg_voucher_entry_balance_check` | `public.acc_voucher_entries` | `AFTER` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_voucher_entry_balance_check()`](#fn-fn-trg-voucher-entry-balance-check) | Enforces double-entry balance (`|SUM(Dr) - SUM(Cr)| <= 0.01`) on `acc_voucher_entries` whenever the parent voucher is in `'Posted'` status. |

### 5.3 `AutoFinex_ai_voice_schema.sql` — AI Voice Telecalling & Cross-File State Reconciliation Triggers (19 Triggers)

| # | Trigger Name | Table | Timing | Event(s) | Granularity & Transition Tables | `WHEN` Condition | Referenced Function | Behavior Summary |
| :-: | :--- | :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `trg_voice_call_log_after_insert` | `public.ai_telecalling_call_logs` | `AFTER` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_voice_call_log_after_insert()`](#fn-fn-trg-voice-call-log-after-insert) | Trigger on `ai_telecalling_call_logs` that explodes call transcript turns into `ai_messages` and updates call counters in `voice_customer_memory`. |
| 2 | `trg_voice_call_log_before_insert` | `public.ai_telecalling_call_logs` | `BEFORE` | `INSERT OR UPDATE` | `FOR EACH ROW` | None | [`fn_trg_voice_call_log_before_insert()`](#fn-fn-trg-voice-call-log-before-insert) | Pre-insert/update trigger on `ai_telecalling_call_logs` that computes `total_tokens` floor and auto-creates a parent `ai_conversations` record whenever a transcript is present without a `conversation_id`. |
| 3 | `trg_voice_contact_normalize` | `public.contacts` | `BEFORE` | `INSERT OR UPDATE OF number, is_dnc` | `FOR EACH ROW` | None | [`fn_trg_voice_contact_normalize()`](#fn-fn-trg-voice-contact-normalize) | Trigger on `contacts` that auto-populates `phone_e164` from `number` and stamps `dnc_updated_at` whenever `is_dnc` is enabled. |
| 4 | `trg_voice_contact_sync_lead_ins` | `public.contacts` | `AFTER` | `INSERT` | `FOR EACH STATEMENT`<br>Referencing: `NEW TABLE AS new_rows` | None | [`fn_trg_voice_contact_sync_lead_ins()`](#fn-fn-trg-voice-contact-sync-lead-ins) | Statement-level `AFTER INSERT` trigger on `contacts` that reconciles Voice AI lead state for all inserted customers via transition table `new_rows`. |
| 5 | `trg_voice_contact_sync_lead_upd` | `public.contacts` | `AFTER` | `UPDATE` | `FOR EACH STATEMENT`<br>Referencing: `OLD TABLE AS old_rows NEW TABLE AS new_rows` | None | [`fn_trg_voice_contact_sync_lead_upd()`](#fn-fn-trg-voice-contact-sync-lead-upd) | Statement-level `AFTER UPDATE` trigger on `contacts` that reconciles Voice AI leads whenever `number` or `is_dnc` changes. |
| 6 | `trg_voice_reconcile_on_customer_status` | `public.customers` | `AFTER` | `UPDATE OF loan_status` | `FOR EACH ROW` | `(new.loan_status IS DISTINCT FROM old.loan_status)` | [`fn_trg_voice_reconcile_on_customer_status()`](#fn-fn-trg-voice-reconcile-on-customer-status) | Trigger on `customers.loan_status` changes (e.g., `active` -> `close` or `seized`) that immediately updates Voice AI suppression and lead state. |
| 7 | `trg_voice_reconcile_on_loan_del` | `public.loans` | `AFTER` | `DELETE` | `FOR EACH STATEMENT`<br>Referencing: `OLD TABLE AS old_rows` | None | [`fn_trg_voice_reconcile_on_loan_del()`](#fn-fn-trg-voice-reconcile-on-loan-del) | Statement-level `AFTER DELETE` trigger on `loans` reconciling affected customers' Voice AI state via `old_rows`. |
| 8 | `trg_voice_reconcile_on_loan_ins` | `public.loans` | `AFTER` | `INSERT` | `FOR EACH STATEMENT`<br>Referencing: `NEW TABLE AS new_rows` | None | [`fn_trg_voice_reconcile_on_loan_ins()`](#fn-fn-trg-voice-reconcile-on-loan-ins) | Statement-level `AFTER INSERT` trigger on `loans` reconciling newly created/converted loans in the Voice AI engine via `new_rows`. |
| 9 | `trg_voice_reconcile_on_loan_upd` | `public.loans` | `AFTER` | `UPDATE` | `FOR EACH STATEMENT`<br>Referencing: `OLD TABLE AS old_rows NEW TABLE AS new_rows` | None | [`fn_trg_voice_reconcile_on_loan_upd()`](#fn-fn-trg-voice-reconcile-on-loan-upd) | Statement-level `AFTER UPDATE` trigger on `loans` reconciling Voice AI state whenever any contractual loan term (`hp_amount`, `hp_date`, `due_date`, `due_month`, `interest_rate`, `due_amount`, `principle_part`, `interest_part`, `net_payable`, or `customer_id`) changes. |
| 10 | `trg_voice_reconcile_on_payment_del` | `public.payments` | `AFTER` | `DELETE` | `FOR EACH STATEMENT`<br>Referencing: `OLD TABLE AS old_rows` | None | [`fn_trg_voice_reconcile_on_payment_del()`](#fn-fn-trg-voice-reconcile-on-payment-del) | Statement-level `AFTER DELETE` trigger on `payments` reconciling affected customers' overdue balances and Voice AI leads. |
| 11 | `trg_voice_reconcile_on_payment_ins` | `public.payments` | `AFTER` | `INSERT` | `FOR EACH STATEMENT`<br>Referencing: `NEW TABLE AS new_rows` | None | [`fn_trg_voice_reconcile_on_payment_ins()`](#fn-fn-trg-voice-reconcile-on-payment-ins) | Statement-level `AFTER INSERT` trigger on `payments` that immediately reconciles PTP verification, cancels paid voice callbacks, and updates Voice AI leads. |
| 12 | `trg_voice_reconcile_on_payment_upd` | `public.payments` | `AFTER` | `UPDATE` | `FOR EACH STATEMENT`<br>Referencing: `OLD TABLE AS old_rows NEW TABLE AS new_rows` | None | [`fn_trg_voice_reconcile_on_payment_upd()`](#fn-fn-trg-voice-reconcile-on-payment-upd) | Statement-level `AFTER UPDATE` trigger on `payments` reconciling Voice AI state when `amount`, `status`, `payment_status`, or `customer_id` changes. |
| 13 | `trg_voice_ptp_after_status` | `public.promise_to_pay` | `AFTER` | `UPDATE OF ptp_status` | `FOR EACH ROW` | `((new.ptp_status IS DISTINCT FROM old.ptp_status) AND (new.ptp_status = ANY (ARRAY['paid'::ptp_status_enum, 'broken'::ptp_status_enum])))` | [`fn_trg_voice_ptp_after_status()`](#fn-fn-trg-voice-ptp-after-status) | Trigger on `promise_to_pay` status resolution (`'paid'` or `'broken'`) that updates `voice_customer_memory` kept/broken counters and escalates broken PTPs back into the AI calling queue. |
| 14 | `trg_voice_ptp_before_insert` | `public.promise_to_pay` | `BEFORE` | `INSERT` | `FOR EACH ROW` | None | [`fn_trg_voice_ptp_before_insert()`](#fn-fn-trg-voice-ptp-before-insert) | Pre-insert trigger on `promise_to_pay` that snapshots the customer's baseline paid total, detects partial promises, and supersedes older `'pending'` PTP rows. |
| 15 | `trg_voice_qr_paid_sync` | `public.qr_payment_requests` | `AFTER` | `UPDATE OF status` | `FOR EACH ROW` | `((new.status = 'paid'::qr_payment_status_enum) AND (old.status <> 'paid'::qr_payment_status_enum))` | [`fn_trg_voice_qr_paid_sync()`](#fn-fn-trg-voice-qr-paid-sync) | Trigger on `qr_payment_requests` that immediately reconciles Voice AI state when a QR payment transitions to `'paid'`. |
| 16 | `trg_voice_reconcile_on_sub_due_del` | `public.sub_due` | `AFTER` | `DELETE` | `FOR EACH STATEMENT`<br>Referencing: `OLD TABLE AS old_rows` | None | [`fn_trg_voice_reconcile_on_sub_due_del()`](#fn-fn-trg-voice-reconcile-on-sub-due-del) | Statement-level `AFTER DELETE` trigger on `sub_due` reconciling affected customers' Voice AI state. |
| 17 | `trg_voice_reconcile_on_sub_due_ins` | `public.sub_due` | `AFTER` | `INSERT` | `FOR EACH STATEMENT`<br>Referencing: `NEW TABLE AS new_rows` | None | [`fn_trg_voice_reconcile_on_sub_due_ins()`](#fn-fn-trg-voice-reconcile-on-sub-due-ins) | Statement-level `AFTER INSERT` trigger on `sub_due` reconciling Voice AI state when partial EMI top-ups are recorded. |
| 18 | `trg_voice_reconcile_on_sub_due_upd` | `public.sub_due` | `AFTER` | `UPDATE` | `FOR EACH STATEMENT`<br>Referencing: `OLD TABLE AS old_rows NEW TABLE AS new_rows` | None | [`fn_trg_voice_reconcile_on_sub_due_upd()`](#fn-fn-trg-voice-reconcile-on-sub-due-upd) | Statement-level `AFTER UPDATE` trigger on `sub_due` reconciling Voice AI state when `paid_amount`, `status`, or `customer_id` changes. |
| 19 | `trg_voice_suppression_sync` | `public.voice_contact_suppressions` | `AFTER` | `INSERT OR UPDATE OF status` | `FOR EACH ROW` | None | [`fn_trg_voice_suppression_sync()`](#fn-fn-trg-voice-suppression-sync) | Propagates authoritative DNC / opt-out rows in `voice_contact_suppressions` across `contacts.is_dnc`, `voice_callbacks`, and `ai_telecalling_leads`. |

---

## 6. Database Function & Trigger Verification Summary

- **Total Functions Documented:** `82` (`46` File 1 + `3` File 2 + `33` File 3) — 100% match with parsed SQL inventory.
- **Total Triggers Documented:** `72` (`51` File 1 + `2` File 2 + `19` File 3) — 100% match with parsed SQL inventory.
- **Orphan Trigger Functions:** `0` (all 42 trigger functions are bound to at least 1 active trigger).
- **Trigger Attachment Conflicts:** `0` (multiple triggers on `payments`, `sub_due`, `loans`, `customers`, `contacts`, and `promise_to_pay` execute in PostgreSQL alphabetical order per timing phase without conflict; `BEFORE` P&I triggers complete before `AFTER` status and Voice AI reconciliation triggers fire).
- **Commercial Plan Pricing Disclosed:** `None` (strictly omitted per handover security policy).
