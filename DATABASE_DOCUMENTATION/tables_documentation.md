# AutoFinex Complete Tables Documentation

Exhaustive schema specification for **every table** across all three AutoFinex PostgreSQL schema files:

- **File 1 (`AutoFinex_final_schema.sql`):** 100 tables
- **File 2 (`Autofinex_account_schema.sql`):** 27 tables
- **File 3 (`AutoFinex_ai_voice_schema.sql`):** 17 base/parent tables + 2 explicit default partition tables (`voice_call_summaries_default`, `voice_call_biometrics_default`)
- **Total:** **144 logical tables** (**146 `CREATE TABLE` statements** including explicit default partitions)

> **Documentation Accuracy Rule:** Column descriptions are included strictly where verifiable from SQL DDL, comments, constraints, triggers, functions, or inspected codebase flows. Where no explicit documentation exists in the source SQL, the description explicitly states `Not explicitly documented in source SQL.`

---

## Master Table Index

| # | Table | Schema | Source SQL File | Functional Module | Columns | Explicit FKs | RLS |
|---:|---|---|---|---|---:|---:|:---:|
| 1 | [`addresses`](#addresses) | `public` | `AutoFinex_final_schema.sql` | Borrower Profiles, KYC, Contacts & Locations | 16 | 0 | Yes |
| 2 | [`address_history`](#address-history) | `public` | `AutoFinex_final_schema.sql` | Borrower Profiles, KYC, Contacts & Locations | 6 | 1 | Yes |
| 3 | [`customer_accounts`](#customer-accounts) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 13 | 0 | No |
| 4 | [`app_payment_methods`](#app-payment-methods) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 10 | 1 | No |
| 5 | [`kyc_documents`](#kyc-documents) | `public` | `AutoFinex_final_schema.sql` | Borrower Profiles, KYC, Contacts & Locations | 19 | 0 | No |
| 6 | [`notification_settings`](#notification-settings) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 7 | 1 | No |
| 7 | [`notifications`](#notifications) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 9 | 1 | No |
| 8 | [`otp_verifications`](#otp-verifications) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 8 | 0 | No |
| 9 | [`owner`](#owner) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 20 | 1 | No |
| 10 | [`owner_whatsapp_settings`](#owner-whatsapp-settings) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 17 | 1 | No |
| 11 | [`permissions`](#permissions) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 11 | 0 | Yes |
| 12 | [`referrals`](#referrals) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 9 | 2 | No |
| 13 | [`rewards_ledger`](#rewards-ledger) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 9 | 1 | No |
| 14 | [`subscription_plans`](#subscription-plans) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 21 | 0 | No |
| 15 | [`owner_subscriptions`](#owner-subscriptions) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 22 | 2 | No |
| 16 | [`referral_campaigns`](#referral-campaigns) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 23 | 0 | No |
| 17 | [`owner_referrals`](#owner-referrals) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 21 | 5 | No |
| 18 | [`system_features`](#system-features) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 11 | 0 | No |
| 19 | [`owner_addons`](#owner-addons) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 23 | 3 | No |
| 20 | [`owner_features`](#owner-features) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 12 | 2 | No |
| 21 | [`plan_features`](#plan-features) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 5 | 2 | No |
| 22 | [`users`](#users) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 11 | 0 | Yes |
| 23 | [`agent_locations`](#agent-locations) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 11 | 1 | No |
| 24 | [`agent_login_sessions`](#agent-login-sessions) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 22 | 1 | No |
| 25 | [`finance_detail`](#finance-detail) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 32 | 3 | Yes |
| 26 | [`owner_rewards_ledger`](#owner-rewards-ledger) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 15 | 5 | No |
| 27 | [`agent_area_allocations`](#agent-area-allocations) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 10 | 3 | No |
| 28 | [`bank_accounts`](#bank-accounts) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 10 | 2 | Yes |
| 29 | [`cash_variance_records`](#cash-variance-records) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 12 | 3 | No |
| 30 | [`deposit_ledgers`](#deposit-ledgers) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 24 | 8 | Yes |
| 31 | [`deposit_receipts`](#deposit-receipts) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 17 | 6 | Yes |
| 32 | [`field_posting_batches`](#field-posting-batches) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 10 | 4 | Yes |
| 33 | [`finance_bank_accounts`](#finance-bank-accounts) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 12 | 1 | No |
| 34 | [`finance_branding_assets`](#finance-branding-assets) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 13 | 1 | No |
| 35 | [`godowns`](#godowns) | `public` | `AutoFinex_final_schema.sql` | Vehicle Inventory, Marketplace & Recovery | 11 | 2 | No |
| 36 | [`hl_charge_batches`](#hl-charge-batches) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 14 | 6 | Yes |
| 37 | [`ocr_batches`](#ocr-batches) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 12 | 2 | No |
| 38 | [`ocr_jobs`](#ocr-jobs) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 27 | 2 | No |
| 39 | [`office_expenses`](#office-expenses) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 10 | 1 | Yes |
| 40 | [`qr_login_sessions`](#qr-login-sessions) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 11 | 2 | No |
| 41 | [`recent_activity`](#recent-activity) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 8 | 1 | No |
| 42 | [`refresh_tokens`](#refresh-tokens) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 11 | 2 | No |
| 43 | [`roles`](#roles) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 15 | 5 | Yes |
| 44 | [`agent_invitations`](#agent-invitations) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 22 | 5 | No |
| 45 | [`agent_invitation_redemptions`](#agent-invitation-redemptions) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 7 | 5 | No |
| 46 | [`finance_settings`](#finance-settings) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 83 | 6 | Yes |
| 47 | [`role_permissions`](#role-permissions) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 3 | 2 | Yes |
| 48 | [`rsp_bank_master`](#rsp-bank-master) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 13 | 1 | No |
| 49 | [`staff_payroll_records`](#staff-payroll-records) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 28 | 3 | No |
| 50 | [`staff_salary_advances`](#staff-salary-advances) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 15 | 3 | No |
| 51 | [`staff_salary_structures`](#staff-salary-structures) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 18 | 2 | No |
| 52 | [`support_tickets`](#support-tickets) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 14 | 4 | No |
| 53 | [`tenant_document_counters`](#tenant-document-counters) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 4 | 1 | Yes |
| 54 | [`idempotency_keys`](#idempotency-keys) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 9 | 1 | Yes |
| 55 | [`user_allowed_companies`](#user-allowed-companies) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 12 | 3 | Yes |
| 56 | [`users_details`](#users-details) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 20 | 2 | Yes |
| 57 | [`vehicle_info`](#vehicle-info) | `public` | `AutoFinex_final_schema.sql` | Vehicle Inventory, Marketplace & Recovery | 16 | 0 | Yes |
| 58 | [`vehicle_detail`](#vehicle-detail) | `public` | `AutoFinex_final_schema.sql` | Vehicle Inventory, Marketplace & Recovery | 27 | 2 | Yes |
| 59 | [`customers`](#customers) | `public` | `AutoFinex_final_schema.sql` | Borrower Profiles, KYC, Contacts & Locations | 22 | 2 | Yes |
| 60 | [`binding_loan_ledgers`](#binding-loan-ledgers) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 28 | 9 | Yes |
| 61 | [`binding_loan_receipts`](#binding-loan-receipts) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 18 | 6 | Yes |
| 62 | [`contacts`](#contacts) | `public` | `AutoFinex_final_schema.sql` | Borrower Profiles, KYC, Contacts & Locations | 10 | 2 | Yes |
| 63 | [`customer_agent_assignments`](#customer-agent-assignments) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 13 | 4 | Yes |
| 64 | [`assignment_history`](#assignment-history) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 14 | 5 | No |
| 65 | [`customer_live_locations`](#customer-live-locations) | `public` | `AutoFinex_final_schema.sql` | Borrower Profiles, KYC, Contacts & Locations | 17 | 1 | No |
| 66 | [`guardians`](#guardians) | `public` | `AutoFinex_final_schema.sql` | Borrower Profiles, KYC, Contacts & Locations | 12 | 2 | No |
| 67 | [`history_entries`](#history-entries) | `public` | `AutoFinex_final_schema.sql` | Borrower Profiles, KYC, Contacts & Locations | 9 | 2 | No |
| 68 | [`loans`](#loans) | `public` | `AutoFinex_final_schema.sql` | Loan Applications, Origination & Lifecycle | 31 | 4 | Yes |
| 69 | [`auto_debit_mandates`](#auto-debit-mandates) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 11 | 3 | No |
| 70 | [`bad_debt_records`](#bad-debt-records) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 18 | 8 | Yes |
| 71 | [`delivery_checklist`](#delivery-checklist) | `public` | `AutoFinex_final_schema.sql` | Loan Applications, Origination & Lifecycle | 6 | 1 | No |
| 72 | [`documents`](#documents) | `public` | `AutoFinex_final_schema.sql` | Loan Applications, Origination & Lifecycle | 8 | 2 | No |
| 73 | [`loan_applications`](#loan-applications) | `public` | `AutoFinex_final_schema.sql` | Loan Applications, Origination & Lifecycle | 73 | 10 | No |
| 74 | [`loan_application_stage_history`](#loan-application-stage-history) | `public` | `AutoFinex_final_schema.sql` | Loan Applications, Origination & Lifecycle | 7 | 2 | No |
| 75 | [`loan_cancellations`](#loan-cancellations) | `public` | `AutoFinex_final_schema.sql` | Loan Applications, Origination & Lifecycle | 11 | 2 | No |
| 76 | [`loan_terms_agreements`](#loan-terms-agreements) | `public` | `AutoFinex_final_schema.sql` | Loan Applications, Origination & Lifecycle | 9 | 2 | No |
| 77 | [`mob_customers`](#mob-customers) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 7 | 3 | No |
| 78 | [`mobile_app_payment`](#mobile-app-payment) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 16 | 2 | No |
| 79 | [`mobile_down_payment`](#mobile-down-payment) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 16 | 3 | No |
| 80 | [`payments`](#payments) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 32 | 4 | Yes |
| 81 | [`auto_debit_execution_logs`](#auto-debit-execution-logs) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 15 | 3 | No |
| 82 | [`penalties`](#penalties) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 9 | 2 | Yes |
| 83 | [`promise_to_pay`](#promise-to-pay) | `public` | `AutoFinex_final_schema.sql` | Loan Applications, Origination & Lifecycle | 24 | 6 | Yes |
| 84 | [`provider_reviews`](#provider-reviews) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 9 | 3 | No |
| 85 | [`ptp_follow_ups`](#ptp-follow-ups) | `public` | `AutoFinex_final_schema.sql` | Loan Applications, Origination & Lifecycle | 7 | 2 | No |
| 86 | [`qr_payment_requests`](#qr-payment-requests) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 20 | 6 | No |
| 87 | [`receipts`](#receipts) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 6 | 2 | No |
| 88 | [`seizing_vehicle`](#seizing-vehicle) | `public` | `AutoFinex_final_schema.sql` | Vehicle Inventory, Marketplace & Recovery | 14 | 4 | Yes |
| 89 | [`field_posting_items`](#field-posting-items) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 16 | 7 | Yes |
| 90 | [`hl_charge_items`](#hl-charge-items) | `public` | `AutoFinex_final_schema.sql` | Non-EMI Lending, Deposits, Field Postings & OCR | 13 | 5 | Yes |
| 91 | [`staff_customer_visits`](#staff-customer-visits) | `public` | `AutoFinex_final_schema.sql` | Staff, Field Agents, Attendance & Payroll | 13 | 2 | No |
| 92 | [`sub_due`](#sub-due) | `public` | `AutoFinex_final_schema.sql` | Payments, Settlements, Mandates & Receipts | 24 | 4 | Yes |
| 93 | [`vehicle_assured`](#vehicle-assured) | `public` | `AutoFinex_final_schema.sql` | Vehicle Inventory, Marketplace & Recovery | 8 | 3 | No |
| 94 | [`vehicle_custody_records`](#vehicle-custody-records) | `public` | `AutoFinex_final_schema.sql` | Vehicle Inventory, Marketplace & Recovery | 16 | 6 | Yes |
| 95 | [`vehicle_expenses`](#vehicle-expenses) | `public` | `AutoFinex_final_schema.sql` | Vehicle Inventory, Marketplace & Recovery | 8 | 2 | Yes |
| 96 | [`vehicle_media`](#vehicle-media) | `public` | `AutoFinex_final_schema.sql` | Vehicle Inventory, Marketplace & Recovery | 11 | 2 | No |
| 97 | [`wishlist`](#wishlist) | `public` | `AutoFinex_final_schema.sql` | Customer Identity, Auth & App Engagement | 4 | 2 | No |
| 98 | [`app_release_policy`](#app-release-policy) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 8 | 0 | No |
| 99 | [`platform_settings`](#platform-settings) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 4 | 0 | No |
| 100 | [`admin_activity_logs`](#admin-activity-logs) | `public` | `AutoFinex_final_schema.sql` | Finance Company, Subscriptions, RBAC & Platform | 9 | 0 | No |
| 101 | [`acc_audit_log`](#acc-audit-log) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 12 | 1 | No |
| 102 | [`acc_cost_centres`](#acc-cost-centres) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 10 | 3 | No |
| 103 | [`acc_financial_years`](#acc-financial-years) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 9 | 1 | No |
| 104 | [`acc_group_master`](#acc-group-master) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 9 | 1 | Yes |
| 105 | [`acc_ledger_groups`](#acc-ledger-groups) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 21 | 5 | Yes |
| 106 | [`acc_ledgers`](#acc-ledgers) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 34 | 5 | Yes |
| 107 | [`acc_ledger_balances`](#acc-ledger-balances) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 11 | 2 | No |
| 108 | [`acc_ledger_bank_config`](#acc-ledger-bank-config) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 10 | 2 | No |
| 109 | [`acc_ledger_banking`](#acc-ledger-banking) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 16 | 2 | No |
| 110 | [`acc_ledger_banking_txn_types`](#acc-ledger-banking-txn-types) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 5 | 2 | No |
| 111 | [`acc_ledger_billwise`](#acc-ledger-billwise) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 10 | 2 | No |
| 112 | [`acc_ledger_cheque_books`](#acc-ledger-cheque-books) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 11 | 2 | No |
| 113 | [`acc_ledger_loan_config`](#acc-ledger-loan-config) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 10 | 3 | No |
| 114 | [`acc_ledger_mailing`](#acc-ledger-mailing) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 26 | 2 | No |
| 115 | [`acc_ledger_statutory`](#acc-ledger-statutory) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 13 | 2 | No |
| 116 | [`acc_ledger_tax`](#acc-ledger-tax) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 19 | 2 | No |
| 117 | [`acc_ledger_tax_config`](#acc-ledger-tax-config) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 40 | 3 | No |
| 118 | [`acc_ledger_txn_type_config`](#acc-ledger-txn-type-config) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 28 | 2 | No |
| 119 | [`acc_voucher_groups`](#acc-voucher-groups) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 9 | 1 | No |
| 120 | [`acc_voucher_types`](#acc-voucher-types) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 18 | 1 | No |
| 121 | [`acc_voucher_type_fy_counters`](#acc-voucher-type-fy-counters) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 5 | 2 | Yes |
| 122 | [`acc_vouchers`](#acc-vouchers) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 34 | 8 | Yes |
| 123 | [`acc_bill_references`](#acc-bill-references) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 17 | 3 | No |
| 124 | [`acc_voucher_entries`](#acc-voucher-entries) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 13 | 3 | Yes |
| 125 | [`gst_document_counters`](#gst-document-counters) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 5 | 1 | No |
| 126 | [`loan_charge_invoices`](#loan-charge-invoices) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 42 | 9 | No |
| 127 | [`loan_charge_invoice_items`](#loan-charge-invoice-items) | `public` | `Autofinex_account_schema.sql` | Double-Entry Accounting & GST Invoicing | 15 | 2 | No |
| 128 | [`ai_call_queue_batches`](#ai-call-queue-batches) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 14 | 1 | Yes |
| 129 | [`ai_conversations`](#ai-conversations) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 14 | 4 | No |
| 130 | [`ai_customer_memory`](#ai-customer-memory) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 11 | 3 | Yes |
| 131 | [`ai_messages`](#ai-messages) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 8 | 1 | No |
| 132 | [`ai_settings`](#ai-settings) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 13 | 2 | Yes |
| 133 | [`ai_telecalling_leads`](#ai-telecalling-leads) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 33 | 5 | Yes |
| 134 | [`ai_telecalling_call_logs`](#ai-telecalling-call-logs) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 49 | 6 | Yes |
| 135 | [`ai_call_queue_items`](#ai-call-queue-items) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 19 | 5 | Yes |
| 136 | [`voice_call_summaries`](#voice-call-summaries) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 21 | 5 | Yes |
| 137 | [`voice_callbacks`](#voice-callbacks) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 21 | 5 | Yes |
| 138 | [`voice_contact_suppressions`](#voice-contact-suppressions) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 15 | 4 | Yes |
| 139 | [`voice_customer_memory`](#voice-customer-memory) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 22 | 4 | Yes |
| 140 | [`voice_outbox_events`](#voice-outbox-events) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 16 | 1 | Yes |
| 141 | [`voice_speaker_profiles`](#voice-speaker-profiles) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 20 | 3 | Yes |
| 142 | [`voice_call_biometrics`](#voice-call-biometrics) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 19 | 4 | Yes |
| 143 | [`ai_voice_pricing_rates`](#ai-voice-pricing-rates) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 8 | 0 | No |
| 144 | [`ai_voice_usage_monthly`](#ai-voice-usage-monthly) | `public` | `AutoFinex_ai_voice_schema.sql` | AI Assistant, Telecalling & Voice AI | 20 | 2 | No |

---

## Part 1: Core Application Schema Tables (`AutoFinex_final_schema.sql` — 100 Tables)

### `addresses`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Borrower Profiles, KYC, Contacts & Locations
- **Purpose:** Normalized postal address and GPS coordinate storage shared across customers, guardians, finance offices, users, and loan applications.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `house_no` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `street` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `street_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `village` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `land_mark` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `address` | `character varying(225)` | YES | `` | — | Not explicitly documented in source SQL. |
| `city` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `district` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `state` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `pincode` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `location` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `latitude` | `numeric(10,7)` | YES | `` | — | GPS latitude coordinate (`NUMERIC(10,7)`). |
| `longitude` | `numeric(10,7)` | YES | `` | — | GPS longitude coordinate (`NUMERIC(10,7)`). |
| `label` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`addresses_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (9):**
  - `idx_addresses_city`: `BTREE` on `(city)`
  - `idx_addresses_created_at`: `BTREE` on `(created_at)`
  - `idx_addresses_district`: `BTREE` on `(district)`
  - `idx_addresses_pincode`: `BTREE` on `(pincode)`
  - `idx_addresses_state`: `BTREE` on `(state)`
  - `idx_addresses_state_city`: `BTREE` on `(state, city)`
  - `idx_addresses_village`: `BTREE` on `(village)`
  - `idx_ft_address`: `GIN` on `(to_tsvector('simple'::regconfig, (COALESCE(address, ''::character varying))::text))`
  - `idx_ft_city_district`: `GIN` on `(to_tsvector('simple'::regconfig, (((COALESCE(city, ''::character varying))::text || ' '::text) || (COALESCE(district, ''::character varying))::text)))`
- **ENUM Usage:** None
- **Related Tables:** Referenced by: `address_history`, `binding_loan_ledgers`, `deposit_ledgers`, `finance_detail`, `loan_applications`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_guard_loan_application()`

### `address_history`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Borrower Profiles, KYC, Contacts & Locations
- **Purpose:** Polymorphic current and historical mapping between entities (`address_entity_type_enum`) and `addresses`.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `entity_type` | `address_entity_type_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `entity_id` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `address_id` | `uuid` | NO | — | FK -> `addresses(id)` | Not explicitly documented in source SQL. |
| `is_current` | `smallint` | YES | `1` | — | Not explicitly documented in source SQL. |
| `changed_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`address_history_pkey`)
- **Foreign Keys:**
  - `fk_address_history_address`: `(address_id)` -> `public.addresses(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (6):**
  - `idx_ah_address_id`: `BTREE` on `(address_id)`
  - `idx_ah_changed_at`: `BTREE` on `(changed_at)`
  - `idx_ah_entity_address`: `BTREE` on `(entity_type, entity_id, address_id)`
  - `idx_ah_entity_type_id`: `BTREE` on `(entity_type, entity_id)`
  - `idx_ah_is_current`: `BTREE` on `(is_current)`
  - `idx_ah_entity_current_partial`: `BTREE` on `(entity_type, entity_id)` `WHERE is_current = 1`
- **ENUM Usage:** `entity_type` -> [`address_entity_type_enum`](./enums_documentation.md#address-entity-type-enum)
- **Related Tables:** References: `addresses`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_loan_application()`

### `customer_accounts`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Global Customer Mobile App user account keyed by unique mobile number, holding profile flags and push/GPS/biometric consent.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `mobile_number` | `character varying(15)` | NO | — | — | Unique customer mobile number used for OTP-first authentication. |
| `country_code` | `character varying(5)` | NO | `'+91'::character varying` | — | Dialing prefix (defaults to `'+91'`). |
| `full_name` | `character varying(100)` | YES | `` | — | Customer display name on the mobile app profile. |
| `email` | `character varying(150)` | YES | `` | — | Customer email address. |
| `dob` | `date` | YES | — | — | Customer date of birth. |
| `is_profile_complete` | `boolean` | NO | `false` | — | Flag indicating whether customer profile onboarding is complete. |
| `push_notifications_consent` | `boolean` | NO | `false` | — | Explicit customer consent for mobile push notifications. |
| `location_tracking_consent` | `boolean` | NO | `false` | — | Explicit customer consent required before enabling live GPS location tracking. |
| `biometric_lock_enabled` | `boolean` | NO | `false` | — | Whether customer enabled device biometric/MPIN unlock for persistent sessions. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`customer_accounts_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:**
  - `CONSTRAINT customer_accounts_mobile_number_key UNIQUE (mobile_number)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_customer_accounts_active`: `BTREE` on `(is_active)`
- **ENUM Usage:** None
- **Related Tables:** Referenced by: `ai_conversations`, `ai_customer_memory`, `app_payment_methods`, `auto_debit_mandates`, `documents`, `loan_applications`, `mob_customers`, `mobile_down_payment`, `notification_settings`, `notifications`, `provider_reviews`, `qr_login_sessions`, `referrals`, `refresh_tokens`, `rewards_ledger`, `support_tickets`, `wishlist`
- **Triggers:** None
- **Referenced by Functions:** None

### `app_payment_methods`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Customer App saved/tokenized payment instruments (UPI, cards, net banking, bank transfer, AutoPay) per `customer_account_id`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `method_type` | `online_pay_method_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `gateway_token` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `display_label` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `masked_identifier` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `issuer_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_default` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`app_payment_methods_pkey`)
- **Foreign Keys:**
  - `fk_apm_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT app_payment_methods_customer_account_id_gateway_token_key UNIQUE (customer_account_id, gateway_token)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_apm_account`: `BTREE` on `(customer_account_id)`
- **ENUM Usage:** `method_type` -> [`online_pay_method_enum`](./enums_documentation.md#online-pay-method-enum)
- **Related Tables:** References: `customer_accounts`; Referenced by: `auto_debit_mandates`
- **Triggers:** None
- **Referenced by Functions:** None

### `kyc_documents`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Borrower Profiles, KYC, Contacts & Locations
- **Purpose:** Polymorphic KYC document, customer/guardian/vehicle photo, and digital signature storage with verification workflow.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `entity_type` | `kyc_entity_type_enum` | NO | — | — | Owning entity category (`kyc_entity_type_enum`: `customer`, `guardian`, `co_applicant`, `new_customer`, `finance`, `user`). |
| `entity_id` | `character varying(50)` | NO | — | — | String-encoded UUID of the owning entity (e.g., `loan_applications.id` for `new_customer`, `customers.id` for `customer`). |
| `document_type` | `kyc_document_type_enum` | NO | — | — | Document/media category (`kyc_document_type_enum`, including `customer_photo`, `signature`, `aadhar_card`, `pan_card`, `income_proof`, etc.). |
| `side` | `kyc_document_side_enum` | NO | `'single'::kyc_document_side_enum` | — | Document side (`front`/`back` required for `aadhar_card`, `driving_license`, `voter_id`; `single` required for all other types by `chk_kycdocs_side_valid`). |
| `file_name` | `character varying(255)` | YES | — | — | Not explicitly documented in source SQL. |
| `file_path` | `text` | NO | — | — | Object storage key or path for the uploaded file. |
| `file_size` | `bigint` | YES | — | — | Not explicitly documented in source SQL. |
| `mime_type` | `character varying(100)` | YES | — | — | Not explicitly documented in source SQL. |
| `uploaded_by` | `character varying(100)` | YES | — | — | Not explicitly documented in source SQL. |
| `uploaded_by_type` | `kyc_uploader_type_enum` | NO | `'staff'::kyc_uploader_type_enum` | — | Uploader source (`'staff'` or `'customer_app'`). |
| `uploaded_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `is_current` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `verification_status` | `kyc_verification_status_enum` | NO | `'pending'::kyc_verification_status_enum` | — | Staff KYC review status (`'pending'`, `'verified'`, `'rejected'`). |
| `verified_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `verified_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `rejection_reason` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `remarks` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`kyc_documents_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_kycdocs_side_valid CHECK ((((document_type = ANY (ARRAY['aadhar_card'::kyc_document_type_enum, 'driving_license'::kyc_document_type_enum, 'voter_id'::kyc_document_type_enum])) AND (side = ANY (ARRAY['front'::kyc_document_side_enum, 'back'::kyc_document_side_enum]))) OR ((document_type <> ALL (ARRAY['aadhar_card'::kyc_document_type_enum, 'driving_license'::kyc_document_type_enum, 'voter_id'::kyc_document_type_enum])) AND (side = 'single'::kyc_document_side_enum))))`
- **Indexes (9):**
  - `idx_kycdocs_entity`: `BTREE` on `(entity_type, entity_id)`
  - `idx_kycdocs_entity_current`: `BTREE` on `(entity_type, entity_id, is_current)`
  - `idx_kycdocs_type`: `BTREE` on `(document_type)`
  - `idx_kycdocs_type_side`: `BTREE` on `(document_type, side)`
  - `idx_kycdocs_uploaded_at`: `BTREE` on `(uploaded_at)`
  - `idx_kycdocs_uploader_type`: `BTREE` on `(uploaded_by_type)`
  - `idx_kycdocs_verification`: `BTREE` on `(verification_status)`
  - `ux_kycdocs_one_current`: UNIQUE `BTREE` on `(entity_type, entity_id, document_type, side)` `WHERE (is_current = true)`
  - `idx_kycdocs_entity_current_type_date`: `BTREE` on `(entity_type, entity_id, document_type, uploaded_at DESC)` `WHERE is_current = true`
- **ENUM Usage:** `entity_type` -> [`kyc_entity_type_enum`](./enums_documentation.md#kyc-entity-type-enum), `document_type` -> [`kyc_document_type_enum`](./enums_documentation.md#kyc-document-type-enum), `side` -> [`kyc_document_side_enum`](./enums_documentation.md#kyc-document-side-enum), `uploaded_by_type` -> [`kyc_uploader_type_enum`](./enums_documentation.md#kyc-uploader-type-enum), `verification_status` -> [`kyc_verification_status_enum`](./enums_documentation.md#kyc-verification-status-enum)
- **Related Tables:** None (no explicit FKs)
- **Triggers:** None
- **Referenced by Functions:** None
- **Determinable Business Rules:**
  - `chk_kycdocs_side_valid` requires `side IN ('front', 'back')` for `aadhar_card`, `driving_license`, `voter_id`, and `side = 'single'` for all other document types (including `signature` and photos).

### `notification_settings`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Per-customer-account channel preferences for SMS, WhatsApp, email, and push notifications.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `sms_enabled` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `whatsapp_enabled` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `email_enabled` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `push_enabled` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`notification_settings_pkey`)
- **Foreign Keys:**
  - `fk_notifsettings_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT notification_settings_customer_account_id_key UNIQUE (customer_account_id)`
- **Check Constraints:** None
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** References: `customer_accounts`
- **Triggers:** None
- **Referenced by Functions:** None

### `notifications`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Customer Mobile App in-app notification inbox (EMI reminders, payment success, loan updates, promotions, documents, referrals).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `type` | `notification_type_enum` | NO | `'system'::notification_type_enum` | — | Not explicitly documented in source SQL. |
| `title` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `body` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `deep_link` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_read` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `read_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`notifications_pkey`)
- **Foreign Keys:**
  - `fk_notif_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_notif_account_unread`: `BTREE` on `(customer_account_id, is_read, created_at DESC)`
- **ENUM Usage:** `type` -> [`notification_type_enum`](./enums_documentation.md#notification-type-enum)
- **Related Tables:** References: `customer_accounts`
- **Triggers:** None
- **Referenced by Functions:** None

### `otp_verifications`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Hashed OTP challenges with purpose, expiry, verification flag, and attempt tracking for Customer App auth and confirmations.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `mobile_number` | `character varying(15)` | NO | — | — | Target mobile number receiving the OTP. |
| `otp_hash` | `character varying(255)` | NO | — | — | Cryptographic hash of the generated OTP (never store plaintext OTP). |
| `purpose` | `character varying(30)` | NO | `'login_or_signup'::character varying` | — | Verification context (defaults to `'login_or_signup'`; also used for loan confirmation). |
| `expires_at` | `timestamp without time zone` | NO | — | — | UTC/local timestamp after which the OTP cannot be verified. |
| `is_verified` | `boolean` | NO | `false` | — | True once the OTP challenge has been successfully consumed. |
| `attempt_count` | `smallint` | NO | `0` | — | Failed verification attempt counter for brute-force protection. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`otp_verifications_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_otp_mobile_purpose`: `BTREE` on `(mobile_number, purpose, created_at DESC)`
- **ENUM Usage:** None
- **Related Tables:** None (no explicit FKs)
- **Triggers:** None
- **Referenced by Functions:** None

### `owner`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Top-level AutoFinex license holder account owning one or more `finance_detail` companies, subscriptions, referral codes, and quota overrides.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `username` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `password` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `reset_token` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `reset_token_expiry` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `is_active` | `smallint` | YES | `1` | — | Active status flag controlling whether the record is active. |
| `license_id` | `character varying(100)` | NO | `'UNLICENSED'::character varying` | — | Not explicitly documented in source SQL. |
| `active_subscription_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `referral_code` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `referral_code_is_custom` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `referred_by_owner_id` | `uuid` | YES | — | FK -> `owner(id)` | Not explicitly documented in source SQL. |
| `referred_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `trial_used` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `max_customers_override` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `max_finances_override` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `max_users_override` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `max_loans_override` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `password_changed_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`owner_pkey`)
- **Foreign Keys:**
  - `fk_owner_referred_by`: `(referred_by_owner_id)` -> `public.owner(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT owner_username_key UNIQUE (username)`
- **Check Constraints:**
  - `CONSTRAINT chk_owner_not_self_referred CHECK (((referred_by_owner_id IS NULL) OR (referred_by_owner_id <> id)))`
  - `CONSTRAINT chk_owner_referral_code_fmt CHECK (((referral_code IS NULL) OR ((referral_code)::text ~ '^[A-Z0-9]{4,20}$'::text)))`
  - `CONSTRAINT chk_owner_max_loans_override_pos CHECK (((max_loans_override IS NULL) OR (max_loans_override > 0)))`
- **Indexes (12):**
  - `idx_owner_created_at`: `BTREE` on `(created_at)`
  - `idx_owner_is_active`: `BTREE` on `(is_active)`
  - `idx_owner_reset_token`: `BTREE` on `(reset_token)`
  - `idx_owner_reset_token_expiry`: `BTREE` on `(reset_token_expiry)`
  - `idx_owner_trial_used`: `BTREE` on `(trial_used)`
  - `idx_owner_username_active`: `BTREE` on `(username, is_active)`
  - `uq_owner_license_id`: UNIQUE `BTREE` on `(license_id)` `WHERE ((license_id)::text <> 'UNLICENSED'::text)`
  - `uq_owner_license_id_upper`: UNIQUE `BTREE` on `(UPPER(license_id))` `WHERE ((license_id)::text <> 'UNLICENSED'::text)`
  - `uq_owner_referral_code`: UNIQUE `BTREE` on `(referral_code)` `WHERE (referral_code IS NOT NULL)`
  - `uq_owner_referral_code_upper`: UNIQUE `BTREE` on `(UPPER(referral_code))` `WHERE (referral_code IS NOT NULL)`
  - `idx_owner_username_lower`: `BTREE` on `(LOWER(username))`
  - `idx_owner_referred_by`: `BTREE` on `(referred_by_owner_id)` `WHERE (referred_by_owner_id IS NOT NULL)`
- **ENUM Usage:** None
- **Related Tables:** References: `owner`; Referenced by: `agent_invitation_redemptions`, `agent_invitations`, `ai_voice_usage_monthly`, `finance_detail`, `godowns`, `owner_addons`, `owner_features`, `owner_referrals`, `owner_rewards_ledger`, `owner_subscriptions`, `owner_whatsapp_settings`, `owner`, `roles`
- **Triggers:** None
- **Referenced by Functions:** `activate_owner_subscription()`, `fn_generate_cu_referral_code()`, `fn_trg_ai_sync_and_tenant_guard()`, `fn_trg_protect_owner_role_permissions()`

### `owner_whatsapp_settings`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Owner-level Meta WhatsApp Business API (WABA) configuration, automated alert toggles, templates, and daily message counters.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `owner_id` | `uuid` | NO | — | FK -> `owner(id)` | License owner identifier referencing `owner.id`. |
| `is_enabled` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `waba_id` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `phone_number_id` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `api_key_encrypted` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `send_emi_reminders` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `send_payment_receipts` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `send_overdue_alerts` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `send_promotional` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `send_loan_updates` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `template_config` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `daily_message_limit` | `integer` | NO | `1000` | — | Not explicitly documented in source SQL. |
| `messages_sent_today` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `last_reset_date` | `date` | YES | `CURRENT_DATE` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`owner_whatsapp_settings_pkey`)
- **Foreign Keys:**
  - `fk_ows_owner`: `(owner_id)` -> `public.owner(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_ows_owner UNIQUE (owner_id)`
- **Check Constraints:**
  - `CONSTRAINT owner_whatsapp_settings_daily_message_limit_check CHECK ((daily_message_limit >= 0))`
- **Indexes (2):**
  - `idx_ows_enabled`: `BTREE` on `(is_enabled)` `WHERE (is_enabled = true)`
  - `idx_ows_owner_id`: `BTREE` on `(owner_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `owner`
- **Triggers:** None
- **Referenced by Functions:** None

### `permissions`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Canonical Hybrid RBAC permission catalog (104 seeded `module:action` codes with sensitivity and owner-only grant flags).
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `code` | `character varying(80)` | NO | — | PK | Not explicitly documented in source SQL. |
| `module` | `character varying(40)` | NO | — | — | Not explicitly documented in source SQL. |
| `action` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `name` | `character varying(120)` | NO | — | — | Not explicitly documented in source SQL. |
| `description` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `is_sensitive` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_owner_only_grant` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `display_order` | `smallint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(code)` (`pk_permissions`)
- **Foreign Keys:** None
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_permissions_code_fmt CHECK (((code)::text ~ '^[a-z0-9_]+:[a-z0-9_]+$'::text))`
- **Indexes (1):**
  - `idx_permissions_module_order`: `BTREE` on `(module, display_order, code)`
- **ENUM Usage:** None
- **Related Tables:** Referenced by: `role_permissions`
- **Triggers (2):**
  - `trg_block_permissions_truncate` (BEFORE TRUNCATE FOR EACH STATEMENT) -> `fn_trg_block_rbac_truncate()`
  - `trg_permissions_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_rbac_touch_updated_at()`
- **Referenced by Functions:** None

### `referrals`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Customer-to-customer mobile app referral codes, conversion status, and reward point tracking.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `referrer_customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Not explicitly documented in source SQL. |
| `referral_code` | `character varying(20)` | NO | — | — | Not explicitly documented in source SQL. |
| `referred_mobile_number` | `character varying(15)` | YES | `` | — | Not explicitly documented in source SQL. |
| `referred_customer_account_id` | `uuid` | YES | — | FK -> `customer_accounts(id)` | Not explicitly documented in source SQL. |
| `status` | `referral_status_enum` | NO | `'pending'::referral_status_enum` | — | Not explicitly documented in source SQL. |
| `reward_points` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `completed_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`referrals_pkey`)
- **Foreign Keys:**
  - `fk_referral_referred`: `(referred_customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_referral_referrer`: `(referrer_customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT referrals_referral_code_key UNIQUE (referral_code)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_referral_referrer`: `BTREE` on `(referrer_customer_account_id)`
- **ENUM Usage:** `status` -> [`referral_status_enum`](./enums_documentation.md#referral-status-enum)
- **Related Tables:** References: `customer_accounts`
- **Triggers:** None
- **Referenced by Functions:** None

### `rewards_ledger`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Customer mobile app reward points earn/redeem/expire/adjust ledger.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `txn_type` | `rewards_txn_type_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `points` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `balance_after` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `reference_type` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `reference_id` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `description` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`rewards_ledger_pkey`)
- **Foreign Keys:**
  - `fk_rewards_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_rewards_account`: `BTREE` on `(customer_account_id, created_at DESC)`
- **ENUM Usage:** `txn_type` -> [`rewards_txn_type_enum`](./enums_documentation.md#rewards-txn-type-enum)
- **Related Tables:** References: `customer_accounts`
- **Triggers:** None
- **Referenced by Functions:** None

### `subscription_plans`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Versioned AutoFinex subscription plan catalog defining plan codes, capacity quotas, trial days, and commercial columns.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `plan_code` | `character varying(50)` | NO | — | — | Canonical plan tier code (e.g., `A1`, `A2`, `A3`, `A4`; legacy `A3P` retired in v3.1). |
| `plan_name` | `character varying(100)` | NO | — | — | Human-readable plan display name. |
| `description` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `version` | `integer` | NO | `1` | — | Plan schema version (`UNIQUE(plan_code, version)`). |
| `price_monthly` | `numeric(10,2)` | NO | `0.00` | — | Monthly billing column (commercial tariff managed internally by platform admin; never hardcode in client apps). |
| `price_yearly` | `numeric(10,2)` | NO | `0.00` | — | Annual billing column (commercial tariff managed internally by platform admin). |
| `price_one_time` | `numeric(10,2)` | YES | `` | — | One-time lifetime billing column (commercial tariff managed internally by platform admin). |
| `is_one_time` | `boolean` | NO | `false` | — | True for one-time lifetime licenses (`A1`). |
| `currency` | `character varying(5)` | NO | `'INR'::character varying` | — | Not explicitly documented in source SQL. |
| `max_customers` | `integer` | YES | — | — | Maximum active customer quota (`NULL` = unlimited). |
| `max_finances` | `integer` | YES | `1` | — | Maximum finance company branches per owner license (`NULL` = unlimited). |
| `max_users` | `integer` | YES | — | — | Maximum staff/agent accounts (`NULL` = unlimited). |
| `max_loans` | `integer` | YES | — | — | Maximum hot active cloud loans (`NULL` = unlimited). |
| `max_devices` | `integer` | YES | `` | — | Maximum bound devices (`1` for `A1`; `NULL` = unlimited). |
| `display_order` | `smallint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `is_popular` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `trial_days` | `integer` | NO | `30` | — | Free trial duration in days (`0` for `A1`, `14` for online plans). |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`subscription_plans_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:**
  - `CONSTRAINT uq_plan_code_version UNIQUE (plan_code, version)`
- **Check Constraints:**
  - `CONSTRAINT chk_sp_max_loans_pos CHECK (((max_loans IS NULL) OR (max_loans > 0)))`
  - `CONSTRAINT chk_sp_max_devices_pos CHECK (((max_devices IS NULL) OR (max_devices > 0)))`
  - `CONSTRAINT chk_sp_price_one_time_nonneg CHECK (((price_one_time IS NULL) OR (price_one_time >= (0)::numeric)))`
  - `CONSTRAINT subscription_plans_price_monthly_check CHECK ((price_monthly >= (0)::numeric))`
  - `CONSTRAINT subscription_plans_price_yearly_check CHECK ((price_yearly >= (0)::numeric))`
- **Indexes (3):**
  - `idx_sp_display_order`: `BTREE` on `(display_order)`
  - `idx_sp_is_active`: `BTREE` on `(is_active)`
  - `idx_sp_plan_code`: `BTREE` on `(plan_code)`
- **ENUM Usage:** None
- **Related Tables:** Referenced by: `owner_subscriptions`, `plan_features`
- **Triggers:** None
- **Referenced by Functions:** `build_plan_snapshot()`

### `owner_subscriptions`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Owner subscription history and active contract records with immutable JSONB `plan_snapshot` captured at activation.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `owner_id` | `uuid` | NO | — | FK -> `owner(id)` | License owner identifier referencing `owner.id`. |
| `plan_id` | `uuid` | NO | — | FK -> `subscription_plans(id)` | Not explicitly documented in source SQL. |
| `plan_snapshot` | `jsonb` | NO | — | — | Not explicitly documented in source SQL. |
| `status` | `subscription_status_enum` | NO | `'active'::subscription_status_enum` | — | Not explicitly documented in source SQL. |
| `billing_cycle` | `billing_cycle_enum` | NO | `'monthly'::billing_cycle_enum` | — | Not explicitly documented in source SQL. |
| `starts_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `expires_at` | `timestamp without time zone` | NO | — | — | Not explicitly documented in source SQL. |
| `cancelled_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `is_trial` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `paid_amount` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `discount_amount` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `discount_reason` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `currency` | `character varying(5)` | NO | `'INR'::character varying` | — | Not explicitly documented in source SQL. |
| `payment_id` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `payment_gateway` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `invoice_number` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `referral_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `activated_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`owner_subscriptions_pkey`)
- **Foreign Keys:**
  - `fk_osub_owner`: `(owner_id)` -> `public.owner(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_osub_plan`: `(plan_id)` -> `public.subscription_plans(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT owner_subscriptions_discount_amount_check CHECK ((discount_amount >= (0)::numeric))`
  - `CONSTRAINT owner_subscriptions_paid_amount_check CHECK ((paid_amount >= (0)::numeric))`
- **Indexes (9):**
  - `idx_osub_expires_at`: `BTREE` on `(expires_at)`
  - `idx_osub_is_trial`: `BTREE` on `(is_trial)` `WHERE (is_trial = true)`
  - `idx_osub_owner_id`: `BTREE` on `(owner_id)`
  - `idx_osub_owner_status`: `BTREE` on `(owner_id, status)`
  - `idx_osub_payment_id`: `BTREE` on `(payment_id)`
  - `idx_osub_plan_id`: `BTREE` on `(plan_id)`
  - `idx_osub_referral_id`: `BTREE` on `(referral_id)`
  - `idx_osub_status`: `BTREE` on `(status)`
  - `uq_osub_one_active_per_owner`: UNIQUE `BTREE` on `(owner_id)` `WHERE (status = ANY (ARRAY['active'::subscription_status_enum, 'trial'::subscription_status_enum]))`
- **ENUM Usage:** `status` -> [`subscription_status_enum`](./enums_documentation.md#subscription-status-enum), `billing_cycle` -> [`billing_cycle_enum`](./enums_documentation.md#billing-cycle-enum)
- **Related Tables:** References: `owner`, `subscription_plans`; Referenced by: `owner_addons`, `owner_referrals`
- **Triggers:** None
- **Referenced by Functions:** `activate_owner_subscription()`

### `referral_campaigns`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Database-configurable B2B owner referral campaign rules, qualification triggers, and milestone reward payloads.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `code` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `description` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `false` | — | Active status flag controlling whether the record is active. |
| `priority` | `smallint` | NO | `100` | — | Not explicitly documented in source SQL. |
| `qualification_trigger` | `character varying(30)` | NO | `'onboarding_complete'::character varying` | — | Not explicitly documented in source SQL. |
| `referred_reward_type` | `character varying(40)` | NO | `'ai_voice_free_months'::character varying` | — | Not explicitly documented in source SQL. |
| `referred_reward_payload` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `referred_display_text` | `character varying(240)` | NO | — | — | Not explicitly documented in source SQL. |
| `referrer_reward_type` | `character varying(40)` | NO | `'ai_voice_free_months'::character varying` | — | Not explicitly documented in source SQL. |
| `referrer_reward_payload` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `referrer_display_text` | `character varying(240)` | NO | — | — | Not explicitly documented in source SQL. |
| `milestone_threshold` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `milestone_reward_type` | `character varying(40)` | YES | — | — | Not explicitly documented in source SQL. |
| `milestone_reward_payload` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `milestone_repeatable` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `starts_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `ends_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `max_redemptions_global` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`referral_campaigns_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:**
  - `CONSTRAINT uq_referral_campaigns_code UNIQUE (code)`
- **Check Constraints:**
  - `CONSTRAINT chk_rc_qualification_trigger CHECK (((qualification_trigger)::text = ANY ((ARRAY['onboarding_complete'::character varying, 'first_paid_subscription'::character varying])::text[])))`
  - `CONSTRAINT chk_rc_referred_reward_type CHECK (((referred_reward_type)::text = ANY ((ARRAY['none'::character varying, 'ai_voice_free_months'::character varying, 'extra_loan_limit'::character varying, 'extra_finance_branch_slot'::character varying, 'subscription_extension_days'::character varying, 'custom_benefit'::character varying])::text[])))`
  - `CONSTRAINT chk_rc_referrer_reward_type CHECK (((referrer_reward_type)::text = ANY ((ARRAY['none'::character varying, 'ai_voice_free_months'::character varying, 'extra_loan_limit'::character varying, 'extra_finance_branch_slot'::character varying, 'subscription_extension_days'::character varying, 'custom_benefit'::character varying])::text[])))`
  - `CONSTRAINT chk_rc_milestone_reward_type CHECK (((milestone_reward_type IS NULL) OR ((milestone_reward_type)::text = ANY ((ARRAY['ai_voice_free_months'::character varying, 'extra_loan_limit'::character varying, 'extra_finance_branch_slot'::character varying, 'subscription_extension_days'::character varying, 'custom_benefit'::character varying])::text[]))))`
  - `CONSTRAINT chk_rc_milestone_threshold CHECK (((milestone_threshold IS NULL) OR (milestone_threshold >= 1)))`
  - `CONSTRAINT chk_rc_dates CHECK (((ends_at IS NULL) OR (ends_at > starts_at)))`
  - `CONSTRAINT chk_rc_max_redemptions CHECK (((max_redemptions_global IS NULL) OR (max_redemptions_global > 0)))`
- **Indexes (1):**
  - `idx_rc_active_window`: `BTREE` on `(is_active, priority, starts_at, ends_at)` `WHERE (is_active = true)`
- **ENUM Usage:** None
- **Related Tables:** Referenced by: `owner_referrals`, `owner_rewards_ledger`
- **Triggers:** None
- **Referenced by Functions:** None

### `owner_referrals`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** B2B owner-to-owner referral tracking, qualification status, and applied subscription linkage.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `referrer_owner_id` | `uuid` | NO | — | FK -> `owner(id)` | Not explicitly documented in source SQL. |
| `referred_owner_id` | `uuid` | YES | — | FK -> `owner(id)` | Not explicitly documented in source SQL. |
| `referral_code` | `character varying(30)` | NO | — | — | Not explicitly documented in source SQL. |
| `referrer_discount_pct` | `numeric(5,2)` | NO | `10.00` | — | Not explicitly documented in source SQL. |
| `referred_discount_pct` | `numeric(5,2)` | NO | `10.00` | — | Not explicitly documented in source SQL. |
| `referrer_bonus_amount` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `referred_bonus_amount` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `status` | `owner_referral_status_enum` | NO | `'pending'::owner_referral_status_enum` | — | Not explicitly documented in source SQL. |
| `applied_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `expires_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `applied_subscription_id` | `uuid` | YES | — | FK -> `owner_subscriptions(id)` | Not explicitly documented in source SQL. |
| `campaign_id` | `uuid` | YES | — | FK -> `referral_campaigns(id)` | Not explicitly documented in source SQL. |
| `referred_finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Not explicitly documented in source SQL. |
| `qualification_status` | `character varying(24)` | NO | `'pending'::character varying` | — | Not explicitly documented in source SQL. |
| `qualified_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `rewarded_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `campaign_snapshot` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`owner_referrals_pkey`)
- **Foreign Keys:**
  - `fk_oref_campaign`: `(campaign_id)` -> `public.referral_campaigns(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_oref_referred`: `(referred_owner_id)` -> `public.owner(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_oref_referrer`: `(referrer_owner_id)` -> `public.owner(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_oref_subscription`: `(applied_subscription_id)` -> `public.owner_subscriptions(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_oref_referred_finance`: `(referred_finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_oref_referred UNIQUE (referred_owner_id)`
- **Check Constraints:**
  - `CONSTRAINT chk_oref_not_self CHECK (((referred_owner_id IS NULL) OR (referrer_owner_id <> referred_owner_id)))`
  - `CONSTRAINT chk_oref_qualification_status CHECK (((qualification_status)::text = ANY ((ARRAY['pending'::character varying, 'qualified'::character varying, 'rewarded'::character varying, 'rejected'::character varying, 'revoked'::character varying])::text[])))`
  - `CONSTRAINT owner_referrals_referred_bonus_amount_check CHECK ((referred_bonus_amount >= (0)::numeric))`
  - `CONSTRAINT owner_referrals_referred_discount_pct_check CHECK (((referred_discount_pct >= (0)::numeric) AND (referred_discount_pct <= (100)::numeric)))`
  - `CONSTRAINT owner_referrals_referrer_bonus_amount_check CHECK ((referrer_bonus_amount >= (0)::numeric))`
  - `CONSTRAINT owner_referrals_referrer_discount_pct_check CHECK (((referrer_discount_pct >= (0)::numeric) AND (referrer_discount_pct <= (100)::numeric)))`
- **Indexes (5):**
  - `idx_oref_code`: `BTREE` on `(referral_code)`
  - `idx_oref_referred`: `BTREE` on `(referred_owner_id)`
  - `idx_oref_referrer`: `BTREE` on `(referrer_owner_id)`
  - `idx_oref_referrer_qual`: `BTREE` on `(referrer_owner_id, qualification_status)`
  - `idx_oref_status`: `BTREE` on `(status)`
- **ENUM Usage:** `status` -> [`owner_referral_status_enum`](./enums_documentation.md#owner-referral-status-enum)
- **Related Tables:** References: `finance_detail`, `owner_subscriptions`, `owner`, `referral_campaigns`; Referenced by: `owner_rewards_ledger`
- **Triggers:** None
- **Referenced by Functions:** None

### `system_features`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Canonical catalog of feature flags and standalone add-on codes (16 seeded rows) referenced by plans and owner entitlements.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `code` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `name` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `description` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `category` | `character varying(50)` | NO | `'feature'::character varying` | — | Not explicitly documented in source SQL. |
| `is_standalone_addon` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `default_addon_price` | `numeric(10,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `display_order` | `smallint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`system_features_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:**
  - `CONSTRAINT uq_sf_code UNIQUE (code)`
- **Check Constraints:**
  - `CONSTRAINT system_features_default_addon_price_check CHECK ((default_addon_price >= (0)::numeric))`
- **Indexes (3):**
  - `idx_sf_active`: `BTREE` on `(is_active)`
  - `idx_sf_category`: `BTREE` on `(category)`
  - `idx_sf_code`: `BTREE` on `(code)`
- **ENUM Usage:** None
- **Related Tables:** Referenced by: `owner_addons`, `owner_features`, `plan_features`
- **Triggers:** None
- **Referenced by Functions:** `activate_owner_addon()`, `fn_grant_or_extend_owner_addon()`

### `owner_addons`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Active and historical feature/capacity add-ons purchased by or granted to an owner with validity dates and optional monthly credit caps.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `owner_id` | `uuid` | NO | — | FK -> `owner(id)` | License owner identifier referencing `owner.id`. |
| `addon_code` | `character varying(50)` | NO | — | FK -> `system_features(code)` | Not explicitly documented in source SQL. |
| `addon_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `price` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `currency` | `character varying(5)` | NO | `'INR'::character varying` | — | Not explicitly documented in source SQL. |
| `paid_amount` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `discount_amount` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `payment_id` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `payment_gateway` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `status` | `addon_status_enum` | NO | `'active'::addon_status_enum` | — | Not explicitly documented in source SQL. |
| `validity_days` | `integer` | NO | `30` | — | Not explicitly documented in source SQL. |
| `starts_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `expires_at` | `timestamp without time zone` | NO | — | — | Not explicitly documented in source SQL. |
| `cancelled_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `quantity` | `integer` | NO | `1` | — | Not explicitly documented in source SQL. |
| `auto_renew` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `subscription_id` | `uuid` | YES | — | FK -> `owner_subscriptions(id)` | Not explicitly documented in source SQL. |
| `activated_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `monthly_credit_cap` | `bigint` | YES | — | — | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`owner_addons_pkey`)
- **Foreign Keys:**
  - `fk_oa_addon_code`: `(addon_code)` -> `public.system_features(code)` (`ON DELETE NO ACTION`, `ON UPDATE CASCADE`)
  - `fk_oa_owner`: `(owner_id)` -> `public.owner(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_oa_subscription`: `(subscription_id)` -> `public.owner_subscriptions(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_oa_monthly_credit_cap_pos CHECK (((monthly_credit_cap IS NULL) OR (monthly_credit_cap > 0)))`
  - `CONSTRAINT owner_addons_discount_amount_check CHECK ((discount_amount >= (0)::numeric))`
  - `CONSTRAINT owner_addons_paid_amount_check CHECK ((paid_amount >= (0)::numeric))`
  - `CONSTRAINT owner_addons_price_check CHECK ((price >= (0)::numeric))`
  - `CONSTRAINT owner_addons_quantity_check CHECK ((quantity >= 1))`
  - `CONSTRAINT owner_addons_validity_days_check CHECK ((validity_days > 0))`
- **Indexes (7):**
  - `idx_oa_addon_code`: `BTREE` on `(addon_code)`
  - `idx_oa_expires_at`: `BTREE` on `(expires_at)`
  - `idx_oa_owner_id`: `BTREE` on `(owner_id)`
  - `idx_oa_owner_status`: `BTREE` on `(owner_id, status)`
  - `idx_oa_payment_id`: `BTREE` on `(payment_id)`
  - `idx_oa_status`: `BTREE` on `(status)`
  - `uq_oa_one_active_per_addon`: UNIQUE `BTREE` on `(owner_id, addon_code)` `WHERE ((status = 'active'::addon_status_enum) AND ((addon_code)::text <> ALL ((ARRAY['extra_finance_slot'::character varying, 'extra_user_seat'::character varying, 'extra_customers_500'::character varying])::text[])))`
- **ENUM Usage:** `status` -> [`addon_status_enum`](./enums_documentation.md#addon-status-enum)
- **Related Tables:** References: `owner_subscriptions`, `owner`, `system_features`; Referenced by: `owner_rewards_ledger`
- **Triggers:** None
- **Referenced by Functions:** `activate_owner_addon()`, `activate_owner_subscription()`, `fn_grant_or_extend_owner_addon()`

### `owner_features`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Authoritative effective feature entitlement table per `(owner_id, feature_code)` queried by `has_feature()`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `owner_id` | `uuid` | NO | — | FK -> `owner(id)` | License owner identifier referencing `owner.id`. |
| `feature_code` | `character varying(50)` | NO | — | FK -> `system_features(code)` | Feature entitlement code referencing `system_features.code`. |
| `is_enabled` | `boolean` | NO | `true` | — | Whether the feature is currently active for this owner. |
| `source` | `character varying(30)` | NO | `'plan'::character varying` | — | Grant provenance (`'plan'`, `'addon'`, `'referral'`, `'launch_trial'`, etc.). |
| `starts_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `expires_at` | `timestamp without time zone` | YES | — | — | Entitlement expiration timestamp (`NULL` = non-expiring). |
| `granted_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `monthly_credit_cap` | `bigint` | YES | — | — | Optional owner-level monthly AI credit cap. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`owner_features_pkey`)
- **Foreign Keys:**
  - `fk_of_feature`: `(feature_code)` -> `public.system_features(code)` (`ON DELETE RESTRICT`, `ON UPDATE CASCADE`)
  - `fk_of_owner`: `(owner_id)` -> `public.owner(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_of_owner_feature UNIQUE (owner_id, feature_code)`
- **Check Constraints:**
  - `CONSTRAINT chk_of_monthly_credit_cap_pos CHECK (((monthly_credit_cap IS NULL) OR (monthly_credit_cap > 0)))`
- **Indexes (4):**
  - `idx_of_active`: `BTREE` on `(owner_id, feature_code, is_enabled)` `WHERE (is_enabled = true)`
  - `idx_of_expires_at`: `BTREE` on `(expires_at)` `WHERE (expires_at IS NOT NULL)`
  - `idx_of_feature_code`: `BTREE` on `(feature_code)`
  - `idx_of_owner_id`: `BTREE` on `(owner_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `owner`, `system_features`
- **Triggers:** None
- **Referenced by Functions:** `activate_owner_addon()`, `activate_owner_subscription()`, `fn_grant_or_extend_owner_addon()`, `has_feature()`

### `plan_features`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Junction table mapping `subscription_plans` to included `system_features` codes.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `plan_id` | `uuid` | NO | — | FK -> `subscription_plans(id)` | Not explicitly documented in source SQL. |
| `feature_code` | `character varying(50)` | NO | — | FK -> `system_features(code)` | Not explicitly documented in source SQL. |
| `is_included` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`plan_features_pkey`)
- **Foreign Keys:**
  - `fk_pf_feature`: `(feature_code)` -> `public.system_features(code)` (`ON DELETE RESTRICT`, `ON UPDATE CASCADE`)
  - `fk_pf_plan`: `(plan_id)` -> `public.subscription_plans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_pf_plan_feature UNIQUE (plan_id, feature_code)`
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_pf_feature_code`: `BTREE` on `(feature_code)`
  - `idx_pf_plan_id`: `BTREE` on `(plan_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `subscription_plans`, `system_features`
- **Triggers:** None
- **Referenced by Functions:** `activate_owner_subscription()`, `build_plan_snapshot()`

### `users`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Staff, admin, agent, and owner-user login credentials and identity records across finance companies.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `email` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `username` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `phone_no` | `character varying(15)` | NO | — | — | Not explicitly documented in source SQL. |
| `password` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `is_active` | `smallint` | YES | `1` | — | Active status flag controlling whether the record is active. |
| `reset_token` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `reset_token_expiry` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `password_changed_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`users_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:**
  - `CONSTRAINT users_email_key UNIQUE (email)`
  - `CONSTRAINT users_phone_no_key UNIQUE (phone_no)`
  - `CONSTRAINT users_username_key UNIQUE (username)`
- **Check Constraints:** None
- **Indexes (3):**
  - `idx_users_created_at`: `BTREE` on `(created_at)`
  - `idx_users_email_lower`: `BTREE` on `(lower((email)::text))`
  - `idx_users_is_active`: `BTREE` on `(is_active)`
- **ENUM Usage:** None
- **Related Tables:** Referenced by: `agent_area_allocations`, `agent_invitation_redemptions`, `agent_invitations`, `agent_locations`, `agent_login_sessions`, `ai_conversations`, `ai_settings`, `ai_telecalling_call_logs`, `ai_telecalling_leads`, `assignment_history`, `bad_debt_records`, `bank_accounts`, `binding_loan_ledgers`, `binding_loan_receipts`, `cash_variance_records`, `customer_agent_assignments`, `deposit_ledgers`, `deposit_receipts`, `field_posting_batches`, `finance_detail`, `finance_settings`, `hl_charge_batches`, `loan_application_stage_history`, `loan_applications`, `loan_charge_invoices`, `ocr_batches`, `payments`, `promise_to_pay`, `ptp_follow_ups`, `qr_login_sessions`, `qr_payment_requests`, `refresh_tokens`, `roles`, `staff_customer_visits`, `staff_payroll_records`, `staff_salary_advances`, `staff_salary_structures`, `sub_due`, `support_tickets`, `user_allowed_companies`, `users_details`, `vehicle_assured`, `vehicle_custody_records`, `voice_contact_suppressions`
- **Triggers:** None
- **Referenced by Functions:** `fn_calculate_staff_monthly_payroll()`

### `agent_locations`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Latest real-time GPS ping, battery, speed, and online status per field agent (`users.id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `latitude` | `numeric(10,7)` | NO | — | — | GPS latitude coordinate (`NUMERIC(10,7)`). |
| `longitude` | `numeric(10,7)` | NO | — | — | GPS longitude coordinate (`NUMERIC(10,7)`). |
| `speed` | `numeric(5,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `accuracy` | `numeric(6,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `device_id` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `device_model` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `battery_level` | `smallint` | YES | — | — | Not explicitly documented in source SQL. |
| `is_online` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `last_updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`agent_locations_pkey`)
- **Foreign Keys:**
  - `fk_al_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT agent_locations_user_id_key UNIQUE (user_id)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_al_user_online`: `BTREE` on `(user_id, is_online)`
- **ENUM Usage:** None
- **Related Tables:** References: `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_record_agent_live_location()`

### `agent_login_sessions`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Staff/agent login/logout attendance audit sessions with office geofence distance, IP geo, and anomaly flags.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `login_time` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `logout_time` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `duration_seconds` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `device_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `platform` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ip_address` | `character varying(45)` | YES | `` | — | Not explicitly documented in source SQL. |
| `login_lat` | `numeric(10,7)` | YES | `` | — | Not explicitly documented in source SQL. |
| `login_lng` | `numeric(10,7)` | YES | `` | — | Not explicitly documented in source SQL. |
| `distance_from_office` | `numeric(8,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `location_label` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `location_source` | `character varying(10)` | NO | `'none'::character varying` | — | Not explicitly documented in source SQL. |
| `location_accuracy_m` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `location_permission` | `character varying(15)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ip_city` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ip_region` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ip_country` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `flagged` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `flag_reason` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `last_seen_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `logout_reason` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`agent_login_sessions_pkey`)
- **Foreign Keys:**
  - `fk_als_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_als_open`: `BTREE` on `(last_seen_at)` `WHERE (logout_time IS NULL)`
  - `idx_als_user_date`: `BTREE` on `(user_id, login_time DESC)`
- **ENUM Usage:** None
- **Related Tables:** References: `users`
- **Triggers:** None
- **Referenced by Functions:** None

### `finance_detail`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Finance company (tenant/branch) master profile including legal/GST/PAN/NBFC registration details, office coordinates, and onboarding status.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `owner_id` | `uuid` | NO | — | FK -> `owner(id)` | License owner identifier referencing `owner.id`. |
| `finance_name` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `phone_numbers` | `jsonb` | NO | — | — | Not explicitly documented in source SQL. |
| `emails` | `jsonb` | YES | — | — | Not explicitly documented in source SQL. |
| `is_active` | `smallint` | YES | `1` | — | Active status flag controlling whether the record is active. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `since` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `address_id` | `uuid` | YES | — | FK -> `addresses(id)` | Not explicitly documented in source SQL. |
| `office_lat` | `numeric(10,7)` | YES | `` | — | Not explicitly documented in source SQL. |
| `office_lng` | `numeric(10,7)` | YES | `` | — | Not explicitly documented in source SQL. |
| `office_geofence_m` | `integer` | YES | `200` | — | Not explicitly documented in source SQL. |
| `finance_photo` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `established_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `legal_name` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `entity_type` | `character varying(40)` | NO | `'proprietorship'::character varying` | — | Not explicitly documented in source SQL. |
| `primary_language_code` | `character varying(16)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_gst_registered` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `gstin` | `character varying(15)` | YES | `` | — | Not explicitly documented in source SQL. |
| `gst_registration_type` | `character varying(30)` | NO | `'Unregistered'::character varying` | — | Not explicitly documented in source SQL. |
| `gst_state_code` | `character(2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `pan_number` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `cin_number` | `character varying(25)` | YES | `` | — | Not explicitly documented in source SQL. |
| `lending_license_number` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `lending_license_expiry` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `udyam_number` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `books_beginning_from` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `onboarding_completed_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `disclaimer_version` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `disclaimer_accepted_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `disclaimer_accepted_by_user_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`finance_detail_pkey`)
- **Foreign Keys:**
  - `fk_fd_disclaimer_accepted_by_user`: `(disclaimer_accepted_by_user_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_finance_address`: `(address_id)` -> `public.addresses(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_finance_owner`: `(owner_id)` -> `public.owner(id)` (`ON DELETE NO ACTION`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT finance_detail_owner_id_finance_name_key UNIQUE (owner_id, finance_name)`
- **Check Constraints:**
  - `CONSTRAINT chk_fd_entity_type CHECK (((entity_type)::text = ANY ((ARRAY['proprietorship'::character varying, 'partnership'::character varying, 'llp'::character varying, 'private_limited'::character varying, 'public_limited'::character varying, 'nbfc'::character varying, 'microfinance'::character varying])::text[])))`
  - `CONSTRAINT chk_fd_gst_consistency CHECK ((((is_gst_registered = false) AND ((gst_registration_type)::text = 'Unregistered'::text) AND (gstin IS NULL)) OR ((is_gst_registered = true) AND (gstin IS NOT NULL) AND ((gst_registration_type)::text = ANY ((ARRAY['Regular'::character varying, 'Composition'::character varying])::text[])))))`
  - `CONSTRAINT chk_fd_gst_reg_type CHECK (((gst_registration_type)::text = ANY ((ARRAY['Unregistered'::character varying, 'Regular'::character varying, 'Composition'::character varying])::text[])))`
  - `CONSTRAINT chk_fd_gst_state_code_fmt CHECK (((gst_state_code IS NULL) OR (gst_state_code ~ '^[0-9]{2}$'::text)))`
  - `CONSTRAINT chk_fd_gstin_fmt CHECK (((gstin IS NULL) OR ((gstin)::text ~ '^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$'::text)))`
  - `CONSTRAINT chk_fd_gstin_state_pan_match CHECK (((gstin IS NULL) OR (((gst_state_code IS NULL) OR ((gst_state_code)::text = SUBSTRING(gstin FROM 1 FOR 2))) AND ((pan_number IS NULL) OR ((pan_number)::text = SUBSTRING(gstin FROM 3 FOR 10))))))`
  - `CONSTRAINT chk_fd_lang_code_fmt CHECK (((primary_language_code IS NULL) OR ((primary_language_code)::text ~ '^[a-z]{2,3}-[A-Z]{2}$'::text)))`
  - `CONSTRAINT chk_fd_pan_fmt CHECK (((pan_number IS NULL) OR ((pan_number)::text ~ '^[A-Z]{5}[0-9]{4}[A-Z]$'::text)))`
- **Indexes (6):**
  - `ft_finance_name`: `GIN` on `(to_tsvector('simple'::regconfig, (finance_name)::text))`
  - `idx_fd_disclaimer_accepted_by_user`: `BTREE` on `(disclaimer_accepted_by_user_id)` `WHERE (disclaimer_accepted_by_user_id IS NOT NULL)`
  - `idx_fd_gstin`: `BTREE` on `(gstin)` `WHERE (gstin IS NOT NULL)`
  - `idx_finance_created_at`: `BTREE` on `(created_at)`
  - `idx_finance_is_active`: `BTREE` on `(is_active)`
  - `idx_finance_owner_id`: `BTREE` on `(owner_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `addresses`, `owner`, `users`; Referenced by: `acc_audit_log`, `acc_bill_references`, `acc_cost_centres`, `acc_financial_years`, `acc_ledger_balances`, `acc_ledger_bank_config`, `acc_ledger_banking_txn_types`, `acc_ledger_banking`, `acc_ledger_billwise`, `acc_ledger_cheque_books`, `acc_ledger_groups`, `acc_ledger_loan_config`, `acc_ledger_mailing`, `acc_ledger_statutory`, `acc_ledger_tax_config`, `acc_ledger_tax`, `acc_ledger_txn_type_config`, `acc_ledgers`, `acc_voucher_entries`, `acc_voucher_groups`, `acc_voucher_type_fy_counters`, `acc_voucher_types`, `acc_vouchers`, `agent_area_allocations`, `agent_invitation_redemptions`, `agent_invitations`, `ai_call_queue_batches`, `ai_call_queue_items`, `ai_conversations`, `ai_settings`, `ai_telecalling_call_logs`, `ai_telecalling_leads`, `ai_voice_usage_monthly`, `assignment_history`, `bad_debt_records`, `bank_accounts`, `binding_loan_ledgers`, `binding_loan_receipts`, `cash_variance_records`, `contacts`, `customer_agent_assignments`, `customers`, `deposit_ledgers`, `deposit_receipts`, `field_posting_batches`, `field_posting_items`, `finance_bank_accounts`, `finance_branding_assets`, `finance_settings`, `godowns`, `gst_document_counters`, `guardians`, `history_entries`, `hl_charge_batches`, `hl_charge_items`, `idempotency_keys`, `loan_applications`, `loan_charge_invoice_items`, `loan_charge_invoices`, `loans`, `mobile_app_payment`, `mobile_down_payment`, `ocr_batches`, `ocr_jobs`, `office_expenses`, `owner_referrals`, `owner_rewards_ledger`, `promise_to_pay`, `provider_reviews`, `qr_payment_requests`, `recent_activity`, `roles`, `rsp_bank_master`, `seizing_vehicle`, `staff_payroll_records`, `staff_salary_advances`, `staff_salary_structures`, `sub_due`, `support_tickets`, `tenant_document_counters`, `user_allowed_companies`, `users_details`, `vehicle_assured`, `vehicle_custody_records`, `vehicle_detail`, `vehicle_expenses`, `vehicle_media`, `voice_call_biometrics`, `voice_call_summaries`, `voice_callbacks`, `voice_contact_suppressions`, `voice_customer_memory`, `voice_outbox_events`, `voice_speaker_profiles`
- **Triggers:** None
- **Referenced by Functions:** `fn_check_voice_call_eligibility()`, `fn_claim_due_voice_leads()`, `fn_get_precall_memory_bundle()`, `fn_refresh_daily_overdue_leads()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_loan_application()`

### `owner_rewards_ledger`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Idempotent append-only ledger of B2B referral, milestone, launch-trial, and admin-granted rewards per owner.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `owner_id` | `uuid` | NO | — | FK -> `owner(id)` | License owner identifier referencing `owner.id`. |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `referral_id` | `uuid` | YES | — | FK -> `owner_referrals(id)` | Not explicitly documented in source SQL. |
| `campaign_id` | `uuid` | YES | — | FK -> `referral_campaigns(id)` | Not explicitly documented in source SQL. |
| `recipient_role` | `character varying(24)` | NO | — | — | Not explicitly documented in source SQL. |
| `reward_type` | `character varying(40)` | NO | — | — | Not explicitly documented in source SQL. |
| `reward_snapshot` | `jsonb` | NO | — | — | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'granted'::character varying` | — | Not explicitly documented in source SQL. |
| `idempotency_key` | `character varying(120)` | NO | — | — | Not explicitly documented in source SQL. |
| `effective_from` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `effective_until` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `owner_addon_id` | `uuid` | YES | — | FK -> `owner_addons(id)` | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`owner_rewards_ledger_pkey`)
- **Foreign Keys:**
  - `fk_orl_owner`: `(owner_id)` -> `public.owner(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_orl_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_orl_referral`: `(referral_id)` -> `public.owner_referrals(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_orl_campaign`: `(campaign_id)` -> `public.referral_campaigns(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_orl_owner_addon`: `(owner_addon_id)` -> `public.owner_addons(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_orl_idempotency_key UNIQUE (idempotency_key)`
- **Check Constraints:**
  - `CONSTRAINT chk_orl_recipient_role CHECK (((recipient_role)::text = ANY ((ARRAY['referrer'::character varying, 'referred'::character varying, 'milestone'::character varying, 'admin_grant'::character varying, 'launch_trial'::character varying])::text[])))`
  - `CONSTRAINT chk_orl_reward_type CHECK (((reward_type)::text = ANY ((ARRAY['ai_voice_free_months'::character varying, 'extra_loan_limit'::character varying, 'extra_finance_branch_slot'::character varying, 'subscription_extension_days'::character varying, 'custom_benefit'::character varying])::text[])))`
  - `CONSTRAINT chk_orl_status CHECK (((status)::text = ANY ((ARRAY['pending'::character varying, 'granted'::character varying, 'revoked'::character varying, 'expired'::character varying])::text[])))`
- **Indexes (2):**
  - `idx_orl_owner_created`: `BTREE` on `(owner_id, created_at DESC)`
  - `idx_orl_referral`: `BTREE` on `(referral_id)` `WHERE (referral_id IS NOT NULL)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `owner_addons`, `owner_referrals`, `owner`, `referral_campaigns`
- **Triggers:** None
- **Referenced by Functions:** None

### `agent_area_allocations`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Geographic territory/street collection allocations assigned to field agents per finance company.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `city` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `district` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `village` | `character varying(100)` | NO | `'N/A'::character varying` | — | Not explicitly documented in source SQL. |
| `street_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `is_primary` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `allocated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `allocated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`agent_area_allocations_pkey`)
- **Foreign Keys:**
  - `fk_aaa_allocated_by`: `(allocated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_aaa_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_aaa_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT agent_area_allocations_finance_id_user_id_city_street_name_key UNIQUE (finance_id, user_id, city, street_name)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_aaa_user`: `BTREE` on `(user_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `users`
- **Triggers:** None
- **Referenced by Functions:** None

### `bank_accounts`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Tenant-scoped counterparty bank account directory used by deposit ledgers and monthly-interest (binding) loans.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `account_holder_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `bank_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `account_number` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `ifsc_code` | `character varying(11)` | YES | `` | — | Not explicitly documented in source SQL. |
| `branch_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`bank_accounts_pkey`)
- **Foreign Keys:**
  - `fk_bank_accounts_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_bank_accounts_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_bank_accounts_finance_acc_ifsc UNIQUE NULLS NOT DISTINCT (finance_id, account_number, ifsc_code)`
- **Check Constraints:**
  - `CONSTRAINT chk_bank_accounts_accno_nonempty CHECK ((length(btrim((account_number)::text)) > 0))`
  - `CONSTRAINT chk_bank_accounts_ifsc_nonempty CHECK (((ifsc_code IS NULL) OR (length(btrim((ifsc_code)::text)) > 0)))`
- **Indexes (1):**
  - `idx_bank_accounts_created_by`: `BTREE` on `(created_by)` `WHERE (created_by IS NOT NULL)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `users`; Referenced by: `binding_loan_ledgers`, `deposit_ledgers`
- **Triggers (1):**
  - `trg_bank_accounts_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`

### `cash_variance_records`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Daily field agent cash collection reconciliation records with generated `variance_amount = expected_cash - submitted_cash`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `agent_id` | `uuid` | NO | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `reconciliation_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `expected_cash` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `submitted_cash` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `variance_amount` | `numeric(15,2)` | YES | *Generated* | GENERATED ALWAYS AS ((expected_cash - submitted_cash)) STORED | Not explicitly documented in source SQL. |
| `status` | `variance_status_enum` | NO | `'pending'::variance_status_enum` | — | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `verified_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `verified_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`cash_variance_records_pkey`)
- **Foreign Keys:**
  - `fk_cvr_agent`: `(agent_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_cvr_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_cvr_verified_by`: `(verified_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT cash_variance_finance_agent_date_key UNIQUE (finance_id, agent_id, reconciliation_date)`
- **Check Constraints:**
  - `CONSTRAINT cash_variance_records_expected_cash_check CHECK ((expected_cash >= (0)::numeric))`
  - `CONSTRAINT cash_variance_records_submitted_cash_check CHECK ((submitted_cash >= (0)::numeric))`
- **Indexes (1):**
  - `idx_cvr_agent_date`: `BTREE` on `(agent_id, reconciliation_date)`
- **ENUM Usage:** `status` -> [`variance_status_enum`](./enums_documentation.md#variance-status-enum)
- **Related Tables:** References: `finance_detail`, `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_calculate_staff_monthly_payroll()`

### `deposit_ledgers`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Inward financier/investor deposit accounts with interest terms, accounting ledger/voucher links, and lifecycle status.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `deposit_no` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `finance_party_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `financier_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `phone_no` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `address_id` | `uuid` | YES | — | FK -> `addresses(id)` | Not explicitly documented in source SQL. |
| `bank_account_id` | `uuid` | YES | — | FK -> `bank_accounts(id)` | Not explicitly documented in source SQL. |
| `principal_amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `annual_interest_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `monthly_interest_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `agreed_monthly_interest` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `deposit_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `payment_mode` | `pay_mode_enum` | NO | `'cash'::pay_mode_enum` | — | Not explicitly documented in source SQL. |
| `payment_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `pan_number` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `broker_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `party_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | FK -> `acc_vouchers(id)` | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'active'::character varying` | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`deposit_ledgers_pkey`)
- **Foreign Keys:**
  - `fk_deposit_ledgers_address`: `(address_id)` -> `public.addresses(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_deposit_ledgers_bank_account`: `(bank_account_id)` -> `public.bank_accounts(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_deposit_ledgers_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_deposit_ledgers_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_deposit_ledgers_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_deposit_ledgers_party_ledger`: `(party_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
  - `fk_deposit_ledgers_pay_ledger`: `(payment_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
  - `fk_deposit_ledgers_voucher`: `(voucher_id)` -> `public.acc_vouchers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
- **Unique Constraints:**
  - `CONSTRAINT uq_deposit_ledgers_finance_no UNIQUE (finance_id, deposit_no)`
- **Check Constraints:**
  - `CONSTRAINT chk_deposit_ledgers_amounts CHECK (((deposit_no > 0) AND (principal_amount > (0)::numeric) AND (annual_interest_rate >= (0)::numeric) AND (monthly_interest_rate >= (0)::numeric) AND (agreed_monthly_interest >= (0)::numeric)))`
  - `CONSTRAINT chk_deposit_ledgers_status CHECK (((status)::text = ANY ((ARRAY['active'::character varying, 'closed'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (10):**
  - `idx_deposit_ledgers_address`: `BTREE` on `(address_id)` `WHERE (address_id IS NOT NULL)`
  - `idx_deposit_ledgers_bank_account`: `BTREE` on `(bank_account_id)` `WHERE (bank_account_id IS NOT NULL)`
  - `idx_deposit_ledgers_finance_broker`: `BTREE` on `(finance_id, broker_name)` `WHERE (broker_name IS NOT NULL)`
  - `idx_deposit_ledgers_finance_date`: `BTREE` on `(finance_id, deposit_date DESC)`
  - `idx_deposit_ledgers_finance_party_lower`: `BTREE` on `(finance_id, lower((finance_party_name)::text))`
  - `idx_deposit_ledgers_finance_phone`: `BTREE` on `(finance_id, phone_no)` `WHERE (phone_no IS NOT NULL)`
  - `idx_deposit_ledgers_finance_status`: `BTREE` on `(finance_id, status)`
  - `idx_deposit_ledgers_party_ledger`: `BTREE` on `(party_ledger_id)` `WHERE (party_ledger_id IS NOT NULL)`
  - `idx_deposit_ledgers_pay_ledger`: `BTREE` on `(payment_ledger_id)` `WHERE (payment_ledger_id IS NOT NULL)`
  - `idx_deposit_ledgers_voucher`: `BTREE` on `(voucher_id)` `WHERE (voucher_id IS NOT NULL)`
- **ENUM Usage:** `payment_mode` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum)
- **Related Tables:** References: `acc_ledgers`, `acc_vouchers`, `addresses`, `bank_accounts`, `finance_detail`, `users`; Referenced by: `deposit_receipts`
- **Triggers (4):**
  - `trg_deposit_ledgers_assign_doc_no` (BEFORE INSERT FOR EACH ROW) -> `fn_trg_assign_doc_number()`
  - `trg_deposit_ledgers_closed_guard` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_guard_closed_record_mutation()`
  - `trg_deposit_ledgers_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_enforce_senthur_tenant_guard()`
  - `trg_deposit_ledgers_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_existing_max_doc_number()`, `fn_trg_assign_doc_number()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_closed_record_mutation()`, `fn_trg_guard_loan_application()`

### `deposit_receipts`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Principal and interest payout receipts against `deposit_ledgers`.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `deposit_ledger_id` | `uuid` | NO | — | FK -> `deposit_ledgers(id)` | Not explicitly documented in source SQL. |
| `receipt_no` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `receipt_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `principal_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `interest_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `default_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `hl_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `payment_mode` | `pay_mode_enum` | NO | `'cash'::pay_mode_enum` | — | Not explicitly documented in source SQL. |
| `payment_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | FK -> `acc_vouchers(id)` | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'active'::character varying` | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`deposit_receipts_pkey`)
- **Foreign Keys:**
  - `fk_deposit_receipts_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_deposit_receipts_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_deposit_receipts_ledger`: `(deposit_ledger_id)` -> `public.deposit_ledgers(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_deposit_receipts_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_deposit_receipts_pay_ledger`: `(payment_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
  - `fk_deposit_receipts_voucher`: `(voucher_id)` -> `public.acc_vouchers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
- **Unique Constraints:**
  - `CONSTRAINT uq_deposit_receipts_finance_no UNIQUE (finance_id, receipt_no)`
- **Check Constraints:**
  - `CONSTRAINT chk_deposit_receipts_amounts CHECK (((receipt_no > 0) AND (principal_amount >= (0)::numeric) AND (interest_amount >= (0)::numeric) AND (default_amount >= (0)::numeric) AND (hl_amount >= (0)::numeric) AND ((((principal_amount + interest_amount) + default_amount) + hl_amount) > (0)::numeric)))`
  - `CONSTRAINT chk_deposit_receipts_status CHECK (((status)::text = ANY ((ARRAY['active'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (4):**
  - `idx_deposit_receipts_finance_date_mode`: `BTREE` on `(finance_id, receipt_date DESC, payment_mode)`
  - `idx_deposit_receipts_ledger`: `BTREE` on `(deposit_ledger_id, receipt_date DESC)`
  - `idx_deposit_receipts_pay_ledger`: `BTREE` on `(payment_ledger_id)` `WHERE (payment_ledger_id IS NOT NULL)`
  - `idx_deposit_receipts_voucher`: `BTREE` on `(voucher_id)` `WHERE (voucher_id IS NOT NULL)`
- **ENUM Usage:** `payment_mode` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum)
- **Related Tables:** References: `acc_ledgers`, `acc_vouchers`, `deposit_ledgers`, `finance_detail`, `users`
- **Triggers (3):**
  - `trg_deposit_receipts_assign_doc_no` (BEFORE INSERT FOR EACH ROW) -> `fn_trg_assign_doc_number()`
  - `trg_deposit_receipts_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_enforce_senthur_tenant_guard()`
  - `trg_deposit_receipts_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_existing_max_doc_number()`, `fn_trg_assign_doc_number()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_closed_record_mutation()`

### `field_posting_batches`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Daily field agent disposition/collection posting batch headers.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `posting_no` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `posting_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `agent_id` | `uuid` | NO | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'posted'::character varying` | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`field_posting_batches_pkey`)
- **Foreign Keys:**
  - `fk_field_posting_batches_agent`: `(agent_id)` -> `public.users(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_field_posting_batches_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_field_posting_batches_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_field_posting_batches_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_field_posting_batches_finance_no UNIQUE (finance_id, posting_no)`
- **Check Constraints:**
  - `CONSTRAINT chk_field_posting_batches_no CHECK ((posting_no > 0))`
  - `CONSTRAINT chk_field_posting_batches_status CHECK (((status)::text = ANY ((ARRAY['posted'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (2):**
  - `idx_field_posting_batches_agent`: `BTREE` on `(agent_id)`
  - `idx_field_posting_batches_finance_date_agent`: `BTREE` on `(finance_id, posting_date DESC, agent_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `users`; Referenced by: `field_posting_items`
- **Triggers (2):**
  - `trg_field_posting_batches_assign_doc_no` (BEFORE INSERT FOR EACH ROW) -> `fn_trg_assign_doc_number()`
  - `trg_field_posting_batches_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_existing_max_doc_number()`, `fn_trg_assign_doc_number()`, `fn_trg_enforce_senthur_tenant_guard()`

### `finance_bank_accounts`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Finance company settlement bank accounts and UPI IDs (single primary account enforced per tenant via trigger) receiving Customer App EMI settlements.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `bank_name` | `character varying(150)` | NO | — | — | Finance company settlement bank name. |
| `branch` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ifsc_code` | `character varying(11)` | NO | — | — | 11-character Indian Financial System Code for direct bank settlement. |
| `account_name` | `character varying(200)` | NO | — | — | Beneficiary account holder name. |
| `account_number` | `character varying(50)` | NO | — | — | Settlement bank account number (unique per `finance_id`). |
| `upi_id` | `character varying(100)` | YES | `` | — | Finance company UPI VPA for direct UPI/QR EMI settlement. |
| `is_primary` | `boolean` | NO | `false` | — | Primary settlement account flag; `trg_enforce_single_primary_bank` automatically unsets other primary rows for the same `finance_id`. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`finance_bank_accounts_pkey`)
- **Foreign Keys:**
  - `fk_fba_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT finance_bank_accounts_finance_account_key UNIQUE (finance_id, account_number)`
- **Check Constraints:** None
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`
- **Triggers (1):**
  - `trg_enforce_single_primary_bank` (BEFORE INSERT OR UPDATE OF is_primary FOR EACH ROW WHEN `((new.is_primary = true))`) -> `fn_trg_enforce_single_primary_bank()`
- **Referenced by Functions:** `fn_trg_enforce_single_primary_bank()`
- **Determinable Business Rules:**
  - Trigger `trg_enforce_single_primary_bank` ensures at most one `is_primary = true` settlement bank account per `finance_id`.

### `finance_branding_assets`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Finance company logos, digital seals, authorized signatures, letterhead banners, and watermarks.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `asset_type` | `finance_brand_asset_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `file_path` | `text` | NO | — | — | Not explicitly documented in source SQL. |
| `file_name` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `mime_type` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `file_size_bytes` | `bigint` | YES | — | — | Not explicitly documented in source SQL. |
| `dimensions_width` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `dimensions_height` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `display_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`finance_branding_assets_pkey`)
- **Foreign Keys:**
  - `fk_fba_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (3):**
  - `idx_fba_asset_type`: `BTREE` on `(finance_id, asset_type)`
  - `idx_fba_finance_id`: `BTREE` on `(finance_id)`
  - `uq_finance_active_branding_asset`: UNIQUE `BTREE` on `(finance_id, asset_type)` `WHERE (is_active = true)`
- **ENUM Usage:** `asset_type` -> [`finance_brand_asset_enum`](./enums_documentation.md#finance-brand-asset-enum)
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `godowns`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Vehicle Inventory, Marketplace & Recovery
- **Purpose:** Vehicle storage yards / RSP godowns owned by a license or finance branch for holding seized/inventory vehicles.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `owner_id` | `uuid` | NO | — | FK -> `owner(id)` | License owner identifier referencing `owner.id`. |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `address` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `city` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `contact_person` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `contact_number` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_active` | `smallint` | YES | `1` | — | Active status flag controlling whether the record is active. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`godowns_pkey`)
- **Foreign Keys:**
  - `fk_godown_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_godown_owner`: `(owner_id)` -> `public.owner(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_godowns_finance`: `BTREE` on `(finance_id)`
  - `idx_godowns_owner`: `BTREE` on `(owner_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `owner`; Referenced by: `finance_settings`, `seizing_vehicle`
- **Triggers:** None
- **Referenced by Functions:** None

### `hl_charge_batches`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Office hand-loan / miscellaneous borrower charge batch headers linked to accounting ledgers and vouchers.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `batch_no` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `entry_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `charge_type` | `character varying(40)` | NO | — | — | Not explicitly documented in source SQL. |
| `agent_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `payment_mode` | `pay_mode_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `payment_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | FK -> `acc_vouchers(id)` | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'posted'::character varying` | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`hl_charge_batches_pkey`)
- **Foreign Keys:**
  - `fk_hl_charge_batches_agent`: `(agent_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_hl_charge_batches_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_hl_charge_batches_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_hl_charge_batches_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_hl_charge_batches_pay_ledger`: `(payment_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
  - `fk_hl_charge_batches_voucher`: `(voucher_id)` -> `public.acc_vouchers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
- **Unique Constraints:**
  - `CONSTRAINT uq_hl_charge_batches_finance_no UNIQUE (finance_id, batch_no)`
- **Check Constraints:**
  - `CONSTRAINT chk_hl_charge_batches_no CHECK ((batch_no > 0))`
  - `CONSTRAINT chk_hl_charge_batches_status CHECK (((status)::text = ANY ((ARRAY['posted'::character varying, 'cancelled'::character varying])::text[])))`
  - `CONSTRAINT chk_hl_charge_batches_type CHECK (((charge_type)::text = ANY ((ARRAY['bank_charges'::character varying, 'cheque_return'::character varying, 'cheque_return_service_charges'::character varying, 'card_charges'::character varying, 'insurance'::character varying, 'other_expenses'::character varying, 'others'::character varying, 'postage_expenses'::character varying, 'reg_post'::character varying, 'rto_charges'::character varying, 'tax_paid'::character varying, 'collection'::character varying])::text[])))`
- **Indexes (4):**
  - `idx_hl_charge_batches_agent`: `BTREE` on `(agent_id)` `WHERE (agent_id IS NOT NULL)`
  - `idx_hl_charge_batches_finance_date_agent`: `BTREE` on `(finance_id, entry_date DESC, agent_id)`
  - `idx_hl_charge_batches_pay_ledger`: `BTREE` on `(payment_ledger_id)` `WHERE (payment_ledger_id IS NOT NULL)`
  - `idx_hl_charge_batches_voucher`: `BTREE` on `(voucher_id)` `WHERE (voucher_id IS NOT NULL)`
- **ENUM Usage:** `payment_mode` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum)
- **Related Tables:** References: `acc_ledgers`, `acc_vouchers`, `finance_detail`, `users`; Referenced by: `hl_charge_items`
- **Triggers (3):**
  - `trg_hl_charge_batches_assign_doc_no` (BEFORE INSERT FOR EACH ROW) -> `fn_trg_assign_doc_number()`
  - `trg_hl_charge_batches_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_enforce_senthur_tenant_guard()`
  - `trg_hl_charge_batches_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_existing_max_doc_number()`, `fn_trg_assign_doc_number()`, `fn_trg_enforce_senthur_tenant_guard()`

### `ocr_batches`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** AI OCR ledger-card / KYC document scan batch headers tracking expected images and merged JSON output.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `created_by_user_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `context_type` | `character varying(30)` | NO | `'direct_form'::character varying` | — | Not explicitly documented in source SQL. |
| `context_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `loan_type` | `character varying(30)` | NO | — | — | Not explicitly documented in source SQL. |
| `expected_images` | `smallint` | NO | `1` | — | Not explicitly documented in source SQL. |
| `force_rescan` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'created'::character varying` | — | Not explicitly documented in source SQL. |
| `merged_result` | `jsonb` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`ocr_batches_pkey`)
- **Foreign Keys:**
  - `ocr_batches_created_by_user_id_fkey`: `(created_by_user_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `ocr_batches_finance_id_fkey`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_ocrb_images CHECK (((expected_images >= 1) AND (expected_images <= 5)))`
  - `CONSTRAINT chk_ocrb_loan_type CHECK (((loan_type)::text = ANY ((ARRAY['consulting'::character varying, 'vehicle'::character varying])::text[])))`
  - `CONSTRAINT chk_ocrb_status CHECK (((status)::text = ANY ((ARRAY['created'::character varying, 'processing'::character varying, 'complete'::character varying, 'needs_review'::character varying, 'failed'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (2):**
  - `idx_ocrb_finance`: `BTREE` on `(finance_id, created_at DESC)`
  - `idx_ocrb_user`: `BTREE` on `(created_by_user_id, created_at DESC)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `users`; Referenced by: `ocr_jobs`
- **Triggers:** None
- **Referenced by Functions:** None

### `ocr_jobs`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Individual image OCR extraction jobs with S3 object keys, SHA-256 hash, LLM token telemetry, retry tracking, and purge timestamps.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `batch_id` | `uuid` | NO | — | FK -> `ocr_batches(id)` | Not explicitly documented in source SQL. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `sequence_no` | `smallint` | NO | `1` | — | Not explicitly documented in source SQL. |
| `file_name` | `character varying(255)` | YES | — | — | Not explicitly documented in source SQL. |
| `mime_type` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `declared_size_bytes` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `s3_bucket` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `s3_key` | `character varying(1024)` | NO | — | — | Not explicitly documented in source SQL. |
| `sha256_hex` | `character(64)` | YES | — | — | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'created'::character varying` | — | Not explicitly documented in source SQL. |
| `extracted_data` | `jsonb` | YES | — | — | Not explicitly documented in source SQL. |
| `error_code` | `character varying(80)` | YES | `` | — | Not explicitly documented in source SQL. |
| `retry_count` | `smallint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `next_attempt_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `locked_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `model_used` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `prompt_version` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `tokens_in` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `tokens_out` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `uploaded_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `processed_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `expires_at` | `timestamp with time zone` | NO | — | — | Not explicitly documented in source SQL. |
| `s3_deleted_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `data_purged_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`ocr_jobs_pkey`)
- **Foreign Keys:**
  - `ocr_jobs_batch_id_fkey`: `(batch_id)` -> `public.ocr_batches(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `ocr_jobs_finance_id_fkey`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_ocrj_batch_seq UNIQUE (batch_id, sequence_no)`
  - `CONSTRAINT uq_ocrj_s3 UNIQUE (s3_bucket, s3_key)`
- **Check Constraints:**
  - `CONSTRAINT chk_ocrj_json CHECK (((extracted_data IS NULL) OR (jsonb_typeof(extracted_data) = 'object'::text)))`
  - `CONSTRAINT chk_ocrj_status CHECK (((status)::text = ANY ((ARRAY['created'::character varying, 'uploaded'::character varying, 'queued'::character varying, 'processing'::character varying, 'complete'::character varying, 'needs_review'::character varying, 'failed'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (5):**
  - `idx_ocrj_batch`: `BTREE` on `(batch_id, sequence_no)`
  - `idx_ocrj_dedup`: `BTREE` on `(finance_id, sha256_hex)` `WHERE (((status)::text = 'complete'::text) AND (extracted_data IS NOT NULL))`
  - `idx_ocrj_expiry`: `BTREE` on `(expires_at)` `WHERE ((s3_deleted_at IS NULL) OR (data_purged_at IS NULL))`
  - `idx_ocrj_processing`: `BTREE` on `(locked_at)` `WHERE ((status)::text = 'processing'::text)`
  - `idx_ocrj_queue`: `BTREE` on `(next_attempt_at, created_at)` `WHERE ((status)::text = 'queued'::text)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `ocr_batches`
- **Triggers:** None
- **Referenced by Functions:** None

### `office_expenses`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Daily finance office income and expense entries.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `transaction_type` | `office_txn_type_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `expense_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `category` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `description` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `entered_by` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`office_expenses_pkey`)
- **Foreign Keys:**
  - `office_expenses_ibfk_1`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (5):**
  - `idx_oe_category`: `BTREE` on `(category)`
  - `idx_oe_entered_by`: `BTREE` on `(entered_by)`
  - `idx_oe_expense_date`: `BTREE` on `(expense_date)`
  - `idx_oe_finance_id`: `BTREE` on `(finance_id)`
  - `idx_oe_transaction_type`: `BTREE` on `(transaction_type)`
- **ENUM Usage:** `transaction_type` -> [`office_txn_type_enum`](./enums_documentation.md#office-txn-type-enum)
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `qr_login_sessions`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** QR-code-based session handoff table supporting either a staff user (`authenticated_user_id`) or customer account (`authenticated_account_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `session_token` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `device_info` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ip_address` | `character varying(45)` | YES | `` | — | Not explicitly documented in source SQL. |
| `status` | `qr_login_status_enum` | NO | `'pending'::qr_login_status_enum` | — | Not explicitly documented in source SQL. |
| `authenticated_user_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `authenticated_account_id` | `uuid` | YES | — | FK -> `customer_accounts(id)` | Not explicitly documented in source SQL. |
| `scanned_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `authenticated_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `expires_at` | `timestamp without time zone` | NO | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`qr_login_sessions_pkey`)
- **Foreign Keys:**
  - `fk_qls_account`: `(authenticated_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_qls_user`: `(authenticated_user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT qr_login_sessions_session_token_key UNIQUE (session_token)`
- **Check Constraints:**
  - `CONSTRAINT chk_qr_auth_target CHECK ((((authenticated_user_id IS NULL) AND (authenticated_account_id IS NULL)) OR ((authenticated_user_id IS NOT NULL) AND (authenticated_account_id IS NULL)) OR ((authenticated_user_id IS NULL) AND (authenticated_account_id IS NOT NULL))))`
- **Indexes (1):**
  - `idx_qls_token`: `BTREE` on `(session_token)`
- **ENUM Usage:** `status` -> [`qr_login_status_enum`](./enums_documentation.md#qr-login-status-enum)
- **Related Tables:** References: `customer_accounts`, `users`
- **Triggers:** None
- **Referenced by Functions:** None

### `recent_activity`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Per-tenant rolling feed of recent operational events (auto-pruned to latest 50 rows by payment processing).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `type` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `reference_id` | `character varying(100)` | YES | — | — | Not explicitly documented in source SQL. |
| `description` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `amount` | `numeric(15,2)` | YES | — | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`recent_activity_pkey`)
- **Foreign Keys:**
  - `recent_activity_finance_id_fkey`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (4):**
  - `idx_recent_activity_created_at`: `BTREE` on `(created_at)`
  - `idx_recent_activity_finance_date`: `BTREE` on `(finance_id, created_at)`
  - `idx_recent_activity_finance_id`: `BTREE` on `(finance_id)`
  - `idx_recent_activity_fin_created_desc`: `BTREE` on `(finance_id, created_at DESC)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** `fn_process_customer_payment()`

### `refresh_tokens`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Hashed persistent refresh tokens with device metadata and revocation timestamps for mobile/web sessions.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Customer App account owning this refresh token (`NOT NULL`; see conflict note regarding `chk_refresh_token_owner`). |
| `token_hash` | `character varying(255)` | NO | — | — | Unique cryptographic hash of the issued refresh token. |
| `device_id` | `character varying(150)` | YES | `` | — | Client device identifier for session management. |
| `device_name` | `character varying(150)` | YES | `` | — | Human-readable client device model/name. |
| `platform` | `character varying(20)` | YES | `` | — | Client platform identifier (e.g., `android`, `ios`, `web`). |
| `issued_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Timestamp when the token was issued. |
| `expires_at` | `timestamp without time zone` | NO | — | — | Expiration timestamp (90-day persistent mobile session policy). |
| `revoked_at` | `timestamp without time zone` | YES | — | — | Revocation timestamp if logged out or invalidated. |
| `last_used_at` | `timestamp without time zone` | YES | — | — | Timestamp of most recent token refresh. |
| `user_id` | `uuid` | YES | — | FK -> `users(id)` | Staff/agent user reference (constrained mutually exclusive with `customer_account_id` by `chk_refresh_token_owner`). |

- **Primary Key:** `(id)` (`refresh_tokens_pkey`)
- **Foreign Keys:**
  - `fk_refresh_tokens_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_refresh_tokens_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT refresh_tokens_token_hash_key UNIQUE (token_hash)`
- **Check Constraints:**
  - `CONSTRAINT chk_refresh_token_owner CHECK ((((customer_account_id IS NOT NULL) AND (user_id IS NULL)) OR ((customer_account_id IS NULL) AND (user_id IS NOT NULL))))`
- **Indexes (1):**
  - `idx_refresh_tokens_account`: `BTREE` on `(customer_account_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `customer_accounts`, `users`
- **Triggers:** None
- **Referenced by Functions:** None
- **Determinable Business Rules:**
  - SCHEMA CONFLICT ALERT: `customer_account_id` is `NOT NULL` while `chk_refresh_token_owner` allows `(customer_account_id IS NULL AND user_id IS NOT NULL)`, making staff-user rows impossible without a schema fix from the DB owner.

### `roles`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Hybrid RBAC roles combining 4 locked global system roles (`owner`, `admin`, `staff`, `agent`) and tenant-scoped custom roles.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `slug` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `name` | `character varying(80)` | NO | — | — | Not explicitly documented in source SQL. |
| `description` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `color_badge` | `character varying(24)` | NO | `'slate'::character varying` | — | Not explicitly documented in source SQL. |
| `is_system_role` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `permissions_version` | `integer` | NO | `1` | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_by_owner_id` | `uuid` | YES | — | FK -> `owner(id)` | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `updated_by_owner_id` | `uuid` | YES | — | FK -> `owner(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`pk_roles`)
- **Foreign Keys:**
  - `fk_roles_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_roles_created_by_owner`: `(created_by_owner_id)` -> `public.owner(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_roles_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_roles_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_roles_updated_by_owner`: `(updated_by_owner_id)` -> `public.owner(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_roles_reserved_slugs CHECK ((((is_system_role = true) AND ((slug)::text = ANY ((ARRAY['owner'::character varying, 'admin'::character varying, 'staff'::character varying, 'agent'::character varying])::text[]))) OR ((is_system_role = false) AND (lower((slug)::text) <> ALL (ARRAY['owner'::text, 'admin'::text, 'staff'::text, 'agent'::text])) AND (lower(btrim((name)::text)) <> ALL (ARRAY['owner'::text, 'admin'::text, 'staff'::text, 'agent'::text])))))`
  - `CONSTRAINT chk_roles_slug_fmt CHECK (((slug)::text ~ '^[a-z][a-z0-9_-]{1,49}$'::text))`
  - `CONSTRAINT chk_roles_system_tenant_xor CHECK ((((is_system_role = true) AND (finance_id IS NULL) AND (is_active = true)) OR ((is_system_role = false) AND (finance_id IS NOT NULL))))`
- **Indexes (4):**
  - `idx_roles_finance_active`: `BTREE` on `(finance_id, is_active)`
  - `ux_roles_system_slug`: UNIQUE `BTREE` on `(lower((slug)::text))` `WHERE (finance_id IS NULL)`
  - `ux_roles_tenant_name`: UNIQUE `BTREE` on `(finance_id, lower(btrim((name)::text)))` `WHERE (finance_id IS NOT NULL)`
  - `ux_roles_tenant_slug`: UNIQUE `BTREE` on `(finance_id, lower((slug)::text))` `WHERE (finance_id IS NOT NULL)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `owner`, `users`; Referenced by: `agent_invitations`, `finance_settings`, `role_permissions`, `user_allowed_companies`
- **Triggers (3):**
  - `trg_block_roles_truncate` (BEFORE TRUNCATE FOR EACH STATEMENT) -> `fn_trg_block_rbac_truncate()`
  - `trg_protect_system_roles` (BEFORE DELETE OR UPDATE FOR EACH ROW) -> `fn_trg_protect_system_roles()`
  - `trg_roles_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_rbac_touch_updated_at()`
- **Referenced by Functions:** `fn_trg_ai_sync_and_tenant_guard()`, `fn_trg_bump_role_perm_version()`, `fn_trg_uac_sync_and_tenant_guard()`

### `agent_invitations`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Direct and shareable-code staff/agent onboarding invitations with role binding, login-hour windows, and expiry/usage caps.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `invited_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `invited_by_owner_id` | `uuid` | YES | — | FK -> `owner(id)` | Not explicitly documented in source SQL. |
| `invite_type` | `character varying(20)` | NO | `'direct'::character varying` | — | Not explicitly documented in source SQL. |
| `user_id` | `uuid` | YES | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `invite_token` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `invitation_code` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `staff_code` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `assigned_role` | `user_role_enum` | NO | `'agent'::user_role_enum` | — | Not explicitly documented in source SQL. |
| `status` | `invitation_status_enum` | NO | `'pending'::invitation_status_enum` | — | Not explicitly documented in source SQL. |
| `login_time_from` | `time without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `login_time_to` | `time without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `max_uses` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `used_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `expires_at` | `timestamp without time zone` | NO | — | — | Not explicitly documented in source SQL. |
| `accepted_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `revoked_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `deleted_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `assigned_role_id` | `uuid` | NO | — | FK -> `roles(id)` | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`agent_invitations_pkey`)
- **Foreign Keys:**
  - `fk_ai_assigned_role`: `(assigned_role_id)` -> `public.roles(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_ai_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ai_invited_by`: `(invited_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_ai_invited_by_owner`: `(invited_by_owner_id)` -> `public.owner(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_ai_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT agent_invitations_invitation_code_key UNIQUE (invitation_code)`
  - `CONSTRAINT agent_invitations_invite_token_key UNIQUE (invite_token)`
- **Check Constraints:**
  - `CONSTRAINT chk_ai_assigned_role_not_owner CHECK ((assigned_role <> 'owner'::user_role_enum))`
  - `CONSTRAINT chk_ai_code_has_code CHECK ((((invite_type)::text <> 'code'::text) OR (invitation_code IS NOT NULL)))`
  - `CONSTRAINT chk_ai_invite_type CHECK (((invite_type)::text = ANY ((ARRAY['direct'::character varying, 'code'::character varying])::text[])))`
  - `CONSTRAINT chk_ai_max_uses CHECK (((max_uses IS NULL) OR (max_uses >= 1)))`
  - `CONSTRAINT chk_ai_used_count CHECK ((used_count >= 0))`
- **Indexes (7):**
  - `idx_ai_assigned_role_id`: `BTREE` on `(assigned_role_id)`
  - `idx_ai_finance_status`: `BTREE` on `(finance_id, status)`
  - `idx_ai_finance_type_created`: `BTREE` on `(finance_id, invite_type, created_at DESC)`
  - `idx_ai_invitation_code`: `BTREE` on `(invitation_code)`
  - `idx_ai_token`: `BTREE` on `(invite_token)`
  - `idx_ai_user_status`: `BTREE` on `(user_id, status)`
  - `ux_ai_pending_direct`: UNIQUE `BTREE` on `(finance_id, user_id)` `WHERE (((invite_type)::text = 'direct'::text) AND (status = 'pending'::invitation_status_enum))`
- **ENUM Usage:** `assigned_role` -> [`user_role_enum`](./enums_documentation.md#user-role-enum), `status` -> [`invitation_status_enum`](./enums_documentation.md#invitation-status-enum)
- **Related Tables:** References: `finance_detail`, `owner`, `roles`, `users`; Referenced by: `agent_invitation_redemptions`
- **Triggers (1):**
  - `trg_ai_sync_and_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_ai_sync_and_tenant_guard()`
- **Referenced by Functions:** None

### `agent_invitation_redemptions`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Audit junction recording each user's redemption of an `agent_invitations` record.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `invitation_id` | `uuid` | NO | — | FK -> `agent_invitations(id)` | Not explicitly documented in source SQL. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `invited_by_user_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `invited_by_owner_id` | `uuid` | YES | — | FK -> `owner(id)` | Not explicitly documented in source SQL. |
| `redeemed_at` | `timestamp with time zone` | NO | `now()` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`agent_invitation_redemptions_pkey`)
- **Foreign Keys:**
  - `fk_air_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_air_invitation`: `(invitation_id)` -> `public.agent_invitations(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_air_invited_by_owner`: `(invited_by_owner_id)` -> `public.owner(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_air_invited_by_user`: `(invited_by_user_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_air_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_air_invitation_user UNIQUE (invitation_id, user_id)`
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_air_finance_redeemed`: `BTREE` on `(finance_id, redeemed_at DESC)`
  - `idx_air_user`: `BTREE` on `(user_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `agent_invitations`, `finance_detail`, `owner`, `users`
- **Triggers:** None
- **Referenced by Functions:** None

### `finance_settings`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Per-finance-company operational configuration (83 columns): numbering ranges, interest/penalty/charge defaults, GST settings, login-location policies, and print preferences.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `loan_prefix` | `character varying(20)` | NO | `'HPL'::character varying` | — | Not explicitly documented in source SQL. |
| `loan_range_from` | `integer` | NO | `1` | — | Not explicitly documented in source SQL. |
| `loan_range_to` | `integer` | NO | `99999` | — | Not explicitly documented in source SQL. |
| `bill_prefix` | `character varying(20)` | NO | `'BILL'::character varying` | — | Not explicitly documented in source SQL. |
| `bill_range_from` | `integer` | NO | `1` | — | Not explicitly documented in source SQL. |
| `bill_range_to` | `integer` | NO | `99999` | — | Not explicitly documented in source SQL. |
| `default_interest_rate` | `numeric(5,2)` | NO | `24.00` | — | Not explicitly documented in source SQL. |
| `penalty_per_day` | `numeric(10,2)` | NO | `50.00` | — | Not explicitly documented in source SQL. |
| `penalty_grace_days` | `integer` | NO | `7` | — | Not explicitly documented in source SQL. |
| `document_charges` | `numeric(15,2)` | NO | `500.00` | — | Not explicitly documented in source SQL. |
| `broker_commission_percent` | `numeric(5,2)` | NO | `2.00` | — | Not explicitly documented in source SQL. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `auto_increment_bill_no` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `use_bill_seq_for_settlement` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `allow_manual_bill_no` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `require_bill_no` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `bill_padding_digits` | `smallint` | NO | `4` | — | Not explicitly documented in source SQL. |
| `voucher_auto_numbering` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `voucher_include_fy` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `voucher_fy_reset` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `voucher_allow_manual_override` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `voucher_padding_digits` | `smallint` | NO | `4` | — | Not explicitly documented in source SQL. |
| `lock_module_auto_numbers` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `auto_increment_staff_code` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `staff_code_prefix` | `character varying(15)` | NO | `'EMP'::character varying` | — | Not explicitly documented in source SQL. |
| `staff_code_padding` | `smallint` | NO | `3` | — | Not explicitly documented in source SQL. |
| `document_charge_mode` | `character varying(10)` | NO | `'fixed'::character varying` | — | Not explicitly documented in source SQL. |
| `consulting_document_charges` | `numeric(15,2)` | NO | `500.00` | — | Not explicitly documented in source SQL. |
| `reloan_document_charges` | `numeric(15,2)` | NO | `2000.00` | — | Not explicitly documented in source SQL. |
| `mi_loan_document_charges` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `lock_charges_owner_only` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `broker_commission_mode` | `character varying(10)` | NO | `'fixed'::character varying` | — | Not explicitly documented in source SQL. |
| `broker_commission_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `reloan_broker_commission` | `numeric(15,2)` | NO | `5000.00` | — | Not explicitly documented in source SQL. |
| `mi_loan_broker_commission` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `default_seizing_charge` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `default_seizing_godown_id` | `uuid` | YES | — | FK -> `godowns(id)` | Not explicitly documented in source SQL. |
| `auto_calculate_penalty` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `default_tenure_months` | `integer` | NO | `24` | — | Not explicitly documented in source SQL. |
| `default_vehicle_loan_type` | `character varying(40)` | NO | `'two_wheeler'::character varying` | — | Not explicitly documented in source SQL. |
| `default_consulting_loan_type` | `character varying(40)` | NO | `'three_wheeler'::character varying` | — | Not explicitly documented in source SQL. |
| `first_due_date_rule` | `character varying(20)` | NO | `'same_as_hp'::character varying` | — | Not explicitly documented in source SQL. |
| `default_payment_mode` | `character varying(20)` | NO | `'cash'::character varying` | — | Not explicitly documented in source SQL. |
| `default_secondary_payment_mode` | `character varying(20)` | NO | `'online'::character varying` | — | Not explicitly documented in source SQL. |
| `default_rc_holder` | `character varying(40)` | NO | `'Company'::character varying` | — | Not explicitly documented in source SQL. |
| `default_rc_status` | `character varying(30)` | NO | `'original'::character varying` | — | Not explicitly documented in source SQL. |
| `default_fuel_type` | `character varying(30)` | NO | `'petrol'::character varying` | — | Not explicitly documented in source SQL. |
| `auto_fill_today_hp_date` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `default_deposit_annual_rate` | `numeric(5,2)` | NO | `30.00` | — | Not explicitly documented in source SQL. |
| `default_mi_loan_annual_rate` | `numeric(5,2)` | NO | `30.00` | — | Not explicitly documented in source SQL. |
| `default_cash_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `default_bank_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `auto_close_on_zero_principal` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `require_accounting_ledger` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `default_hl_charge_type` | `character varying(40)` | NO | `'rto_charges'::character varying` | — | Not explicitly documented in source SQL. |
| `default_hl_payment_mode` | `character varying(20)` | NO | `'cash'::character varying` | — | Not explicitly documented in source SQL. |
| `default_hl_initial_rows` | `smallint` | NO | `5` | — | Not explicitly documented in source SQL. |
| `log_owner_location` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `prompt_owner_location_dialog` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `show_owner_location_in_logs` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `show_owner_in_login_report` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `show_staff_location_dialog` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `staff_login_location_policy` | `character varying(10)` | NO | `'prefer'::character varying` | — | Not explicitly documented in source SQL. |
| `flag_outside_office_logins` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `ip_mismatch_alert_km` | `integer` | NO | `150` | — | Not explicitly documented in source SQL. |
| `enable_login_reverse_geocode` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `default_staff_login_from` | `character varying(5)` | NO | `'09:00'::character varying` | — | Not explicitly documented in source SQL. |
| `default_staff_login_to` | `character varying(5)` | NO | `'18:00'::character varying` | — | Not explicitly documented in source SQL. |
| `default_staff_role` | `character varying(20)` | NO | `'agent'::character varying` | — | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `default_staff_role_id` | `uuid` | YES | `'00000000-0000-4000-8000-000000000004'::uuid` | FK -> `roles(id)` | Not explicitly documented in source SQL. |
| `gst_fee_rate_percent` | `numeric(5,2)` | NO | `18.00` | — | Not explicitly documented in source SQL. |
| `gst_pricing_mode` | `character varying(15)` | NO | `'exclusive'::character varying` | — | Not explicitly documented in source SQL. |
| `default_sac_code` | `character varying(10)` | NO | `'997113'::character varying` | — | Not explicitly documented in source SQL. |
| `tax_invoice_prefix` | `character varying(20)` | NO | `'INV'::character varying` | — | Not explicitly documented in source SQL. |
| `bill_of_supply_prefix` | `character varying(20)` | NO | `'BOS'::character varying` | — | Not explicitly documented in source SQL. |
| `credit_note_prefix` | `character varying(20)` | NO | `'CN'::character varying` | — | Not explicitly documented in source SQL. |
| `auto_issue_bos_on_emi` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `gst_tax_late_penalty` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `nbfc_itc_50_percent_option` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `print_preferences` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`finance_settings_pkey`)
- **Foreign Keys:**
  - `fk_fs_default_seizing_godown`: `(default_seizing_godown_id)` -> `public.godowns(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_fs_default_staff_role`: `(default_staff_role_id)` -> `public.roles(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_fs_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_fs_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_fs_default_bank_ledger`: `(default_bank_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
  - `fk_fs_default_cash_ledger`: `(default_cash_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
- **Unique Constraints:**
  - `CONSTRAINT finance_settings_finance_id_key UNIQUE (finance_id)`
- **Check Constraints:**
  - `CONSTRAINT chk_fs_015_bounds CHECK ((((bill_padding_digits >= 1) AND (bill_padding_digits <= 10)) AND ((voucher_padding_digits >= 1) AND (voucher_padding_digits <= 10)) AND ((staff_code_padding >= 1) AND (staff_code_padding <= 8)) AND ((document_charge_mode)::text = ANY ((ARRAY['fixed'::character varying, 'percent'::character varying])::text[])) AND ((broker_commission_mode)::text = ANY ((ARRAY['fixed'::character varying, 'percent'::character varying])::text[])) AND (consulting_document_charges >= (0)::numeric) AND (reloan_document_charges >= (0)::numeric) AND (mi_loan_document_charges >= (0)::numeric) AND (broker_commission_amount >= (0)::numeric) AND (reloan_broker_commission >= (0)::numeric) AND (mi_loan_broker_commission >= (0)::numeric) AND (default_seizing_charge >= (0)::numeric) AND ((default_tenure_months >= 1) AND (default_tenure_months <= 360)) AND ((first_due_date_rule)::text = ANY ((ARRAY['same_as_hp'::character varying, 'plus_one_month'::character varying])::text[])) AND (default_deposit_annual_rate >= (0)::numeric) AND (default_mi_loan_annual_rate >= (0)::numeric) AND ((default_hl_initial_rows >= 1) AND (default_hl_initial_rows <= 50)) AND ((staff_login_location_policy)::text = ANY ((ARRAY['off'::character varying, 'prefer'::character varying, 'strict'::character varying])::text[])) AND (ip_mismatch_alert_km >= 1) AND ((default_staff_role)::text = ANY ((ARRAY['owner'::character varying, 'admin'::character varying, 'staff'::character varying, 'agent'::character varying])::text[])) AND (loan_range_from >= 1) AND (loan_range_to >= loan_range_from) AND (bill_range_from >= 1) AND (bill_range_to >= bill_range_from)))`
  - `CONSTRAINT chk_fs_default_sac_code CHECK (((default_sac_code)::text ~ '^[0-9]{4,8}$'::text))`
  - `CONSTRAINT chk_fs_gst_fee_rate CHECK (((gst_fee_rate_percent >= 0.00) AND (gst_fee_rate_percent <= 28.00)))`
  - `CONSTRAINT chk_fs_gst_pricing_mode CHECK (((gst_pricing_mode)::text = ANY ((ARRAY['exclusive'::character varying, 'inclusive'::character varying])::text[])))`
  - `CONSTRAINT finance_settings_broker_commission_percent_check CHECK ((broker_commission_percent >= (0)::numeric))`
  - `CONSTRAINT finance_settings_default_interest_rate_check CHECK ((default_interest_rate >= (0)::numeric))`
  - `CONSTRAINT finance_settings_document_charges_check CHECK ((document_charges >= (0)::numeric))`
  - `CONSTRAINT finance_settings_penalty_grace_days_check CHECK ((penalty_grace_days >= 0))`
  - `CONSTRAINT finance_settings_penalty_per_day_check CHECK ((penalty_per_day >= (0)::numeric))`
- **Indexes (1):**
  - `idx_fs_default_staff_role_id`: `BTREE` on `(default_staff_role_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `acc_ledgers`, `finance_detail`, `godowns`, `roles`, `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_allocate_next_hplno()`, `get_next_hplno()`

### `role_permissions`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Junction table assigning `permissions.code` grants to `roles.id` (protected by RBAC version-bump and owner-lock triggers).
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `role_id` | `uuid` | NO | — | PK; FK -> `roles(id)` | Not explicitly documented in source SQL. |
| `permission_code` | `character varying(80)` | NO | — | PK; FK -> `permissions(code)` | Not explicitly documented in source SQL. |
| `granted_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(role_id, permission_code)` (`pk_role_permissions`)
- **Foreign Keys:**
  - `fk_rp_permission`: `(permission_code)` -> `public.permissions(code)` (`ON DELETE CASCADE`, `ON UPDATE CASCADE`)
  - `fk_rp_role`: `(role_id)` -> `public.roles(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_rp_permission_code`: `BTREE` on `(permission_code)`
- **ENUM Usage:** None
- **Related Tables:** References: `permissions`, `roles`
- **Triggers (3):**
  - `trg_block_role_permissions_truncate` (BEFORE TRUNCATE FOR EACH STATEMENT) -> `fn_trg_block_rbac_truncate()`
  - `trg_bump_role_perm_version` (AFTER INSERT OR DELETE OR UPDATE FOR EACH ROW) -> `fn_trg_bump_role_perm_version()`
  - `trg_protect_owner_role_permissions` (BEFORE DELETE OR UPDATE FOR EACH ROW) -> `fn_trg_protect_owner_role_permissions()`
- **Referenced by Functions:** None

### `rsp_bank_master`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Partner RSP / refinance bank rate card master per finance company.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `bank_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `interest_percent` | `numeric(5,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `validity_months` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `interest_after_validity` | `numeric(5,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `processing_charges` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `appraiser_commission` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `min_amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `max_amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`rsp_bank_master_pkey`)
- **Foreign Keys:**
  - `fk_rsp_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_rsp_amounts CHECK (((max_amount IS NULL) OR (min_amount IS NULL) OR (max_amount >= min_amount)))`
  - `CONSTRAINT rsp_bank_master_appraiser_commission_check CHECK ((appraiser_commission >= (0)::numeric))`
  - `CONSTRAINT rsp_bank_master_interest_after_validity_check CHECK ((interest_after_validity >= (0)::numeric))`
  - `CONSTRAINT rsp_bank_master_interest_percent_check CHECK ((interest_percent >= (0)::numeric))`
  - `CONSTRAINT rsp_bank_master_max_amount_check CHECK (((max_amount IS NULL) OR (max_amount >= (0)::numeric)))`
  - `CONSTRAINT rsp_bank_master_min_amount_check CHECK (((min_amount IS NULL) OR (min_amount >= (0)::numeric)))`
  - `CONSTRAINT rsp_bank_master_processing_charges_check CHECK ((processing_charges >= (0)::numeric))`
  - `CONSTRAINT rsp_bank_master_validity_months_check CHECK ((validity_months > 0))`
- **Indexes (1):**
  - `idx_rsp_finance_active`: `BTREE` on `(finance_id, is_active)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `staff_payroll_records`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Monthly computed staff payroll records including attendance proration, collection commission, allowances, deductions, and disbursement status.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `payroll_month` | `character varying(7)` | NO | — | — | Not explicitly documented in source SQL. |
| `base_salary` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `total_working_days` | `smallint` | NO | `30` | — | Not explicitly documented in source SQL. |
| `present_days` | `smallint` | NO | `30` | — | Not explicitly documented in source SQL. |
| `total_collections_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `total_collection_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `commission_earned` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `allowance_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `bonus_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `gross_salary` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `advance_deduction` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `variance_deduction` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `pf_deduction` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `esi_deduction` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `other_deductions` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `net_salary` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `payment_status` | `payroll_payment_status_enum` | NO | `'draft'::payroll_payment_status_enum` | — | Not explicitly documented in source SQL. |
| `payment_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `payment_mode` | `pay_mode_enum` | YES | `'bank'::pay_mode_enum` | — | Not explicitly documented in source SQL. |
| `transaction_ref` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `processed_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`staff_payroll_records_pkey`)
- **Foreign Keys:**
  - `fk_spr_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_spr_processed_by`: `(processed_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_spr_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT staff_payroll_finance_user_month_key UNIQUE (finance_id, user_id, payroll_month)`
- **Check Constraints:**
  - `CONSTRAINT staff_payroll_records_advance_deduction_check CHECK ((advance_deduction >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_allowance_amount_check CHECK ((allowance_amount >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_base_salary_check CHECK ((base_salary >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_bonus_amount_check CHECK ((bonus_amount >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_commission_earned_check CHECK ((commission_earned >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_esi_deduction_check CHECK ((esi_deduction >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_gross_salary_check CHECK ((gross_salary >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_net_salary_check CHECK ((net_salary >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_other_deductions_check CHECK ((other_deductions >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_pf_deduction_check CHECK ((pf_deduction >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_present_days_check CHECK ((present_days >= 0))`
  - `CONSTRAINT staff_payroll_records_total_collection_amount_check CHECK ((total_collection_amount >= (0)::numeric))`
  - `CONSTRAINT staff_payroll_records_total_working_days_check CHECK ((total_working_days > 0))`
  - `CONSTRAINT staff_payroll_records_variance_deduction_check CHECK ((variance_deduction >= (0)::numeric))`
- **Indexes (2):**
  - `idx_spr_status`: `BTREE` on `(payment_status)`
  - `idx_spr_user_month`: `BTREE` on `(user_id, payroll_month)`
- **ENUM Usage:** `payment_status` -> [`payroll_payment_status_enum`](./enums_documentation.md#payroll-payment-status-enum), `payment_mode` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum)
- **Related Tables:** References: `finance_detail`, `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_calculate_staff_monthly_payroll()`, `fn_disburse_staff_salary()`

### `staff_salary_advances`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Staff salary advance requests, approvals, disbursement tracking, and remaining balance for payroll deduction.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `advance_amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `reason` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `requested_date` | `date` | NO | `CURRENT_DATE` | — | Not explicitly documented in source SQL. |
| `approved_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `approved_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `disbursed_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `status` | `salary_advance_status_enum` | NO | `'requested'::salary_advance_status_enum` | — | Not explicitly documented in source SQL. |
| `monthly_deduction_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `remaining_balance` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`staff_salary_advances_pkey`)
- **Foreign Keys:**
  - `fk_ssa_approved_by`: `(approved_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_ssa_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ssa_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT staff_salary_advances_advance_amount_check CHECK ((advance_amount > (0)::numeric))`
  - `CONSTRAINT staff_salary_advances_monthly_deduction_amount_check CHECK ((monthly_deduction_amount >= (0)::numeric))`
  - `CONSTRAINT staff_salary_advances_remaining_balance_check CHECK ((remaining_balance >= (0)::numeric))`
- **Indexes (1):**
  - `idx_ssa_user_status`: `BTREE` on `(user_id, status)`
- **ENUM Usage:** `status` -> [`salary_advance_status_enum`](./enums_documentation.md#salary-advance-status-enum)
- **Related Tables:** References: `finance_detail`, `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_calculate_staff_monthly_payroll()`, `fn_disburse_staff_salary()`

### `staff_salary_structures`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Per-staff base salary, daily allowance, collection commission/incentive rates, PF/ESI deductions, and payout bank details.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `base_salary` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `daily_allowance` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `commission_percent` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `incentive_per_collection` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `pf_deduction` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `esi_deduction` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `bank_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `bank_account_no` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `bank_ifsc` | `character varying(11)` | YES | `` | — | Not explicitly documented in source SQL. |
| `pan_number` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `effective_from` | `date` | NO | `CURRENT_DATE` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`staff_salary_structures_pkey`)
- **Foreign Keys:**
  - `fk_sss_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_sss_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT staff_salary_structures_base_salary_check CHECK ((base_salary >= (0)::numeric))`
  - `CONSTRAINT staff_salary_structures_commission_percent_check CHECK ((commission_percent >= (0)::numeric))`
  - `CONSTRAINT staff_salary_structures_daily_allowance_check CHECK ((daily_allowance >= (0)::numeric))`
  - `CONSTRAINT staff_salary_structures_esi_deduction_check CHECK ((esi_deduction >= (0)::numeric))`
  - `CONSTRAINT staff_salary_structures_incentive_per_collection_check CHECK ((incentive_per_collection >= (0)::numeric))`
  - `CONSTRAINT staff_salary_structures_pf_deduction_check CHECK ((pf_deduction >= (0)::numeric))`
- **Indexes (2):**
  - `idx_sss_user_finance`: `BTREE` on `(user_id, finance_id)`
  - `ux_sss_active_user_finance`: UNIQUE `BTREE` on `(finance_id, user_id)` `WHERE (is_active = true)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_calculate_staff_monthly_payroll()`

### `support_tickets`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Customer Mobile App support tickets linked to customer accounts, finance companies, and assigned staff.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `category` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `subject` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `description` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `status` | `support_ticket_status_enum` | NO | `'open'::support_ticket_status_enum` | — | Not explicitly documented in source SQL. |
| `assigned_to` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `resolved_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ticket_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `priority` | `support_priority_enum` | NO | `'medium'::support_priority_enum` | — | Not explicitly documented in source SQL. |
| `resolved_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`support_tickets_pkey`)
- **Foreign Keys:**
  - `fk_ticket_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ticket_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ticket_resolved_by`: `(resolved_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_ticket_staff`: `(assigned_to)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_ticket_account`: `BTREE` on `(customer_account_id)`
  - `idx_ticket_status`: `BTREE` on `(status)`
- **ENUM Usage:** `status` -> [`support_ticket_status_enum`](./enums_documentation.md#support-ticket-status-enum), `priority` -> [`support_priority_enum`](./enums_documentation.md#support-priority-enum)
- **Related Tables:** References: `customer_accounts`, `finance_detail`, `users`
- **Triggers:** None
- **Referenced by Functions:** None

### `tenant_document_counters`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Atomic row-locked sequential numbering counters per `(finance_id, doc_type)` for HPL numbers, receipts, bills, batches, and staff codes.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `doc_type` | `character varying(40)` | NO | — | PK | Not explicitly documented in source SQL. |
| `last_number` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(finance_id, doc_type)` (`tenant_document_counters_pkey`)
- **Foreign Keys:**
  - `fk_tdc_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_tdc_doc_type CHECK (((doc_type)::text = ANY ((ARRAY['hplno'::character varying, 'deposit_ledger'::character varying, 'deposit_receipt'::character varying, 'binding_loan_ledger'::character varying, 'binding_loan_receipt'::character varying, 'field_posting_batch'::character varying, 'hl_charge_batch'::character varying, 'payment_bill'::character varying, 'staff_code'::character varying])::text[])))`
  - `CONSTRAINT chk_tdc_last_number_nonneg CHECK ((last_number >= 0))`
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** `fn_allocate_next_hplno()`, `fn_next_tenant_doc_number()`, `fn_set_tenant_doc_counter()`, `get_next_hplno()`

### `idempotency_keys`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Tenant-scoped API idempotency store caching request hashes and serialized JSON responses for 24 hours.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `scope` | `character varying(64)` | NO | — | PK | Not explicitly documented in source SQL. |
| `idempotency_key` | `character varying(128)` | NO | — | PK | Not explicitly documented in source SQL. |
| `request_hash` | `character varying(64)` | NO | — | — | Not explicitly documented in source SQL. |
| `status_code` | `smallint` | NO | `200` | — | Not explicitly documented in source SQL. |
| `response_body` | `jsonb` | NO | — | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `expires_at` | `timestamp with time zone` | NO | `(CURRENT_TIMESTAMP + '24:00:00'::interval)` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(finance_id, scope, idempotency_key)` (`idempotency_keys_pkey`)
- **Foreign Keys:**
  - `fk_idem_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_idempotency_keys_expires_at`: `BTREE` on `(expires_at)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `user_allowed_companies`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Multi-tenant membership mapping `users.id` to authorized `finance_detail.id` companies with RBAC `role_id`, legacy `role`, and allowed login hours.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `role` | `user_role_enum` | NO | `'agent'::user_role_enum` | — | Not explicitly documented in source SQL. |
| `login_time_from` | `time without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `login_time_to` | `time without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `last_accessed_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `assigned_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `is_active` | `smallint` | NO | `1` | — | Active status flag controlling whether the record is active. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `role_id` | `uuid` | NO | — | FK -> `roles(id)` | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`user_allowed_companies_pkey`)
- **Foreign Keys:**
  - `fk_uac_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_uac_role`: `(role_id)` -> `public.roles(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_uac_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT user_allowed_companies_user_finance_key UNIQUE (user_id, finance_id)`
- **Check Constraints:** None
- **Indexes (6):**
  - `idx_uac_finance_id`: `BTREE` on `(finance_id)`
  - `idx_uac_finance_role`: `BTREE` on `(finance_id, role, is_active)`
  - `idx_uac_finance_role_id`: `BTREE` on `(finance_id, role_id, is_active)`
  - `idx_uac_user_active`: `BTREE` on `(user_id, is_active)`
  - `idx_uac_user_fin_active`: `BTREE` on `(user_id, finance_id, is_active)`
  - `idx_uac_user_id`: `BTREE` on `(user_id)`
- **ENUM Usage:** `role` -> [`user_role_enum`](./enums_documentation.md#user-role-enum)
- **Related Tables:** References: `finance_detail`, `roles`, `users`
- **Triggers (1):**
  - `trg_uac_sync_and_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_uac_sync_and_tenant_guard()`
- **Referenced by Functions:** None

### `users_details`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Tenant-scoped HR/staff profile details (staff code, salary defaults, KYC/bank/PF/ESI identifiers).
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `user_id` | `uuid` | YES | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `staff_name` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `staff_code` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `father_spouse_name` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `experience_years` | `integer` | YES | `0` | — | Not explicitly documented in source SQL. |
| `education_qualification` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `photo` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `joining_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `basic_salary` | `numeric(12,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `daily_allowance` | `numeric(10,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `commission_percent` | `numeric(5,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `bank_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `bank_account_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `bank_ifsc` | `character varying(11)` | YES | `` | — | Not explicitly documented in source SQL. |
| `pan_number` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `pf_number` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `esi_number` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`users_details_pkey`)
- **Foreign Keys:**
  - `fk_users_details_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_users_details_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT users_details_staff_code_finance_id_key UNIQUE (staff_code, finance_id)`
- **Check Constraints:** None
- **Indexes (9):**
  - `idx_ud_finance_created`: `BTREE` on `(finance_id, created_at)`
  - `idx_ud_finance_id`: `BTREE` on `(finance_id)`
  - `idx_ud_finance_joining_date`: `BTREE` on `(finance_id, joining_date)`
  - `idx_ud_finance_staff_name`: `BTREE` on `(finance_id, staff_name)`
  - `idx_ud_joining_date`: `BTREE` on `(joining_date)`
  - `idx_ud_staff_code_finance_comp`: `BTREE` on `(staff_code, finance_id, staff_name)`
  - `idx_ud_staff_name`: `BTREE` on `(staff_name)`
  - `idx_ud_user_id`: `BTREE` on `(user_id)`
  - `uq_users_details_user_finance`: UNIQUE `BTREE` on `(user_id, finance_id)` `WHERE (user_id IS NOT NULL)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_calculate_staff_monthly_payroll()`, `fn_existing_max_doc_number()`

### `vehicle_info`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Vehicle Inventory, Marketplace & Recovery
- **Purpose:** Shared vehicle make/model/year/specification catalog (brand, model, fuel, engine, transmission, body type, base price).
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `brand` | `character varying(100)` | NO | — | — | Vehicle manufacturer/brand name. |
| `model_name` | `character varying(255)` | NO | — | — | Vehicle model name. |
| `make_year` | `smallint` | NO | — | — | Manufacturing year. |
| `fuel_type` | `fuel_type_enum` | NO | — | — | Fuel category (`fuel_type_enum`). |
| `engine_capacity` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `fuel_tank_capacity` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `max_torque` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `top_speed` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `mileage` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `transmission` | `transmission_enum` | YES | — | — | Transmission type (`transmission_enum`). |
| `seating_capacity` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `body_type` | `body_type_enum` | YES | — | — | Vehicle category/body type (`body_type_enum`) used for Customer App category filtering. |
| `base_price` | `numeric(12,2)` | NO | — | — | Reference catalog base price. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`vehicle_info_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (7):**
  - `idx_vi_base_price`: `BTREE` on `(base_price)`
  - `idx_vi_body_type`: `BTREE` on `(body_type)`
  - `idx_vi_brand`: `BTREE` on `(brand)`
  - `idx_vi_brand_model`: `BTREE` on `(brand, model_name)`
  - `idx_vi_fuel_type`: `BTREE` on `(fuel_type)`
  - `idx_vi_make_year`: `BTREE` on `(make_year)`
  - `idx_vi_model_name`: `BTREE` on `(model_name)`
- **ENUM Usage:** `fuel_type` -> [`fuel_type_enum`](./enums_documentation.md#fuel-type-enum), `transmission` -> [`transmission_enum`](./enums_documentation.md#transmission-enum), `body_type` -> [`body_type_enum`](./enums_documentation.md#body-type-enum)
- **Related Tables:** Referenced by: `vehicle_detail`
- **Triggers:** None
- **Referenced by Functions:** `fn_get_precall_memory_bundle()`

### `vehicle_detail`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Vehicle Inventory, Marketplace & Recovery
- **Purpose:** Finance-owned vehicle inventory units with unique registration/chassis/engine numbers, pricing, `emi_from`, `minimum_down_payment`, RC/FC/insurance status, and marketplace `status` (`hosted` = live).
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `vehicle_info_id` | `uuid` | YES | — | FK -> `vehicle_info(id)` | Reference to shared catalog specs in `vehicle_info.id`. |
| `vehicle_number` | `character varying(100)` | NO | — | — | Globally unique vehicle registration plate number. |
| `vehicle_modal` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `chassis_number` | `character varying(255)` | YES | `` | — | Globally unique chassis/VIN identifier. |
| `engine_number` | `character varying(255)` | YES | `` | — | Globally unique engine serial number. |
| `num_owner` | `integer` | YES | `1` | — | Number of previous vehicle owners (default `1`). |
| `trip_driven` | `integer` | YES | `0` | — | Odometer kilometers driven (default `0`). |
| `color` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `variant` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `selling_price` | `numeric(12,2)` | YES | `` | — | Marketplace listing selling price displayed for hosted vehicles. |
| `emi_from` | `numeric(10,2)` | YES | `` | — | Indicative starting monthly EMI displayed on marketplace cards. |
| `base_price` | `numeric(12,2)` | NO | — | — | Base acquisition/valuation price of the vehicle. |
| `final_price` | `numeric(12,2)` | NO | — | — | Final valuation/sale price of the vehicle. |
| `status` | `vehicle_status_enum` | YES | `'available'::vehicle_status_enum` | — | Inventory lifecycle status (`vehicle_status_enum`). **STRICT RULE:** Only `'hosted'` vehicles may be returned to the Customer App marketplace. |
| `created_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `selling_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `deal_type` | `deal_type_enum` | NO | — | — | Business deal type (`'finance'` or `'consulting'`). |
| `rc_holder` | `rc_holder_enum` | YES | `'Company'::rc_holder_enum` | — | Current custodian of the Registration Certificate (`rc_holder_enum`). |
| `rc_status` | `rc_status_enum` | YES | `'original'::rc_status_enum` | — | Condition/type of Registration Certificate (`rc_status_enum`). |
| `fc_expiry_date` | `date` | YES | — | — | Fitness Certificate expiry date. |
| `insurance_expiry_date` | `date` | YES | — | — | Vehicle insurance policy expiry date. |
| `remarks` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `minimum_down_payment` | `numeric(12,2)` | YES | `` | — | Minimum upfront down payment required to apply for financing on this vehicle. |

- **Primary Key:** `(id)` (`vehicle_detail_pkey`)
- **Foreign Keys:**
  - `fk_vehicle_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE NO ACTION`, `ON UPDATE NO ACTION`)
  - `fk_vehicle_info`: `(vehicle_info_id)` -> `public.vehicle_info(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT vehicle_detail_chassis_number_key UNIQUE (chassis_number)`
  - `CONSTRAINT vehicle_detail_engine_number_key UNIQUE (engine_number)`
  - `CONSTRAINT vehicle_detail_vehicle_number_key UNIQUE (vehicle_number)`
- **Check Constraints:** None
- **Indexes (11):**
  - `idx_vd_created_date`: `BTREE` on `(created_date)`
  - `idx_vd_finance_id`: `BTREE` on `(finance_id)`
  - `idx_vd_selling_date`: `BTREE` on `(selling_date)`
  - `idx_vd_status`: `BTREE` on `(status)`
  - `idx_vd_vehicle_info`: `BTREE` on `(vehicle_info_id)`
  - `idx_vd_vehicle_prefix`: `BTREE` on `("left"((vehicle_number)::text, 2))`
  - `idx_vehicle_detail_finance_vehno_lower`: `BTREE` on `(finance_id, lower((vehicle_number)::text))`
  - `idx_vehicle_minimum_down_payment`: `BTREE` on `(minimum_down_payment)`
  - `idx_vd_fin_status_created_desc`: `BTREE` on `(finance_id, status, created_at DESC, id DESC)`
  - `idx_vd_fin_created_desc`: `BTREE` on `(finance_id, created_at DESC, id DESC)`
  - `idx_vd_vehno_trgm`: `GIN` on `(vehicle_number gin_trgm_ops)`
- **ENUM Usage:** `status` -> [`vehicle_status_enum`](./enums_documentation.md#vehicle-status-enum), `deal_type` -> [`deal_type_enum`](./enums_documentation.md#deal-type-enum), `rc_holder` -> [`rc_holder_enum`](./enums_documentation.md#rc-holder-enum), `rc_status` -> [`rc_status_enum`](./enums_documentation.md#rc-status-enum)
- **Related Tables:** References: `finance_detail`, `vehicle_info`; Referenced by: `acc_cost_centres`, `acc_ledgers`, `acc_vouchers`, `customers`, `loan_applications`, `loans`, `seizing_vehicle`, `vehicle_assured`, `vehicle_custody_records`, `vehicle_expenses`, `vehicle_media`, `wishlist`
- **Triggers:** None
- **Referenced by Functions:** `fn_get_precall_memory_bundle()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_loan_application()`
- **Determinable Business Rules:**
  - STRICT CUSTOMER APP VISIBILITY RULE: Only rows with `status = 'hosted'` belonging to an active online-plan finance company may be returned in Customer App marketplace endpoints.
  - `vehicle_number`, `chassis_number`, and `engine_number` are globally UNIQUE across all tenants.

### `customers`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Borrower Profiles, KYC, Contacts & Locations
- **Purpose:** Finance-company-scoped borrower profile linked to HPL number, loan status, vehicle, Aadhaar/govt ID, and home GPS coordinates.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `hplno` | `integer` | YES | — | — | Hire-Purchase Loan sequence number unique per finance company (allocated via `fn_allocate_next_hplno`). |
| `loan_status` | `loan_status_enum` | NO | — | — | Borrower loan lifecycle status (`'active'`, `'close'`, `'seized'`); updates trigger Voice AI reconciliation. |
| `broker_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `cname` | `character varying(100)` | NO | — | — | Borrower full name. |
| `cfname_value` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `cfname_unit` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `date_of_birth` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `gender` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `vehicle_id` | `uuid` | YES | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `aadhar_id` | `character varying(12)` | YES | `` | — | 12-digit Aadhaar unique per `(finance_id, aadhar_id)`; insert/update triggers `trg_customers_auto_link` to populate `mob_customers`. |
| `other_govt_id_type` | `govt_id_type_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `other_govt_id_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `profession` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `work_office_address` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `home_latitude` | `numeric(10,7)` | YES | `` | — | Customer home GPS latitude used as geofence anchor by `fn_record_customer_live_location()`. |
| `home_longitude` | `numeric(10,7)` | YES | `` | — | Customer home GPS longitude used as geofence anchor by `fn_record_customer_live_location()`. |
| `home_address` | `text` | YES | — | — | Formatted home address text. |
| `current_address` | `text` | YES | — | — | Current residential address text. |

- **Primary Key:** `(id)` (`customers_pkey`)
- **Foreign Keys:**
  - `fk_customers_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_customers_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT ux_customers_finance_aadhar UNIQUE (finance_id, aadhar_id)`
- **Check Constraints:**
  - `CONSTRAINT chk_customers_dob_not_future CHECK (((date_of_birth IS NULL) OR (date_of_birth <= CURRENT_DATE)))`
  - `CONSTRAINT chk_customers_gender CHECK (((gender IS NULL) OR ((gender)::text = ANY ((ARRAY['male'::character varying, 'female'::character varying])::text[]))))`
- **Indexes (8):**
  - `idx_customers_finance_cname_lower`: `BTREE` on `(finance_id, lower((cname)::text))`
  - `idx_customers_finance_hplno`: `BTREE` on `(finance_id, hplno)`
  - `ux_customers_finance_hplno`: UNIQUE `BTREE` on `(finance_id, hplno)` `WHERE (hplno IS NOT NULL)`
  - `idx_customers_loan_status`: `BTREE` on `(loan_status)`
  - `idx_customers_vehicle_id`: `BTREE` on `(vehicle_id)`
  - `idx_customers_fin_status_hplno`: `BTREE` on `(finance_id, loan_status, hplno ASC, id ASC)`
  - `idx_customers_fin_hplno_id`: `BTREE` on `(finance_id, hplno ASC, id ASC)`
  - `idx_customers_cname_trgm`: `GIN` on `(cname gin_trgm_ops)`
- **ENUM Usage:** `loan_status` -> [`loan_status_enum`](./enums_documentation.md#loan-status-enum), `other_govt_id_type` -> [`govt_id_type_enum`](./enums_documentation.md#govt-id-type-enum)
- **Related Tables:** References: `finance_detail`, `vehicle_detail`; Referenced by: `acc_ledgers`, `acc_vouchers`, `ai_call_queue_items`, `ai_conversations`, `ai_customer_memory`, `ai_telecalling_call_logs`, `ai_telecalling_leads`, `assignment_history`, `bad_debt_records`, `binding_loan_ledgers`, `contacts`, `customer_agent_assignments`, `customer_live_locations`, `field_posting_items`, `guardians`, `history_entries`, `hl_charge_items`, `loan_applications`, `loan_charge_invoices`, `loans`, `mob_customers`, `mobile_app_payment`, `promise_to_pay`, `qr_payment_requests`, `seizing_vehicle`, `staff_customer_visits`, `sub_due`, `vehicle_custody_records`, `voice_call_biometrics`, `voice_call_summaries`, `voice_callbacks`, `voice_contact_suppressions`, `voice_customer_memory`, `voice_speaker_profiles`
- **Triggers (2):**
  - `trg_customers_auto_link` (AFTER INSERT OR UPDATE OF aadhar_id FOR EACH ROW) -> `fn_auto_link_mob_customer()`
  - `trg_voice_reconcile_on_customer_status` (AFTER UPDATE OF loan_status FOR EACH ROW WHEN `((new.loan_status IS DISTINCT FROM old.loan_status))`) -> `fn_trg_voice_reconcile_on_customer_status()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
- **Referenced by Functions:** `fn_allocate_next_hplno()`, `fn_auto_link_mob_customer()`, `fn_calculate_customer_due_summary()`, `fn_calculate_loan_ledger_summary()`, `fn_check_voice_call_eligibility()`, `fn_existing_max_doc_number()`, `fn_get_precall_memory_bundle()`, `fn_get_voice_loan_financial_facts()`, `fn_process_customer_payment()`, `fn_record_customer_live_location()`, `fn_refresh_daily_overdue_leads()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_loan_application()`, `get_next_hplno()`
- **Determinable Business Rules:**
  - Trigger `trg_customers_auto_link` automatically creates cross-finance links in `mob_customers` whenever `aadhar_id` matches an existing linked Customer App account.

### `binding_loan_ledgers`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Monthly-interest pro-note outward lending ledgers with principal, agreed monthly interest, pro-note file path, and accounting links.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `loan_no` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `customer_id` | `uuid` | YES | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `party_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `father_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `phone_no` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `govt_id_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `address_id` | `uuid` | YES | — | FK -> `addresses(id)` | Not explicitly documented in source SQL. |
| `bank_account_id` | `uuid` | YES | — | FK -> `bank_accounts(id)` | Not explicitly documented in source SQL. |
| `principal_amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `annual_interest_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `monthly_interest_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `agreed_monthly_interest` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `loan_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `payment_mode` | `pay_mode_enum` | NO | `'cash'::pay_mode_enum` | — | Not explicitly documented in source SQL. |
| `payment_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `documentation_charge` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `broker_commission` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `broker_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `pro_note_file_path` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `party_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | FK -> `acc_vouchers(id)` | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'active'::character varying` | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`binding_loan_ledgers_pkey`)
- **Foreign Keys:**
  - `fk_binding_loans_address`: `(address_id)` -> `public.addresses(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_binding_loans_bank_account`: `(bank_account_id)` -> `public.bank_accounts(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_binding_loans_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_binding_loans_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_binding_loans_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_binding_loans_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_binding_loans_party_ledger`: `(party_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
  - `fk_binding_loans_pay_ledger`: `(payment_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
  - `fk_binding_loans_voucher`: `(voucher_id)` -> `public.acc_vouchers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
- **Unique Constraints:**
  - `CONSTRAINT uq_binding_loan_ledgers_finance_no UNIQUE (finance_id, loan_no)`
- **Check Constraints:**
  - `CONSTRAINT chk_binding_loans_amounts CHECK (((loan_no > 0) AND (principal_amount > (0)::numeric) AND (annual_interest_rate >= (0)::numeric) AND (monthly_interest_rate >= (0)::numeric) AND (agreed_monthly_interest >= (0)::numeric) AND (documentation_charge >= (0)::numeric) AND (broker_commission >= (0)::numeric)))`
  - `CONSTRAINT chk_binding_loans_status CHECK (((status)::text = ANY ((ARRAY['active'::character varying, 'closed'::character varying, 'seized'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (11):**
  - `idx_binding_loans_address`: `BTREE` on `(address_id)` `WHERE (address_id IS NOT NULL)`
  - `idx_binding_loans_bank_account`: `BTREE` on `(bank_account_id)` `WHERE (bank_account_id IS NOT NULL)`
  - `idx_binding_loans_customer`: `BTREE` on `(customer_id)` `WHERE (customer_id IS NOT NULL)`
  - `idx_binding_loans_finance_broker`: `BTREE` on `(finance_id, broker_name)` `WHERE (broker_name IS NOT NULL)`
  - `idx_binding_loans_finance_date`: `BTREE` on `(finance_id, loan_date DESC)`
  - `idx_binding_loans_finance_party_lower`: `BTREE` on `(finance_id, lower((party_name)::text))`
  - `idx_binding_loans_finance_phone`: `BTREE` on `(finance_id, phone_no)` `WHERE (phone_no IS NOT NULL)`
  - `idx_binding_loans_finance_status`: `BTREE` on `(finance_id, status)`
  - `idx_binding_loans_party_ledger`: `BTREE` on `(party_ledger_id)` `WHERE (party_ledger_id IS NOT NULL)`
  - `idx_binding_loans_pay_ledger`: `BTREE` on `(payment_ledger_id)` `WHERE (payment_ledger_id IS NOT NULL)`
  - `idx_binding_loans_voucher`: `BTREE` on `(voucher_id)` `WHERE (voucher_id IS NOT NULL)`
- **ENUM Usage:** `payment_mode` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum)
- **Related Tables:** References: `acc_ledgers`, `acc_vouchers`, `addresses`, `bank_accounts`, `customers`, `finance_detail`, `users`; Referenced by: `binding_loan_receipts`
- **Triggers (4):**
  - `trg_binding_loan_ledgers_assign_doc_no` (BEFORE INSERT FOR EACH ROW) -> `fn_trg_assign_doc_number()`
  - `trg_binding_loan_ledgers_closed_guard` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_guard_closed_record_mutation()`
  - `trg_binding_loan_ledgers_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_enforce_senthur_tenant_guard()`
  - `trg_binding_loan_ledgers_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_existing_max_doc_number()`, `fn_trg_assign_doc_number()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_closed_record_mutation()`, `fn_trg_guard_loan_application()`

### `binding_loan_receipts`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Interest, principal, default, and hand-loan repayment receipts against `binding_loan_ledgers`.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `binding_loan_id` | `uuid` | NO | — | FK -> `binding_loan_ledgers(id)` | Not explicitly documented in source SQL. |
| `receipt_no` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `receipt_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `next_due_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `principal_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `interest_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `default_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `hl_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `payment_mode` | `pay_mode_enum` | NO | `'cash'::pay_mode_enum` | — | Not explicitly documented in source SQL. |
| `payment_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | FK -> `acc_vouchers(id)` | Not explicitly documented in source SQL. |
| `collected_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'active'::character varying` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`binding_loan_receipts_pkey`)
- **Foreign Keys:**
  - `fk_binding_receipts_collected_by`: `(collected_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_binding_receipts_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_binding_receipts_loan`: `(binding_loan_id)` -> `public.binding_loan_ledgers(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_binding_receipts_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_binding_receipts_pay_ledger`: `(payment_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
  - `fk_binding_receipts_voucher`: `(voucher_id)` -> `public.acc_vouchers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
- **Unique Constraints:**
  - `CONSTRAINT uq_binding_loan_receipts_finance_no UNIQUE (finance_id, receipt_no)`
- **Check Constraints:**
  - `CONSTRAINT chk_binding_receipts_amounts CHECK (((receipt_no > 0) AND (principal_amount >= (0)::numeric) AND (interest_amount >= (0)::numeric) AND (default_amount >= (0)::numeric) AND (hl_amount >= (0)::numeric) AND ((((principal_amount + interest_amount) + default_amount) + hl_amount) > (0)::numeric)))`
  - `CONSTRAINT chk_binding_receipts_status CHECK (((status)::text = ANY ((ARRAY['active'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (4):**
  - `idx_binding_receipts_finance_date_mode`: `BTREE` on `(finance_id, receipt_date DESC, payment_mode)`
  - `idx_binding_receipts_loan`: `BTREE` on `(binding_loan_id, receipt_date DESC)`
  - `idx_binding_receipts_pay_ledger`: `BTREE` on `(payment_ledger_id)` `WHERE (payment_ledger_id IS NOT NULL)`
  - `idx_binding_receipts_voucher`: `BTREE` on `(voucher_id)` `WHERE (voucher_id IS NOT NULL)`
- **ENUM Usage:** `payment_mode` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum)
- **Related Tables:** References: `acc_ledgers`, `acc_vouchers`, `binding_loan_ledgers`, `finance_detail`, `users`
- **Triggers (3):**
  - `trg_binding_loan_receipts_assign_doc_no` (BEFORE INSERT FOR EACH ROW) -> `fn_trg_assign_doc_number()`
  - `trg_binding_loan_receipts_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_enforce_senthur_tenant_guard()`
  - `trg_binding_loan_receipts_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_existing_max_doc_number()`, `fn_trg_assign_doc_number()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_closed_record_mutation()`

### `contacts`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Borrower Profiles, KYC, Contacts & Locations
- **Purpose:** Normalized phone contact numbers for customers and guardians with auto-formatted `phone_e164` and Do-Not-Call (`is_dnc`) flags.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `contact_type` | `contact_entity_type_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `type` | `contact_number_type_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `number` | `character varying(20)` | NO | — | — | Not explicitly documented in source SQL. |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `phone_e164` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_dnc` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `dnc_reason` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `dnc_updated_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`contacts_pkey`)
- **Foreign Keys:**
  - `fk_contacts_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_contacts_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT contacts_customer_id_number_contact_type_key UNIQUE (customer_id, number, contact_type)`
- **Check Constraints:** None
- **Indexes (8):**
  - `idx_contacts_contact_type`: `BTREE` on `(contact_type)`
  - `idx_contacts_customer_id`: `BTREE` on `(customer_id)`
  - `idx_contacts_customer_type`: `BTREE` on `(customer_id, contact_type)`
  - `idx_contacts_finance_id`: `BTREE` on `(finance_id)`
  - `idx_contacts_number`: `BTREE` on `(number)`
  - `idx_contacts_phone_e164`: `BTREE` on `(finance_id, phone_e164)` `WHERE (phone_e164 IS NOT NULL)`
  - `idx_contacts_fin_cust_type`: `BTREE` on `(finance_id, customer_id, contact_type)`
  - `idx_contacts_number_trgm`: `GIN` on `(number gin_trgm_ops)`
- **ENUM Usage:** `contact_type` -> [`contact_entity_type_enum`](./enums_documentation.md#contact-entity-type-enum), `type` -> [`contact_number_type_enum`](./enums_documentation.md#contact-number-type-enum)
- **Related Tables:** References: `customers`, `finance_detail`
- **Triggers (3):**
  - `trg_voice_contact_normalize` (BEFORE INSERT OR UPDATE OF number, is_dnc FOR EACH ROW) -> `fn_trg_voice_contact_normalize()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
  - `trg_voice_contact_sync_lead_ins` (AFTER INSERT FOR EACH STATEMENT) -> `fn_trg_voice_contact_sync_lead_ins()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
  - `trg_voice_contact_sync_lead_upd` (AFTER UPDATE FOR EACH STATEMENT) -> `fn_trg_voice_contact_sync_lead_upd()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
- **Referenced by Functions:** `fn_calculate_customer_due_summary()`, `fn_trg_voice_suppression_sync()`

### `customer_agent_assignments`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Active and historical field-agent collection assignments per customer with priority, due snapshot, and target visit date.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `agent_id` | `uuid` | NO | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `assigned_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `priority` | `assignment_priority_enum` | NO | `'medium'::assignment_priority_enum` | — | Not explicitly documented in source SQL. |
| `status` | `assignment_status_enum` | NO | `'pending'::assignment_status_enum` | — | Not explicitly documented in source SQL. |
| `due_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `target_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `assigned_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `unassigned_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `completed_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`customer_agent_assignments_pkey`)
- **Foreign Keys:**
  - `fk_caa_agent`: `(agent_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_caa_assigned_by`: `(assigned_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_caa_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_caa_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (3):**
  - `idx_caa_agent_status`: `BTREE` on `(agent_id, status)`
  - `idx_caa_customer_status`: `BTREE` on `(customer_id, status)`
  - `ux_caa_active_customer`: UNIQUE `BTREE` on `(customer_id)` `WHERE (status = ANY (ARRAY['pending'::assignment_status_enum, 'visited'::assignment_status_enum]))`
- **ENUM Usage:** `priority` -> [`assignment_priority_enum`](./enums_documentation.md#assignment-priority-enum), `status` -> [`assignment_status_enum`](./enums_documentation.md#assignment-status-enum)
- **Related Tables:** References: `customers`, `finance_detail`, `users`; Referenced by: `assignment_history`
- **Triggers (1):**
  - `trg_assignment_history_log` (AFTER INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_log_assignment_history()`
- **Referenced by Functions:** `fn_assign_customer_to_agent()`, `fn_unassign_customer()`

### `assignment_history`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Immutable audit trail of agent assignment creations, reassignments, status updates, GPS visit coordinates, and proof photos.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `assignment_id` | `uuid` | NO | — | FK -> `customer_agent_assignments(id)` | Not explicitly documented in source SQL. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `status` | `assignment_status_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `visit_outcome` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `location_lat` | `numeric(10,7)` | YES | `` | — | Not explicitly documented in source SQL. |
| `location_lng` | `numeric(10,7)` | YES | `` | — | Not explicitly documented in source SQL. |
| `proof_photo_url` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `due_amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `changed_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `changed_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`assignment_history_pkey`)
- **Foreign Keys:**
  - `fk_ah_agent`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ah_assignment`: `(assignment_id)` -> `public.customer_agent_assignments(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ah_changed_by`: `(changed_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_ah_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ah_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_ah_assignment_date`: `BTREE` on `(assignment_id, changed_at DESC)`
- **ENUM Usage:** `status` -> [`assignment_status_enum`](./enums_documentation.md#assignment-status-enum)
- **Related Tables:** References: `customer_agent_assignments`, `customers`, `finance_detail`, `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_log_assignment_history()`

### `customer_live_locations`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Borrower Profiles, KYC, Contacts & Locations
- **Purpose:** Core Pillar #2 table storing latest customer GPS ping, device telemetry, `distance_from_home`, `risk_level`, and `risk_score` (1 row per `customer_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `latitude` | `numeric(10,7)` | NO | — | — | GPS latitude coordinate (`NUMERIC(10,7)`). |
| `longitude` | `numeric(10,7)` | NO | — | — | GPS longitude coordinate (`NUMERIC(10,7)`). |
| `speed` | `numeric(5,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `heading` | `numeric(5,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `accuracy` | `numeric(6,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `altitude` | `numeric(7,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `battery_level` | `smallint` | YES | — | — | Not explicitly documented in source SQL. |
| `is_online` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `distance_from_home` | `numeric(8,2)` | NO | `0.00` | — | Haversine distance in KM from `customers.home_latitude/longitude` computed by `fn_record_customer_live_location()`. |
| `risk_level` | `character varying(20)` | NO | `'safe'::character varying` | — | Geofence distance tier (`'safe'` <=10km, `'warning'` >10km, `'high'` >25km, `'critical'` >50km). |
| `risk_score` | `integer` | NO | `0` | — | Composite 0–100 risk score computed by `fn_get_customer_risk_score()` (distance + overdue days + broken PTPs). |
| `device_id` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `device_model` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `last_ping_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Timestamp of the most recent GPS location update. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`customer_live_locations_pkey`)
- **Foreign Keys:**
  - `fk_cll_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT customer_live_locations_customer_id_key UNIQUE (customer_id)`
- **Check Constraints:** None
- **Indexes (3):**
  - `idx_cll_customer`: `BTREE` on `(customer_id)`
  - `idx_cll_last_ping`: `BTREE` on `(last_ping_at DESC)`
  - `idx_cll_online_risk`: `BTREE` on `(is_online, risk_level)`
- **ENUM Usage:** None
- **Related Tables:** References: `customers`
- **Triggers:** None
- **Referenced by Functions:** `fn_get_customer_risk_score()`, `fn_record_customer_live_location()`
- **Determinable Business Rules:**
  - 1:1 latest ping per `customer_id` (`UNIQUE(customer_id)`); write via `fn_record_customer_live_location()` to auto-compute `distance_from_home`, `risk_level`, and `risk_score`.

### `guardians`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Borrower Profiles, KYC, Contacts & Locations
- **Purpose:** Loan guarantor/guardian personal, identity, and occupation details linked to `customers`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `gname` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `gfname_value` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `gfname_unit` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `aadhar_id` | `character varying(12)` | YES | `` | — | Not explicitly documented in source SQL. |
| `other_govt_id_type` | `govt_id_type_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `other_govt_id_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `profession` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `remarks` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `work_office_address` | `text` | YES | — | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`guardians_pkey`)
- **Foreign Keys:**
  - `fk_guardians_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_guardians_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT ux_guardians_customer_aadhar UNIQUE (customer_id, aadhar_id)`
- **Check Constraints:** None
- **Indexes (5):**
  - `ft_gname`: `GIN` on `(to_tsvector('simple'::regconfig, (gname)::text))`
  - `idx_guardians_customer_id`: `BTREE` on `(customer_id)`
  - `idx_guardians_finance_customer`: `BTREE` on `(finance_id, customer_id)`
  - `idx_guardians_finance_id`: `BTREE` on `(finance_id)`
  - `idx_guardians_profession`: `BTREE` on `(profession)`
- **ENUM Usage:** `other_govt_id_type` -> [`govt_id_type_enum`](./enums_documentation.md#govt-id-type-enum)
- **Related Tables:** References: `customers`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_loan_application()`

### `history_entries`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Borrower Profiles, KYC, Contacts & Locations
- **Purpose:** Staff call-follow-up and RC-book log notes for a customer.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `entry_type` | `history_entry_type_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `message` | `text` | NO | — | — | Not explicitly documented in source SQL. |
| `entry_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`history_entries_pkey`)
- **Foreign Keys:**
  - `fk_history_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_history_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (8):**
  - `ft_message`: `GIN` on `(to_tsvector('simple'::regconfig, message))`
  - `idx_he_created_at`: `BTREE` on `(created_at)`
  - `idx_he_customer_date`: `BTREE` on `(customer_id, entry_date)`
  - `idx_he_customer_id`: `BTREE` on `(customer_id)`
  - `idx_he_entry_date`: `BTREE` on `(entry_date)`
  - `idx_he_entry_type`: `BTREE` on `(entry_type)`
  - `idx_he_finance_customer`: `BTREE` on `(finance_id, customer_id)`
  - `idx_he_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** `entry_type` -> [`history_entry_type_enum`](./enums_documentation.md#history-entry-type-enum)
- **Related Tables:** References: `customers`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `loans`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Loan Applications, Origination & Lifecycle
- **Purpose:** Active/closed/seized hire-purchase and consulting loan contracts storing principal (`hp_amount`), dates, tenure (`due_month`), EMI (`due_amount`, `principle_part`, `interest_part`), charges, GST fee invoice link, and disbursement voucher link.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `vehicle_id` | `uuid` | YES | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `loan_type` | `character varying(50)` | NO | — | — | Loan category label (e.g., `two_wheeler`, `three_wheeler`, `four_wheeler`, `consulting`). |
| `hp_amount` | `numeric(15,2)` | YES | `` | — | Sanctioned hire-purchase loan principal amount. |
| `hp_date` | `date` | YES | — | — | Loan origination / hire-purchase agreement date. |
| `due_date` | `date` | YES | — | — | Anchor EMI due date. |
| `due_month` | `integer` | YES | — | — | Total repayment tenure in months (installment count). |
| `interest_rate` | `numeric(5,2)` | YES | `` | — | Contractual interest rate percentage. |
| `penalty_amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `penalty_days` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `principle_part` | `numeric(15,2)` | YES | `` | — | Contractual monthly principal component per EMI. |
| `interest_part` | `numeric(15,2)` | YES | `` | — | Contractual monthly interest component per EMI. |
| `due_amount` | `numeric(15,2)` | YES | `` | — | Contractual monthly EMI installment amount. |
| `down_payment` | `numeric(15,2)` | YES | `` | — | Customer upfront down payment. |
| `net_payment` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `net_payable` | `numeric(15,2)` | YES | `` | — | Total contractual repayable amount across tenure. |
| `pay_mode_1_amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `hand_loan` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `hand_loan_remarks` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `broker_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `dealer_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `documentation_charge` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `broker_commission` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `remarks` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `disbursement_voucher_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `processing_fee` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `foreclosure_charge` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `other_taxable_fees` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `fee_tax_invoice_id` | `uuid` | YES | — | FK -> `loan_charge_invoices(id)` | Cross-file FK to `loan_charge_invoices.id` for taxable origination fees. |

- **Primary Key:** `(id)` (`loans_pkey`)
- **Foreign Keys:**
  - `fk_loans_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_loans_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loans_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loans_fee_tax_invoice`: `(fee_tax_invoice_id)` -> `public.loan_charge_invoices(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_loans_fee_heads_nonneg CHECK (((processing_fee >= 0.00) AND (foreclosure_charge >= 0.00) AND (other_taxable_fees >= 0.00)))`
- **Indexes (11):**
  - `idx_loans_broker_name`: `BTREE` on `(broker_name)`
  - `idx_loans_customer_id`: `BTREE` on `(customer_id)`
  - `idx_loans_dealer_name`: `BTREE` on `(dealer_name)`
  - `idx_loans_due_date`: `BTREE` on `(due_date)`
  - `idx_loans_fee_tax_invoice`: `BTREE` on `(finance_id, fee_tax_invoice_id)` `WHERE (fee_tax_invoice_id IS NOT NULL)`
  - `idx_loans_finance_customer`: `BTREE` on `(finance_id, customer_id)`
  - `idx_loans_hp_date`: `BTREE` on `(hp_date)`
  - `idx_loans_vehicle_id`: `BTREE` on `(vehicle_id)`
  - `idx_loans_anchor_due_day`: `BTREE` on `(fn_loan_anchor_due_day(due_date, hp_date), finance_id, customer_id)` `WHERE (COALESCE(due_date, hp_date) IS NOT NULL)`
  - `idx_loans_fin_cust_hpdate_desc`: `BTREE` on `(finance_id, customer_id, hp_date DESC NULLS LAST, id DESC)`
  - `idx_loans_fin_hpdate`: `BTREE` on `(finance_id, hp_date DESC)`
- **ENUM Usage:** None
- **Related Tables:** References: `customers`, `finance_detail`, `loan_charge_invoices`, `vehicle_detail`; Referenced by: `acc_ledger_loan_config`, `acc_vouchers`, `ai_call_queue_items`, `ai_telecalling_call_logs`, `ai_telecalling_leads`, `auto_debit_execution_logs`, `auto_debit_mandates`, `bad_debt_records`, `delivery_checklist`, `documents`, `field_posting_items`, `hl_charge_items`, `loan_applications`, `loan_cancellations`, `loan_charge_invoices`, `loan_terms_agreements`, `penalties`, `promise_to_pay`, `provider_reviews`, `qr_payment_requests`, `vehicle_custody_records`, `voice_call_summaries`, `voice_callbacks`, `voice_customer_memory`
- **Triggers (3):**
  - `trg_voice_reconcile_on_loan_del` (AFTER DELETE FOR EACH STATEMENT) -> `fn_trg_voice_reconcile_on_loan_del()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
  - `trg_voice_reconcile_on_loan_ins` (AFTER INSERT FOR EACH STATEMENT) -> `fn_trg_voice_reconcile_on_loan_ins()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
  - `trg_voice_reconcile_on_loan_upd` (AFTER UPDATE FOR EACH STATEMENT) -> `fn_trg_voice_reconcile_on_loan_upd()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
- **Referenced by Functions:** `fn_assign_customer_to_agent()`, `fn_calculate_loan_ledger_summary()`, `fn_check_voice_call_eligibility()`, `fn_get_customer_risk_score()`, `fn_get_loan_installment_parts()`, `fn_refresh_daily_overdue_leads()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_loan_application()`

### `auto_debit_mandates`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Recurring eNACH / UPI AutoPay EMI debit mandates linking a `customer_account_id`, `loan_id`, and `app_payment_methods`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `loan_id` | `uuid` | NO | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `payment_method_id` | `uuid` | YES | — | FK -> `app_payment_methods(id)` | Not explicitly documented in source SQL. |
| `mandate_ref` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `max_amount` | `numeric(12,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `status` | `mandate_status_enum` | NO | `'active'::mandate_status_enum` | — | Not explicitly documented in source SQL. |
| `start_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `next_debit_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`auto_debit_mandates_pkey`)
- **Foreign Keys:**
  - `fk_mandate_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_mandate_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_mandate_method`: `(payment_method_id)` -> `public.app_payment_methods(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_mandate_loan`: `BTREE` on `(loan_id)`
- **ENUM Usage:** `status` -> [`mandate_status_enum`](./enums_documentation.md#mandate-status-enum)
- **Related Tables:** References: `app_payment_methods`, `customer_accounts`, `loans`; Referenced by: `auto_debit_execution_logs`
- **Triggers:** None
- **Referenced by Functions:** None

### `bad_debt_records`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Write-off, legal, police-case, and recovery tracking records for distressed loans.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | NO | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `entry_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `frozen_principal_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `write_off_amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `recovered_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `recovered_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'write_off'::character varying` | — | Not explicitly documented in source SQL. |
| `remark` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `credit_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | FK -> `acc_vouchers(id)` | Not explicitly documented in source SQL. |
| `approved_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`bad_debt_records_pkey`)
- **Foreign Keys:**
  - `fk_bad_debt_approved_by`: `(approved_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_bad_debt_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_bad_debt_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_bad_debt_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_bad_debt_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_bad_debt_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_bad_debt_credit_ledger`: `(credit_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
  - `fk_bad_debt_voucher`: `(voucher_id)` -> `public.acc_vouchers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_bad_debt_amounts CHECK (((frozen_principal_amount >= (0)::numeric) AND (write_off_amount > (0)::numeric)))`
  - `CONSTRAINT chk_bad_debt_recovered_amount CHECK ((recovered_amount >= (0)::numeric))`
  - `CONSTRAINT chk_bad_debt_recovered_date CHECK (((recovered_date IS NULL) OR (recovered_date >= entry_date)))`
  - `CONSTRAINT chk_bad_debt_status CHECK (((status)::text = ANY ((ARRAY['legal'::character varying, 'police_case'::character varying, 'write_off'::character varying, 'recovered'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (5):**
  - `idx_bad_debt_records_credit_ledger`: `BTREE` on `(credit_ledger_id)` `WHERE (credit_ledger_id IS NOT NULL)`
  - `idx_bad_debt_records_customer`: `BTREE` on `(customer_id)`
  - `idx_bad_debt_records_finance_status_date`: `BTREE` on `(finance_id, status, entry_date DESC)`
  - `idx_bad_debt_records_voucher`: `BTREE` on `(voucher_id)` `WHERE (voucher_id IS NOT NULL)`
  - `ux_bad_debt_records_active_loan`: UNIQUE `BTREE` on `(loan_id)` `WHERE ((status)::text <> 'cancelled'::text)`
- **ENUM Usage:** None
- **Related Tables:** References: `acc_ledgers`, `acc_vouchers`, `customers`, `finance_detail`, `loans`, `users`
- **Triggers (3):**
  - `trg_bad_debt_records_closed_guard` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_guard_closed_record_mutation()`
  - `trg_bad_debt_records_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_enforce_senthur_tenant_guard()`
  - `trg_bad_debt_records_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_closed_record_mutation()`

### `delivery_checklist`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Loan Applications, Origination & Lifecycle
- **Purpose:** Post-approval vehicle handover milestones (`checklist_item_enum`) per `loan_id`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `loan_id` | `uuid` | NO | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `item` | `checklist_item_enum` | NO | — | — | Handover checklist step (`checklist_item_enum`, unique per `(loan_id, item)`). |
| `is_completed` | `boolean` | NO | `false` | — | Whether this handover step has been completed. |
| `completed_at` | `timestamp without time zone` | YES | — | — | Timestamp when the handover step was marked completed. |
| `notes` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`delivery_checklist_pkey`)
- **Foreign Keys:**
  - `fk_checklist_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT delivery_checklist_loan_id_item_key UNIQUE (loan_id, item)`
- **Check Constraints:** None
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** `item` -> [`checklist_item_enum`](./enums_documentation.md#checklist-item-enum)
- **Related Tables:** References: `loans`
- **Triggers:** None
- **Referenced by Functions:** None

### `documents`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Loan Applications, Origination & Lifecycle
- **Purpose:** Issued/deliverable loan documents (sanction letter, agreement, NOC, etc.) accessible in the Customer App.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | YES | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `doc_type` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `status` | `doc_status_enum` | NO | `'not_issued'::doc_status_enum` | — | Not explicitly documented in source SQL. |
| `file_url` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `issued_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`documents_pkey`)
- **Foreign Keys:**
  - `fk_doc_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_doc_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_doc_account`: `BTREE` on `(customer_account_id)`
  - `idx_doc_loan`: `BTREE` on `(loan_id)`
- **ENUM Usage:** `status` -> [`doc_status_enum`](./enums_documentation.md#doc-status-enum)
- **Related Tables:** References: `customer_accounts`, `loans`
- **Triggers:** None
- **Referenced by Functions:** None

### `loan_applications`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Loan Applications, Origination & Lifecycle
- **Purpose:** 4-step Customer App and desktop pre-loan applications (73 columns) holding applicant, guardian, address, vehicle, requested loan terms, review decisions, and post-approval conversion pointers (`converted_customer_id`, `converted_loan_id`, `assigned_hplno`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | YES | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `vehicle_detail_id` | `uuid` | YES | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `application_source` | `character varying(20)` | NO | `'mobile'::character varying` | — | Origin channel (`'mobile'` from Customer App or `'system'` from Desktop/Staff); validated by `chk_loanapp_source_requirements`. |
| `status` | `loan_application_status_enum` | NO | `'draft'::loan_application_status_enum` | — | Application workflow stage (`loan_application_status_enum`: `draft`, `submitted`, `under_review`, `approved`, `rejected`, `cancelled`). Terminal transitions blocked by `trg_loan_applications_preloan_guard`. |
| `entered_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `assigned_to_user_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `approved_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `approved_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `submitted_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `decided_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `rejection_reason` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `verification_notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `converted_customer_id` | `uuid` | YES | — | FK -> `customers(id)` | Created `customers.id` upon approval/conversion; strictly NULL unless `status = 'approved'`. |
| `converted_loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Created `loans.id` upon approval/conversion; strictly NULL unless `status = 'approved'`. |
| `assigned_hplno` | `integer` | YES | — | — | Allocated HPL number upon approval/conversion; strictly NULL unless `status = 'approved'`. |
| `cname` | `character varying(100)` | YES | `` | — | Applicant full name (Step 1). |
| `relative_name` | `character varying(100)` | YES | `` | — | Applicant father/husband/relation name (Step 1). |
| `relation_type` | `relation_type_enum` | NO | `'S/O'::relation_type_enum` | — | Relationship prefix (`relation_type_enum`, default `'S/O'`). |
| `date_of_birth` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `gender` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `primary_mobile` | `character varying(20)` | YES | `` | — | Applicant primary mobile number (Step 1). |
| `alter_native_num` | `character varying(15)` | YES | `` | — | Not explicitly documented in source SQL. |
| `work_office_phone` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `work_office_address` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `occupation_type` | `occupation_type_enum` | NO | `'salaried'::occupation_type_enum` | — | Employment category (`occupation_type_enum`, default `'salaried'`). |
| `occupation_other_type` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `occupation_name` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `monthly_income` | `numeric(12,2)` | YES | `` | — | Applicant declared monthly income (Step 1; non-negative). |
| `aadhar_id` | `character varying(12)` | YES | `` | — | Applicant 12-digit Aadhaar number (Step 1; optional depending on KYC config). |
| `other_govt_id_type` | `govt_id_type_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `other_govt_id_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `customer_address_id` | `uuid` | YES | — | FK -> `addresses(id)` | FK to `addresses.id` holding Step 2 full address and live GPS `latitude`/`longitude`. |
| `gname` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `gfname_value` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `gfname_unit` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `guardian_mobile` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `guardian_work_phone` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `guardian_work_address` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `guardian_profession` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `guardian_aadhar_id` | `character varying(12)` | YES | `` | — | Not explicitly documented in source SQL. |
| `guardian_other_govt_id_type` | `govt_id_type_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `guardian_other_govt_id_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `guardian_remarks` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `guardian_address_id` | `uuid` | YES | — | FK -> `addresses(id)` | Not explicitly documented in source SQL. |
| `loan_type` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `hp_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `payment_id` | `uuid` | YES | — | — | Unconstrained UUID reference to initial/pre-booking payment (typically `mobile_down_payment.id`). |
| `pre_booking_amount` | `numeric(12,2)` | YES | `` | — | Initial reservation/booking payment amount. |
| `down_payment` | `numeric(15,2)` | YES | `` | — | Down payment amount. |
| `outstanding_amount` | `numeric(15,2)` | YES | `` | — | Requested/financed loan principal amount. |
| `approved_amount` | `numeric(15,2)` | YES | `` | — | Finance-company-approved loan amount. |
| `interest_rate` | `numeric(5,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `tenure_months` | `smallint` | YES | — | — | Requested/approved repayment duration in months (must be `> 0`). |
| `due_month` | `integer` | YES | — | — | Monthly EMI due day of month (`1`–`31`). |
| `monthly_due_amount` | `numeric(15,2)` | YES | `` | — | Calculated monthly EMI amount. |
| `first_due_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `penalty_amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `penalty_days` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `principle_part` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `interest_part` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `net_payment` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `net_payable` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `broker_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `dealer_name` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `documentation_charge` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `broker_commission` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `loan_remarks` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `visiting_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `visiting_time` | `time without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`loan_applications_pkey`)
- **Foreign Keys:**
  - `fk_loanapp_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_loanapp_approved_by`: `(approved_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loanapp_assigned_user`: `(assigned_to_user_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loanapp_converted_customer`: `(converted_customer_id)` -> `public.customers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loanapp_converted_loan`: `(converted_loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loanapp_customer_address`: `(customer_address_id)` -> `public.addresses(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loanapp_entered_by`: `(entered_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loanapp_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loanapp_guardian_address`: `(guardian_address_id)` -> `public.addresses(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_loanapp_vehicle`: `(vehicle_detail_id)` -> `public.vehicle_detail(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_loanapp_amounts_nonneg CHECK ((((down_payment IS NULL) OR (down_payment >= (0)::numeric)) AND ((outstanding_amount IS NULL) OR (outstanding_amount >= (0)::numeric)) AND ((interest_rate IS NULL) OR (interest_rate >= (0)::numeric)) AND ((monthly_due_amount IS NULL) OR (monthly_due_amount >= (0)::numeric)) AND ((pre_booking_amount IS NULL) OR (pre_booking_amount >= (0)::numeric)) AND ((monthly_income IS NULL) OR (monthly_income >= (0)::numeric)) AND ((tenure_months IS NULL) OR (tenure_months > 0))))`
  - `CONSTRAINT chk_loanapp_dob_not_future CHECK (((date_of_birth IS NULL) OR (date_of_birth <= CURRENT_DATE)))`
  - `CONSTRAINT chk_loanapp_due_month CHECK (((due_month IS NULL) OR ((due_month >= 1) AND (due_month <= 31))))`
  - `CONSTRAINT chk_loanapp_gender CHECK (((gender IS NULL) OR ((gender)::text = ANY ((ARRAY['male'::character varying, 'female'::character varying])::text[]))))`
  - `CONSTRAINT chk_loanapp_hplno_on_approval CHECK ((((status = 'approved'::loan_application_status_enum) AND ((assigned_hplno IS NULL) OR (assigned_hplno > 0))) OR ((status <> 'approved'::loan_application_status_enum) AND (assigned_hplno IS NULL) AND (converted_customer_id IS NULL) AND (converted_loan_id IS NULL))))`
  - `CONSTRAINT chk_loanapp_preloan_amounts_nonneg CHECK ((((penalty_amount IS NULL) OR (penalty_amount >= (0)::numeric)) AND ((penalty_days IS NULL) OR (penalty_days >= 0)) AND ((principle_part IS NULL) OR (principle_part >= (0)::numeric)) AND ((interest_part IS NULL) OR (interest_part >= (0)::numeric)) AND ((net_payment IS NULL) OR (net_payment >= (0)::numeric)) AND ((net_payable IS NULL) OR (net_payable >= (0)::numeric)) AND ((documentation_charge IS NULL) OR (documentation_charge >= (0)::numeric)) AND ((broker_commission IS NULL) OR (broker_commission >= (0)::numeric))))`
  - `CONSTRAINT chk_loanapp_source CHECK (((application_source)::text = ANY ((ARRAY['mobile'::character varying, 'system'::character varying])::text[])))`
  - `CONSTRAINT chk_loanapp_source_requirements CHECK (((((application_source)::text = 'mobile'::text) AND (customer_account_id IS NOT NULL) AND (vehicle_detail_id IS NOT NULL)) OR (((application_source)::text = 'system'::text) AND (finance_id IS NOT NULL) AND (cname IS NOT NULL) AND ((status = 'draft'::loan_application_status_enum) OR (vehicle_detail_id IS NOT NULL)))))`
- **Indexes (9):**
  - `idx_loanapp_account`: `BTREE` on `(customer_account_id)`
  - `idx_loanapp_cust_address`: `BTREE` on `(customer_address_id)` `WHERE (customer_address_id IS NOT NULL)`
  - `idx_loanapp_entered_by`: `BTREE` on `(entered_by)` `WHERE (entered_by IS NOT NULL)`
  - `idx_loanapp_finance_source_status`: `BTREE` on `(finance_id, application_source, status, created_at DESC)`
  - `idx_loanapp_guard_address`: `BTREE` on `(guardian_address_id)` `WHERE (guardian_address_id IS NOT NULL)`
  - `idx_loanapp_status`: `BTREE` on `(status)`
  - `idx_loanapp_vehicle`: `BTREE` on `(vehicle_detail_id)`
  - `ux_loanapp_converted_customer`: UNIQUE `BTREE` on `(converted_customer_id)` `WHERE (converted_customer_id IS NOT NULL)`
  - `ux_loanapp_converted_loan`: UNIQUE `BTREE` on `(converted_loan_id)` `WHERE (converted_loan_id IS NOT NULL)`
- **ENUM Usage:** `status` -> [`loan_application_status_enum`](./enums_documentation.md#loan-application-status-enum), `relation_type` -> [`relation_type_enum`](./enums_documentation.md#relation-type-enum), `occupation_type` -> [`occupation_type_enum`](./enums_documentation.md#occupation-type-enum), `other_govt_id_type` -> [`govt_id_type_enum`](./enums_documentation.md#govt-id-type-enum), `guardian_other_govt_id_type` -> [`govt_id_type_enum`](./enums_documentation.md#govt-id-type-enum)
- **Related Tables:** References: `addresses`, `customer_accounts`, `customers`, `finance_detail`, `loans`, `users`, `vehicle_detail`; Referenced by: `loan_application_stage_history`, `loan_cancellations`, `loan_terms_agreements`, `mobile_down_payment`
- **Triggers (3):**
  - `trg_loan_app_stage_log` (AFTER UPDATE OF status FOR EACH ROW) -> `fn_trg_log_loan_app_stage()`
  - `trg_loan_applications_preloan_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_guard_loan_application()`
  - `trg_loan_applications_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_loan_application()`
- **Determinable Business Rules:**
  - Trigger `trg_loan_applications_preloan_guard` + `chk_loanapp_hplno_on_approval` forbid assigning `assigned_hplno`, `converted_customer_id`, or `converted_loan_id` unless `status = 'approved'`.
  - Terminal states (`approved`, `rejected`, `cancelled`) cannot transition to any other status.
  - `chk_loanapp_source_requirements` enforces `customer_account_id IS NOT NULL AND vehicle_detail_id IS NOT NULL` for `application_source = 'mobile'`.

### `loan_application_stage_history`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Loan Applications, Origination & Lifecycle
- **Purpose:** Audit trail of every `loan_applications.status` transition automatically logged by `trg_loan_app_stage_log`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `loan_application_id` | `uuid` | NO | — | FK -> `loan_applications(id)` | Not explicitly documented in source SQL. |
| `from_status` | `loan_application_status_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `to_status` | `loan_application_status_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `changed_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `remarks` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `transitioned_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`loan_application_stage_history_pkey`)
- **Foreign Keys:**
  - `fk_lash_app`: `(loan_application_id)` -> `public.loan_applications(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_lash_changed_by`: `(changed_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_lash_app_date`: `BTREE` on `(loan_application_id, transitioned_at DESC)`
- **ENUM Usage:** `from_status` -> [`loan_application_status_enum`](./enums_documentation.md#loan-application-status-enum), `to_status` -> [`loan_application_status_enum`](./enums_documentation.md#loan-application-status-enum)
- **Related Tables:** References: `loan_applications`, `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_log_loan_app_stage()`

### `loan_cancellations`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Loan Applications, Origination & Lifecycle
- **Purpose:** Customer or staff cancellation requests and booking/reservation fee refund tracking for loan applications or active loans.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `loan_application_id` | `uuid` | YES | — | FK -> `loan_applications(id)` | Not explicitly documented in source SQL. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `reason` | `cancellation_reason_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `additional_details` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `status` | `cancellation_status_enum` | NO | `'requested'::cancellation_status_enum` | — | Not explicitly documented in source SQL. |
| `reservation_fee_refund` | `numeric(12,2)` | NO | `0` | — | Not explicitly documented in source SQL. |
| `cancellation_fee` | `numeric(12,2)` | NO | `0` | — | Not explicitly documented in source SQL. |
| `refund_method` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `requested_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `processed_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`loan_cancellations_pkey`)
- **Foreign Keys:**
  - `fk_cancel_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_cancel_loanapp`: `(loan_application_id)` -> `public.loan_applications(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_cancel_target CHECK (((loan_application_id IS NOT NULL) OR (loan_id IS NOT NULL)))`
- **Indexes (2):**
  - `idx_cancel_loan`: `BTREE` on `(loan_id)`
  - `idx_cancel_status`: `BTREE` on `(status)`
- **ENUM Usage:** `reason` -> [`cancellation_reason_enum`](./enums_documentation.md#cancellation-reason-enum), `status` -> [`cancellation_status_enum`](./enums_documentation.md#cancellation-status-enum)
- **Related Tables:** References: `loan_applications`, `loans`
- **Triggers:** None
- **Referenced by Functions:** None

### `loan_terms_agreements`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Loan Applications, Origination & Lifecycle
- **Purpose:** Legal audit record of customer Terms & Conditions acceptance (`pre_booking` / `loan_agreement`) with version, IP address, and device info.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `loan_application_id` | `uuid` | YES | — | FK -> `loan_applications(id)` | Not explicitly documented in source SQL. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `terms_type` | `terms_type_enum` | NO | — | — | Agreement phase (`'pre_booking'` or `'loan_agreement'`). |
| `terms_version` | `character varying(20)` | NO | — | — | Semantic/version tag of the accepted Terms & Conditions text. |
| `accepted` | `boolean` | NO | `true` | — | Boolean confirmation flag (default `true`). |
| `accepted_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Timestamp of legal acceptance. |
| `ip_address` | `character varying(45)` | YES | `` | — | Client IP captured at acceptance for legal audit. |
| `device_info` | `character varying(150)` | YES | `` | — | Client device details captured at acceptance. |

- **Primary Key:** `(id)` (`loan_terms_agreements_pkey`)
- **Foreign Keys:**
  - `fk_terms_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_terms_loanapp`: `(loan_application_id)` -> `public.loan_applications(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_terms_target CHECK (((loan_application_id IS NOT NULL) OR (loan_id IS NOT NULL)))`
- **Indexes (2):**
  - `idx_terms_loan`: `BTREE` on `(loan_id)`
  - `idx_terms_loanapp`: `BTREE` on `(loan_application_id)`
- **ENUM Usage:** `terms_type` -> [`terms_type_enum`](./enums_documentation.md#terms-type-enum)
- **Related Tables:** References: `loan_applications`, `loans`
- **Triggers:** None
- **Referenced by Functions:** None

### `mob_customers`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Cross-tenant identity bridge mapping a single Customer App account (`customer_account_id`) to all matching borrower rows (`customers.id`, `finance_id`) across multiple finance companies via Aadhaar.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer App account linked to this borrower record. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Unique finance-scoped borrower row in `customers`. |
| `finance_id` | `uuid` | NO | — | FK -> `customers(finance_id,aadhar_id)` | Finance company owning the linked `customers` record. |
| `aadhar_id` | `character varying(12)` | NO | — | FK -> `customers(finance_id,aadhar_id)` | 12-digit Aadhaar matching composite FK `(finance_id, aadhar_id)` on `customers`; used by `trg_customers_auto_link` for automatic cross-finance linking. |
| `is_primary_link` | `boolean` | NO | `false` | — | Marks the primary linked customer profile for the account. |
| `linked_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Timestamp when the account-to-customer link was established. |

- **Primary Key:** `(id)` (`mob_customers_pkey`)
- **Foreign Keys:**
  - `fk_mc_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_mc_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_mc_finance_aadhar`: `(finance_id, aadhar_id)` -> `public.customers(finance_id, aadhar_id)` (`ON DELETE CASCADE`, `ON UPDATE CASCADE`)
- **Unique Constraints:**
  - `CONSTRAINT mob_customers_customer_id_key UNIQUE (customer_id)`
- **Check Constraints:** None
- **Indexes (4):**
  - `idx_mc_aadhar`: `BTREE` on `(aadhar_id)`
  - `idx_mc_account`: `BTREE` on `(customer_account_id)`
  - `idx_mc_finance`: `BTREE` on `(finance_id)`
  - `ux_mob_cust_single_primary`: UNIQUE `BTREE` on `(customer_account_id)` `WHERE (is_primary_link = true)`
- **ENUM Usage:** None
- **Related Tables:** References: `customer_accounts`, `customers`
- **Triggers:** None
- **Referenced by Functions:** `fn_auto_link_mob_customer()`

### `mobile_app_payment`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Customer Mobile App online payment gateway transactions for EMI dues and penalties.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `amount` | `numeric(15,2)` | NO | — | — | Online payment amount paid via Customer App. |
| `payment_for` | `character varying(30)` | YES | `'due_payment'::character varying` | — | Payment purpose label (default `'due_payment'`). |
| `method` | `online_pay_method_enum` | NO | — | — | Online payment channel (`online_pay_method_enum`). |
| `gateway_name` | `character varying(50)` | YES | — | — | Not explicitly documented in source SQL. |
| `gateway_order_id` | `character varying(150)` | YES | — | — | Payment gateway order reference. |
| `gateway_payment_id` | `character varying(150)` | YES | — | — | Payment gateway transaction/capture reference. |
| `gateway_signature` | `character varying(255)` | YES | — | — | Cryptographic webhook/checkout verification signature (internal — redact from public API responses). |
| `gateway_response` | `jsonb` | YES | — | — | Raw JSONB response payload from the payment gateway (internal — redact from public API responses). |
| `status` | `payment_transaction_status_enum` | YES | `'initiated'::payment_transaction_status_enum` | — | Gateway transaction lifecycle (`payment_transaction_status_enum`). |
| `failure_reason` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `paid_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`mobile_app_payment_pkey`)
- **Foreign Keys:**
  - `mobile_app_payment_customer_id_fkey`: `(customer_id)` -> `public.customers(id)` (`ON DELETE NO ACTION`, `ON UPDATE NO ACTION`)
  - `mobile_app_payment_finance_id_fkey`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE NO ACTION`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (4):**
  - `idx_map_customer_id`: `BTREE` on `(customer_id)`
  - `idx_map_finance_id`: `BTREE` on `(finance_id)`
  - `idx_map_gateway_payment_id`: UNIQUE `BTREE` on `(gateway_payment_id)`
  - `idx_map_status`: `BTREE` on `(status)`
- **ENUM Usage:** `method` -> [`online_pay_method_enum`](./enums_documentation.md#online-pay-method-enum), `status` -> [`payment_transaction_status_enum`](./enums_documentation.md#payment-transaction-status-enum)
- **Related Tables:** References: `customers`, `finance_detail`; Referenced by: `payments`, `penalties`, `receipts`, `sub_due`
- **Triggers:** None
- **Referenced by Functions:** None

### `mobile_down_payment`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Customer Mobile App online pre-booking and down-payment gateway transactions tied to `loan_applications`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `loan_application_id` | `uuid` | YES | — | FK -> `loan_applications(id)` | Linked loan application (`loan_applications.id`). |
| `amount` | `numeric(15,2)` | NO | — | — | Pre-booking / initial down-payment amount. |
| `method` | `online_pay_method_enum` | NO | — | — | Online payment channel (`online_pay_method_enum`). |
| `gateway_name` | `character varying(50)` | YES | — | — | Not explicitly documented in source SQL. |
| `gateway_order_id` | `character varying(150)` | YES | — | — | Not explicitly documented in source SQL. |
| `gateway_payment_id` | `character varying(150)` | YES | — | — | Not explicitly documented in source SQL. |
| `gateway_signature` | `character varying(255)` | YES | — | — | Gateway cryptographic verification signature (internal — redact from public API responses). |
| `gateway_response` | `jsonb` | YES | — | — | Raw JSONB gateway payload (internal — redact from public API responses). |
| `status` | `payment_transaction_status_enum` | YES | `'initiated'::payment_transaction_status_enum` | — | Gateway transaction lifecycle (`payment_transaction_status_enum`). |
| `failure_reason` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `paid_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`mobile_down_payment_pkey`)
- **Foreign Keys:**
  - `fk_mdp_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_mdp_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE NO ACTION`, `ON UPDATE NO ACTION`)
  - `fk_mdp_loanapp`: `(loan_application_id)` -> `public.loan_applications(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (5):**
  - `idx_mdp_account`: `BTREE` on `(customer_account_id)`
  - `idx_mdp_finance`: `BTREE` on `(finance_id)`
  - `idx_mdp_gateway_payment_id`: UNIQUE `BTREE` on `(gateway_payment_id)`
  - `idx_mdp_loanapp`: `BTREE` on `(loan_application_id)`
  - `idx_mdp_status`: `BTREE` on `(status)`
- **ENUM Usage:** `method` -> [`online_pay_method_enum`](./enums_documentation.md#online-pay-method-enum), `status` -> [`payment_transaction_status_enum`](./enums_documentation.md#payment-transaction-status-enum)
- **Related Tables:** References: `customer_accounts`, `finance_detail`, `loan_applications`; Referenced by: `receipts`
- **Triggers:** None
- **Referenced by Functions:** None

### `payments`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Authoritative EMI installment ledger per customer storing due dates, payment dates, P&I split, penalties, split payment modes, mobile app payment link, and GST Bill of Supply link.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | — | Finance company UUID (unconstrained at DB level — see `[Inferred]` relationships). |
| `customer_id` | `uuid` | NO | — | — | Borrower UUID (unconstrained at DB level — see `[Inferred]` relationships). |
| `due_date` | `date` | YES | — | — | Scheduled installment due date. |
| `payment_date` | `date` | NO | — | — | Date payment was received/posted. |
| `bill_number` | `character varying(50)` | YES | `` | — | Receipt/bill number. |
| `amount` | `numeric(15,2)` | YES | `` | — | EMI installment amount collected on this parent row. |
| `principal_amount` | `numeric(15,2)` | NO | `0.00` | — | Principal portion allocated; auto-computed/validated by `trg_payments_pi_sync` so `principal_amount + interest_amount = amount`. |
| `interest_amount` | `numeric(15,2)` | NO | `0.00` | — | Interest portion allocated (interest-first rule via `fn_split_amount_interest_first`). |
| `status` | `payment_status_enum` | YES | `'pending'::payment_status_enum` | — | Installment fulfillment status (`'pending'`, `'partial'`, `'paid'`), auto-synced when `sub_due` rows change. |
| `payment_status` | `active_cancelled_enum` | YES | `'active'::active_cancelled_enum` | — | Record validity (`'active'` or `'cancelled'`). |
| `cancelled_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `penalty` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `collected_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_approved` | `boolean` | YES | `true` | — | Not explicitly documented in source SQL. |
| `approved_by_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `approved_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `hand_loan` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `hand_loan_remark` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `payment_mode` | `pay_mode_enum` | YES | `'cash'::pay_mode_enum` | — | Not explicitly documented in source SQL. |
| `payment_mode_1` | `pay_mode_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `payment_mode_1_amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `remarks` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `edited_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `edited_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `mobile_app_payment_id` | `uuid` | YES | — | FK -> `mobile_app_payment(id)` | FK to `mobile_app_payment.id` when collected via Customer Mobile App. |
| `collected_by_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `collection_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `bill_of_supply_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `bill_of_supply_invoice_id` | `uuid` | YES | — | FK -> `loan_charge_invoices(id)` | Cross-file FK to `loan_charge_invoices.id` when GST Bill of Supply is issued. |

- **Primary Key:** `(id)` (`payments_pkey`)
- **Foreign Keys:**
  - `fk_payments_collected_by_user`: `(collected_by_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_payments_mobile_app_payment`: `(mobile_app_payment_id)` -> `public.mobile_app_payment(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `payments_approved_by_id_fkey`: `(approved_by_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_payments_bos_invoice`: `(bill_of_supply_invoice_id)` -> `public.loan_charge_invoices(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `Autofinex_account_schema.sql`)*
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_payments_pi_sum CHECK (((principal_amount >= (0)::numeric) AND (interest_amount >= (0)::numeric) AND ((COALESCE(amount, (0)::numeric) < (0)::numeric) OR (round((principal_amount + interest_amount), 2) = GREATEST(0.00, round(COALESCE(amount, (0)::numeric), 2))))))`
- **Indexes (12):**
  - `idx_payments_bos_invoice`: `BTREE` on `(finance_id, bill_of_supply_invoice_id)` `WHERE (bill_of_supply_invoice_id IS NOT NULL)`
  - `idx_payments_customer_active_amt`: `BTREE` on `(customer_id)` `WHERE (payment_status IS DISTINCT FROM 'cancelled'::active_cancelled_enum)`
  - `idx_payments_customer_id`: `BTREE` on `(customer_id)`
  - `idx_payments_customer_open_fifo`: `BTREE` on `(customer_id, finance_id, due_date, created_at)` `WHERE ((payment_status = 'active'::active_cancelled_enum) AND (status = ANY (ARRAY['pending'::payment_status_enum, 'partial'::payment_status_enum])))`
  - `idx_payments_fin_bill_lower`: `BTREE` on `(finance_id, lower(btrim((bill_number)::text)))` `WHERE ((bill_number IS NOT NULL) AND (btrim((bill_number)::text) <> ''::text) AND (payment_status IS DISTINCT FROM 'cancelled'::active_cancelled_enum))`
  - `idx_payments_finance_id`: `BTREE` on `(finance_id)`
  - `idx_payments_mobile_app_payment_id`: `BTREE` on `(mobile_app_payment_id)`
  - `idx_payments_payment_date`: `BTREE` on `(payment_date)`
  - `idx_payments_fin_created_desc`: `BTREE` on `(finance_id, created_at DESC, id DESC)`
  - `idx_payments_fin_paydate_created_desc`: `BTREE` on `(finance_id, payment_date DESC, created_at DESC, id DESC)`
  - `idx_payments_fin_cust_active_cov`: `BTREE` on `(finance_id, customer_id)` `WHERE payment_status = 'active'::public.active_cancelled_enum`
  - `idx_payments_bill_no_trgm`: `GIN` on `(bill_number gin_trgm_ops)`
- **ENUM Usage:** `status` -> [`payment_status_enum`](./enums_documentation.md#payment-status-enum), `payment_status` -> [`active_cancelled_enum`](./enums_documentation.md#active-cancelled-enum), `payment_mode` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum), `payment_mode_1` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum)
- **Related Tables:** References: `loan_charge_invoices`, `mobile_app_payment`, `users`; Referenced by: `acc_vouchers`, `auto_debit_execution_logs`, `field_posting_items`, `loan_charge_invoices`, `promise_to_pay`, `qr_payment_requests`
- **Triggers (4):**
  - `trg_payments_pi_sync` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_payments_pi_sync()`
  - `trg_voice_reconcile_on_payment_del` (AFTER DELETE FOR EACH STATEMENT) -> `fn_trg_voice_reconcile_on_payment_del()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
  - `trg_voice_reconcile_on_payment_ins` (AFTER INSERT FOR EACH STATEMENT) -> `fn_trg_voice_reconcile_on_payment_ins()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
  - `trg_voice_reconcile_on_payment_upd` (AFTER UPDATE FOR EACH STATEMENT) -> `fn_trg_voice_reconcile_on_payment_upd()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
- **Referenced by Functions:** `fn_calculate_loan_ledger_summary()`, `fn_calculate_staff_monthly_payroll()`, `fn_existing_max_doc_number()`, `fn_get_voice_loan_financial_facts()`, `fn_process_customer_payment()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_sub_due_parent_status_sync()`, `fn_trg_sub_due_pi_sync()`
- **Determinable Business Rules:**
  - Trigger `trg_payments_pi_sync` + `chk_payments_pi_sum` enforce non-negative `principal_amount + interest_amount = amount` using interest-first allocation (`fn_split_amount_interest_first`).
  - Mutations fire statement-level Voice AI reconciliation triggers (`trg_voice_reconcile_on_payment_*`).

### `auto_debit_execution_logs`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Execution, retry, UTR, webhook payload, and reconciliation logs for scheduled `auto_debit_mandates` debits.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `mandate_id` | `uuid` | NO | — | FK -> `auto_debit_mandates(id)` | Not explicitly documented in source SQL. |
| `loan_id` | `uuid` | NO | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `scheduled_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `execution_date` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `debit_amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `provider_txn_id` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `utr_number` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `status` | `payment_transaction_status_enum` | NO | `'initiated'::payment_transaction_status_enum` | — | Not explicitly documented in source SQL. |
| `retry_count` | `smallint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `failure_reason` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `payment_id` | `uuid` | YES | — | FK -> `payments(id)` | Not explicitly documented in source SQL. |
| `webhook_response` | `jsonb` | YES | — | — | Not explicitly documented in source SQL. |
| `reconciled_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`auto_debit_execution_logs_pkey`)
- **Foreign Keys:**
  - `fk_adel_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_adel_mandate`: `(mandate_id)` -> `public.auto_debit_mandates(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_adel_payment`: `(payment_id)` -> `public.payments(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT auto_debit_exec_unique_trigger UNIQUE (mandate_id, scheduled_date, retry_count)`
- **Check Constraints:**
  - `CONSTRAINT auto_debit_execution_logs_debit_amount_check CHECK ((debit_amount > (0)::numeric))`
- **Indexes (2):**
  - `idx_adel_mandate_date`: `BTREE` on `(mandate_id, scheduled_date)`
  - `idx_adel_utr`: `BTREE` on `(utr_number)`
- **ENUM Usage:** `status` -> [`payment_transaction_status_enum`](./enums_documentation.md#payment-transaction-status-enum)
- **Related Tables:** References: `auto_debit_mandates`, `loans`, `payments`
- **Triggers:** None
- **Referenced by Functions:** None

### `penalties`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Overdue penalty assessments per loan with per-day rate, base/other charges, and optional `settled_payment_id` link to `mobile_app_payment`.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `loan_id` | `uuid` | NO | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `overdue_days` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `per_day_rate` | `numeric(10,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `base_penalty` | `numeric(12,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `other_charges` | `numeric(12,2)` | NO | `0` | — | Not explicitly documented in source SQL. |
| `total_penalty` | `numeric(12,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `calculated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `settled_payment_id` | `uuid` | YES | — | FK -> `mobile_app_payment(id)` | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`penalties_pkey`)
- **Foreign Keys:**
  - `fk_penalty_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_penalty_settled_payment`: `(settled_payment_id)` -> `public.mobile_app_payment(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_penalty_loan`: `BTREE` on `(loan_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `loans`, `mobile_app_payment`
- **Triggers:** None
- **Referenced by Functions:** `fn_calculate_loan_ledger_summary()`

### `promise_to_pay`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Loan Applications, Origination & Lifecycle
- **Purpose:** Borrower EMI payment commitments (PTPs) created by staff or Voice AI, reconciled automatically when verified payments arrive.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `user_id` | `uuid` | YES | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `promised_amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `promised_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `ptp_status` | `ptp_status_enum` | NO | `'pending'::ptp_status_enum` | — | Not explicitly documented in source SQL. |
| `broken_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `reason` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `note` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `is_superseded` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `last_follow_up_date` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `call_log_id` | `uuid` | YES | — | FK -> `ai_telecalling_call_logs(id)` | Not explicitly documented in source SQL. |
| `promised_time_text` | `character varying(80)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_partial_payment` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `baseline_paid_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `verified_paid_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `verified_payment_id` | `uuid` | YES | — | FK -> `payments(id)` | Not explicitly documented in source SQL. |
| `verified_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `policy_version` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `idempotency_key` | `character varying(120)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`promise_to_pay_pkey`)
- **Foreign Keys:**
  - `fk_ptp_agent`: `(user_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_ptp_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ptp_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ptp_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `promise_to_pay_verified_payment_id_fkey`: `(verified_payment_id)` -> `public.payments(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `promise_to_pay_call_log_id_fkey`: `(call_log_id)` -> `public.ai_telecalling_call_logs(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `AutoFinex_ai_voice_schema.sql`)*
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT promise_to_pay_promised_amount_check CHECK ((promised_amount > (0)::numeric))`
- **Indexes (6):**
  - `idx_ptp_active_customer`: `BTREE` on `(customer_id, promised_date)` `WHERE ((ptp_status = 'pending'::ptp_status_enum) AND (is_superseded = false))`
  - `idx_ptp_cust_date`: `BTREE` on `(customer_id, promised_date)`
  - `idx_ptp_loan_id`: `BTREE` on `(loan_id)` `WHERE (loan_id IS NOT NULL)`
  - `idx_ptp_user_date`: `BTREE` on `(user_id, promised_date, ptp_status)`
  - `uq_ptp_finance_idem`: UNIQUE `BTREE` on `(finance_id, idempotency_key)` `WHERE (idempotency_key IS NOT NULL)`
  - `idx_ptp_fin_cust`: `BTREE` on `(finance_id, customer_id)`
- **ENUM Usage:** `ptp_status` -> [`ptp_status_enum`](./enums_documentation.md#ptp-status-enum)
- **Related Tables:** References: `ai_telecalling_call_logs`, `customers`, `finance_detail`, `loans`, `payments`, `users`; Referenced by: `ai_telecalling_leads`, `field_posting_items`, `ptp_follow_ups`, `voice_call_summaries`
- **Triggers (3):**
  - `trg_track_ptp_broken` (BEFORE UPDATE OF ptp_status FOR EACH ROW) -> `fn_trg_track_ptp_broken()`
  - `trg_voice_ptp_after_status` (AFTER UPDATE OF ptp_status FOR EACH ROW WHEN `(((new.ptp_status IS DISTINCT FROM old.ptp_status) AND (new.ptp_status = ANY (ARRAY['paid'::ptp_status_enum, 'broken'::ptp_status_enum]))))`) -> `fn_trg_voice_ptp_after_status()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
  - `trg_voice_ptp_before_insert` (BEFORE INSERT FOR EACH ROW) -> `fn_trg_voice_ptp_before_insert()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
- **Referenced by Functions:** `fn_complete_voice_call()`, `fn_expire_broken_ptps()`, `fn_get_customer_risk_score()`, `fn_get_precall_memory_bundle()`, `fn_reconcile_customer_voice_state()`, `fn_record_telecall_outcome()`, `fn_refresh_daily_overdue_leads()`, `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_voice_ptp_before_insert()`

### `provider_reviews`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Public Flipkart-style borrower ratings (1–5) and reviews for a finance company, strictly gated by `loan_id` ownership (one review per customer-loan).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `loan_id` | `uuid` | NO | — | FK -> `loans(id)` | Required FK to `loans.id` proving the reviewer held a loan with the finance company (`UNIQUE(customer_account_id, loan_id)`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `rating` | `smallint` | NO | — | — | Star rating constrained to integer `1`–`5` (`chk_review_rating`). |
| `review_text` | `character varying(500)` | YES | `` | — | Public borrower review text (max 500 characters). |
| `is_pinned` | `boolean` | NO | `false` | — | Highlights a pinned review at the top of a finance company's public profile. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`provider_reviews_pkey`)
- **Foreign Keys:**
  - `fk_review_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_review_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_review_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT provider_reviews_customer_account_id_loan_id_key UNIQUE (customer_account_id, loan_id)`
- **Check Constraints:**
  - `CONSTRAINT chk_review_rating CHECK (((rating >= 1) AND (rating <= 5)))`
- **Indexes (1):**
  - `idx_review_finance`: `BTREE` on `(finance_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `customer_accounts`, `finance_detail`, `loans`
- **Triggers:** None
- **Referenced by Functions:** None
- **Determinable Business Rules:**
  - Eligibility requires a valid `loan_id` FK; `UNIQUE(customer_account_id, loan_id)` enforces one review per customer per loan; rating constrained to `1..5`.

### `ptp_follow_ups`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Loan Applications, Origination & Lifecycle
- **Purpose:** Call follow-up logs recorded against a `promise_to_pay` record.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `ptp_id` | `uuid` | NO | — | FK -> `promise_to_pay(id)` | Not explicitly documented in source SQL. |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `call_status` | `ptp_call_status_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `notes` | `text` | NO | — | — | Not explicitly documented in source SQL. |
| `next_follow_up_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`ptp_follow_ups_pkey`)
- **Foreign Keys:**
  - `fk_pfu_ptp`: `(ptp_id)` -> `public.promise_to_pay(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_pfu_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_pfu_ptp`: `BTREE` on `(ptp_id, created_at DESC)`
- **ENUM Usage:** `call_status` -> [`ptp_call_status_enum`](./enums_documentation.md#ptp-call-status-enum)
- **Related Tables:** References: `promise_to_pay`, `users`
- **Triggers:** None
- **Referenced by Functions:** None

### `qr_payment_requests`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Dynamic UPI QR payment requests (generated by agents or Voice AI), including WhatsApp delivery status and payment reconciliation.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `agent_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `qr_string` | `text` | NO | — | — | Not explicitly documented in source SQL. |
| `qr_ref` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `status` | `qr_payment_status_enum` | NO | `'generated'::qr_payment_status_enum` | — | Not explicitly documented in source SQL. |
| `payment_id` | `uuid` | YES | — | FK -> `payments(id)` | Not explicitly documented in source SQL. |
| `gateway_order_id` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `gateway_payment_id` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `expires_at` | `timestamp without time zone` | NO | — | — | Not explicitly documented in source SQL. |
| `paid_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `call_log_id` | `uuid` | YES | — | FK -> `ai_telecalling_call_logs(id)` | Not explicitly documented in source SQL. |
| `whatsapp_phone` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `whatsapp_wamid` | `character varying(160)` | YES | `` | — | Not explicitly documented in source SQL. |
| `whatsapp_status` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `idempotency_key` | `character varying(120)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`qr_payment_requests_pkey`)
- **Foreign Keys:**
  - `fk_qpr_agent`: `(agent_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_qpr_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_qpr_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_qpr_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_qpr_payment`: `(payment_id)` -> `public.payments(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `qr_payment_requests_call_log_id_fkey`: `(call_log_id)` -> `public.ai_telecalling_call_logs(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`) *(cross-file via `AutoFinex_ai_voice_schema.sql`)*
- **Unique Constraints:**
  - `CONSTRAINT qr_payment_requests_qr_ref_key UNIQUE (qr_ref)`
- **Check Constraints:**
  - `CONSTRAINT qr_payment_requests_amount_check CHECK ((amount > (0)::numeric))`
- **Indexes (2):**
  - `idx_qpr_ref`: `BTREE` on `(qr_ref)`
  - `ux_qpr_idempotency_key`: UNIQUE `BTREE` on `(idempotency_key)` `WHERE (idempotency_key IS NOT NULL)`
- **ENUM Usage:** `status` -> [`qr_payment_status_enum`](./enums_documentation.md#qr-payment-status-enum)
- **Related Tables:** References: `ai_telecalling_call_logs`, `customers`, `finance_detail`, `loans`, `payments`, `users`
- **Triggers (1):**
  - `trg_voice_qr_paid_sync` (AFTER UPDATE OF status FOR EACH ROW WHEN `(((new.status = 'paid'::qr_payment_status_enum) AND (old.status <> 'paid'::qr_payment_status_enum)))`) -> `fn_trg_voice_qr_paid_sync()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
- **Referenced by Functions:** None

### `receipts`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Digital Customer App payment receipts linked exclusively (XOR) to either `mobile_down_payment` or `mobile_app_payment`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `down_payment_id` | `uuid` | YES | — | FK -> `mobile_down_payment(id)` | Not explicitly documented in source SQL. |
| `app_payment_id` | `uuid` | YES | — | FK -> `mobile_app_payment(id)` | Not explicitly documented in source SQL. |
| `receipt_number` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `file_url` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `generated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`receipts_pkey`)
- **Foreign Keys:**
  - `fk_receipt_app_payment`: `(app_payment_id)` -> `public.mobile_app_payment(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_receipt_down_payment`: `(down_payment_id)` -> `public.mobile_down_payment(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT receipts_app_payment_id_key UNIQUE (app_payment_id)`
  - `CONSTRAINT receipts_down_payment_id_key UNIQUE (down_payment_id)`
  - `CONSTRAINT receipts_receipt_number_key UNIQUE (receipt_number)`
- **Check Constraints:**
  - `CONSTRAINT chk_receipt_one_source CHECK ((((down_payment_id IS NOT NULL) AND (app_payment_id IS NULL)) OR ((down_payment_id IS NULL) AND (app_payment_id IS NOT NULL))))`
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** References: `mobile_app_payment`, `mobile_down_payment`
- **Triggers:** None
- **Referenced by Functions:** None
- **Determinable Business Rules:**
  - `chk_receipt_one_source` enforces strict XOR: each receipt links to either `down_payment_id` OR `app_payment_id`, never both or neither.

### `seizing_vehicle`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Vehicle Inventory, Marketplace & Recovery
- **Purpose:** Vehicle repossession/seizing records, seizing charges, release dates, and assigned `godowns` yard.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `vehicle_id` | `uuid` | NO | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `seizing_charge` | `numeric(10,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `description` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `seized_by` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `seizing_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `status` | `seizing_status_enum` | YES | `'Pending'::seizing_status_enum` | — | Not explicitly documented in source SQL. |
| `release_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `bill_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `godown_id` | `uuid` | YES | — | FK -> `godowns(id)` | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`seizing_vehicle_pkey`)
- **Foreign Keys:**
  - `fk_seizing_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_seizing_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_seizing_godown`: `(godown_id)` -> `public.godowns(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_seizing_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (5):**
  - `idx_seizing_customer`: `BTREE` on `(customer_id)`
  - `idx_seizing_finance`: `BTREE` on `(finance_id)`
  - `idx_seizing_godown`: `BTREE` on `(godown_id)`
  - `idx_seizing_vehicle_id`: `BTREE` on `(vehicle_id)`
  - `idx_seizing_fin_cust`: `BTREE` on `(finance_id, customer_id)`
- **ENUM Usage:** `status` -> [`seizing_status_enum`](./enums_documentation.md#seizing-status-enum)
- **Related Tables:** References: `customers`, `finance_detail`, `godowns`, `vehicle_detail`; Referenced by: `field_posting_items`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`

### `field_posting_items`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Line items inside a `field_posting_batches` submission capturing field visit dispositions and linking to resulting payments, PTPs, or seizures.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `batch_id` | `uuid` | NO | — | FK -> `field_posting_batches(id)` | Not explicitly documented in source SQL. |
| `line_no` | `smallint` | NO | — | — | Not explicitly documented in source SQL. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | NO | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `disposition_type` | `character varying(20)` | NO | — | — | Not explicitly documented in source SQL. |
| `amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `remark` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `result_status` | `character varying(20)` | NO | `'open'::character varying` | — | Not explicitly documented in source SQL. |
| `released_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `payment_id` | `uuid` | YES | — | FK -> `payments(id)` | Not explicitly documented in source SQL. |
| `ptp_id` | `uuid` | YES | — | FK -> `promise_to_pay(id)` | Not explicitly documented in source SQL. |
| `seizing_id` | `uuid` | YES | — | FK -> `seizing_vehicle(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`field_posting_items_pkey`)
- **Foreign Keys:**
  - `fk_field_posting_items_batch`: `(batch_id)` -> `public.field_posting_batches(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_field_posting_items_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_field_posting_items_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_field_posting_items_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_field_posting_items_payment`: `(payment_id)` -> `public.payments(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_field_posting_items_ptp`: `(ptp_id)` -> `public.promise_to_pay(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_field_posting_items_seizing`: `(seizing_id)` -> `public.seizing_vehicle(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_field_posting_items_batch_line UNIQUE (batch_id, line_no)`
- **Check Constraints:**
  - `CONSTRAINT chk_field_posting_items_disposition CHECK (((disposition_type)::text = ANY ((ARRAY['not_paid'::character varying, 'postponed'::character varying, 'received'::character varying, 'seized'::character varying, 'spare_vehicle'::character varying, 'theft_vehicle'::character varying])::text[])))`
  - `CONSTRAINT chk_field_posting_items_line_amount CHECK (((line_no >= 1) AND (amount >= (0)::numeric)))`
  - `CONSTRAINT chk_field_posting_items_result_status CHECK (((result_status)::text = ANY ((ARRAY['open'::character varying, 'released'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (6):**
  - `idx_field_posting_items_customer`: `BTREE` on `(customer_id)`
  - `idx_field_posting_items_finance_status`: `BTREE` on `(finance_id, result_status)`
  - `idx_field_posting_items_loan`: `BTREE` on `(loan_id)`
  - `idx_field_posting_items_payment`: `BTREE` on `(payment_id)` `WHERE (payment_id IS NOT NULL)`
  - `idx_field_posting_items_ptp`: `BTREE` on `(ptp_id)` `WHERE (ptp_id IS NOT NULL)`
  - `idx_field_posting_items_seizing`: `BTREE` on `(seizing_id)` `WHERE (seizing_id IS NOT NULL)`
- **ENUM Usage:** None
- **Related Tables:** References: `customers`, `field_posting_batches`, `finance_detail`, `loans`, `payments`, `promise_to_pay`, `seizing_vehicle`; Referenced by: `hl_charge_items`
- **Triggers (3):**
  - `trg_field_posting_items_lifecycle_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_guard_posting_item_lifecycle()`
  - `trg_field_posting_items_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_enforce_senthur_tenant_guard()`
  - `trg_field_posting_items_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`

### `hl_charge_items`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Non-EMI Lending, Deposits, Field Postings & OCR
- **Purpose:** Per-customer charge line items within an `hl_charge_batches` batch and settlement link to `field_posting_items`.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `batch_id` | `uuid` | NO | — | FK -> `hl_charge_batches(id)` | Not explicitly documented in source SQL. |
| `line_no` | `smallint` | NO | — | — | Not explicitly documented in source SQL. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | NO | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `actual_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `post_amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `remark` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `result_status` | `character varying(20)` | NO | `'open'::character varying` | — | Not explicitly documented in source SQL. |
| `released_posting_item_id` | `uuid` | YES | — | FK -> `field_posting_items(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`hl_charge_items_pkey`)
- **Foreign Keys:**
  - `fk_hl_charge_items_batch`: `(batch_id)` -> `public.hl_charge_batches(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_hl_charge_items_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_hl_charge_items_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_hl_charge_items_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_hl_charge_items_posting_item`: `(released_posting_item_id)` -> `public.field_posting_items(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_hl_charge_items_batch_line UNIQUE (batch_id, line_no)`
- **Check Constraints:**
  - `CONSTRAINT chk_hl_charge_items_amounts CHECK (((line_no >= 1) AND (actual_amount >= (0)::numeric) AND (post_amount >= (0)::numeric) AND ((actual_amount > (0)::numeric) OR (post_amount > (0)::numeric))))`
  - `CONSTRAINT chk_hl_charge_items_result_status CHECK (((result_status)::text = ANY ((ARRAY['open'::character varying, 'settled'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (3):**
  - `idx_hl_charge_items_customer`: `BTREE` on `(customer_id)`
  - `idx_hl_charge_items_loan`: `BTREE` on `(loan_id)`
  - `ux_hl_charge_items_released_posting`: UNIQUE `BTREE` on `(released_posting_item_id)` `WHERE ((released_posting_item_id IS NOT NULL) AND ((result_status)::text <> 'cancelled'::text))`
- **ENUM Usage:** None
- **Related Tables:** References: `customers`, `field_posting_items`, `finance_detail`, `hl_charge_batches`, `loans`
- **Triggers (2):**
  - `trg_hl_charge_items_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_enforce_senthur_tenant_guard()`
  - `trg_hl_charge_items_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_posting_item_lifecycle()`

### `staff_customer_visits`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Staff, Field Agents, Attendance & Payroll
- **Purpose:** Field agent customer visit logs with meeting GPS coordinates, computed distance, outcome, and proof photo.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `user_id` | `uuid` | NO | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `meet_distance` | `numeric(8,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `customer_lat` | `numeric(10,7)` | YES | `` | — | Not explicitly documented in source SQL. |
| `customer_lng` | `numeric(10,7)` | YES | `` | — | Not explicitly documented in source SQL. |
| `meeting_lat` | `numeric(10,7)` | NO | — | — | Not explicitly documented in source SQL. |
| `meeting_lng` | `numeric(10,7)` | NO | — | — | Not explicitly documented in source SQL. |
| `meeting_location` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `visit_time` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `outcome` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `proof_photo_url` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`staff_customer_visits_pkey`)
- **Foreign Keys:**
  - `fk_scv_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_scv_user`: `(user_id)` -> `public.users(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_scv_cust_date`: `BTREE` on `(customer_id, visit_time DESC)`
  - `idx_scv_user_date`: `BTREE` on `(user_id, visit_time DESC)`
- **ENUM Usage:** None
- **Related Tables:** References: `customers`, `users`
- **Triggers:** None
- **Referenced by Functions:** None

### `sub_due`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Payments, Settlements, Mandates & Receipts
- **Purpose:** Partial EMI / sub-due collection rows settling open or partial parent `payments` rows, automatically synchronized by triggers.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `payment_id` | `uuid` | NO | — | — | Parent `payments.id` settled by this partial payment (unconstrained at DB level — enforced in triggers/functions). |
| `bill_number` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `payment_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `paid_amount` | `numeric(15,2)` | NO | — | — | Partial installment amount received. |
| `principal_amount` | `numeric(15,2)` | NO | `0.00` | — | Principal split auto-validated/computed by `trg_sub_due_pi_sync`. |
| `interest_amount` | `numeric(15,2)` | NO | `0.00` | — | Interest split auto-validated/computed by `trg_sub_due_pi_sync`. |
| `payment_mode` | `pay_mode_enum` | YES | `'cash'::pay_mode_enum` | — | Not explicitly documented in source SQL. |
| `payment_mode_amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `payment_mode_1` | `pay_mode_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `payment_mode_1_amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `status` | `active_cancelled_enum` | YES | `'active'::active_cancelled_enum` | — | Record validity (`'active'` or `'cancelled'`). |
| `collected_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `cancelled_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_approved` | `boolean` | YES | `true` | — | Not explicitly documented in source SQL. |
| `approved_by_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `approved_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `edited_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `edited_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `mobile_app_payment_id` | `uuid` | YES | — | FK -> `mobile_app_payment(id)` | FK to `mobile_app_payment.id` when paid via Customer Mobile App. |

- **Primary Key:** `(id)` (`sub_due_pkey`)
- **Foreign Keys:**
  - `fk_subdue_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_subdue_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_subdue_mobile_app_payment`: `(mobile_app_payment_id)` -> `public.mobile_app_payment(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `sub_due_approved_by_id_fkey`: `(approved_by_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_sub_due_pi_sum CHECK (((principal_amount >= (0)::numeric) AND (interest_amount >= (0)::numeric) AND ((COALESCE(paid_amount, (0)::numeric) < (0)::numeric) OR (round((principal_amount + interest_amount), 2) = GREATEST(0.00, round(COALESCE(paid_amount, (0)::numeric), 2))))))`
- **Indexes (5):**
  - `idx_subdue_customer_id`: `BTREE` on `(customer_id)`
  - `idx_subdue_finance_id`: `BTREE` on `(finance_id)`
  - `idx_subdue_mobile_app_payment_id`: `BTREE` on `(mobile_app_payment_id)`
  - `idx_subdue_payment_id`: `BTREE` on `(payment_id)`
  - `idx_subdue_payment_active`: `BTREE` on `(payment_id)` `WHERE status IS DISTINCT FROM 'cancelled'::public.active_cancelled_enum`
- **ENUM Usage:** `payment_mode` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum), `payment_mode_1` -> [`pay_mode_enum`](./enums_documentation.md#pay-mode-enum), `status` -> [`active_cancelled_enum`](./enums_documentation.md#active-cancelled-enum)
- **Related Tables:** References: `customers`, `finance_detail`, `mobile_app_payment`, `users`
- **Triggers (5):**
  - `trg_sub_due_parent_status_sync` (AFTER INSERT OR DELETE OR UPDATE FOR EACH ROW) -> `fn_trg_sub_due_parent_status_sync()`
  - `trg_sub_due_pi_sync` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_sub_due_pi_sync()`
  - `trg_voice_reconcile_on_sub_due_del` (AFTER DELETE FOR EACH STATEMENT) -> `fn_trg_voice_reconcile_on_sub_due_del()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
  - `trg_voice_reconcile_on_sub_due_ins` (AFTER INSERT FOR EACH STATEMENT) -> `fn_trg_voice_reconcile_on_sub_due_ins()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
  - `trg_voice_reconcile_on_sub_due_upd` (AFTER UPDATE FOR EACH STATEMENT) -> `fn_trg_voice_reconcile_on_sub_due_upd()` *(attached in `AutoFinex_ai_voice_schema.sql`)*
- **Referenced by Functions:** `fn_calculate_loan_ledger_summary()`, `fn_existing_max_doc_number()`, `fn_get_voice_loan_financial_facts()`, `fn_process_customer_payment()`, `fn_trg_sub_due_parent_status_sync()`, `fn_trg_sub_due_pi_sync()`
- **Determinable Business Rules:**
  - Trigger `trg_sub_due_pi_sync` enforces P&I split across sibling sub-dues; `trg_sub_due_parent_status_sync` automatically promotes/demotes parent `payments.status` (`pending` / `partial` / `paid`).

### `vehicle_assured`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Vehicle Inventory, Marketplace & Recovery
- **Purpose:** Per-vehicle assurance badges/perks displayed on hosted marketplace listings.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `vehicle_id` | `uuid` | NO | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `assurance_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `remarks` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | NO | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`vehicle_assured_pkey`)
- **Foreign Keys:**
  - `fk_vehicle_assured_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_vehicle_assured_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vehicle_assured_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_vehicle_assurance UNIQUE (vehicle_id, assurance_name)`
- **Check Constraints:** None
- **Indexes (4):**
  - `idx_va_assurance_name`: `BTREE` on `(assurance_name)`
  - `idx_va_created_by`: `BTREE` on `(created_by)`
  - `idx_va_finance_id`: `BTREE` on `(finance_id)`
  - `idx_va_vehicle_id`: `BTREE` on `(vehicle_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `users`, `vehicle_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `vehicle_custody_records`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Vehicle Inventory, Marketplace & Recovery
- **Purpose:** Police station and fitting-yard custody register tracking custody entry and release dates for financed vehicles.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `vehicle_id` | `uuid` | NO | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `entry_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `custody_category` | `character varying(30)` | NO | `'police_station'::character varying` | — | Not explicitly documented in source SQL. |
| `location_or_station` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `remark` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'in_custody'::character varying` | — | Not explicitly documented in source SQL. |
| `release_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `release_remark` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`vehicle_custody_records_pkey`)
- **Foreign Keys:**
  - `fk_vehicle_custody_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_vehicle_custody_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_vehicle_custody_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vehicle_custody_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_vehicle_custody_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_vehicle_custody_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_vehicle_custody_category CHECK (((custody_category)::text = ANY ((ARRAY['police_station'::character varying, 'fitting'::character varying, 'other'::character varying])::text[])))`
  - `CONSTRAINT chk_vehicle_custody_dates CHECK (((release_date IS NULL) OR (release_date >= entry_date)))`
  - `CONSTRAINT chk_vehicle_custody_status CHECK (((status)::text = ANY ((ARRAY['in_custody'::character varying, 'released'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (5):**
  - `idx_vehicle_custody_customer`: `BTREE` on `(customer_id)`
  - `idx_vehicle_custody_finance_cat_status`: `BTREE` on `(finance_id, custody_category, status, entry_date DESC)`
  - `idx_vehicle_custody_loan`: `BTREE` on `(loan_id)` `WHERE (loan_id IS NOT NULL)`
  - `idx_vehicle_custody_vehicle`: `BTREE` on `(vehicle_id)`
  - `ux_vehicle_custody_active_vehicle`: UNIQUE `BTREE` on `(vehicle_id)` `WHERE ((status)::text = 'in_custody'::text)`
- **ENUM Usage:** None
- **Related Tables:** References: `customers`, `finance_detail`, `loans`, `users`, `vehicle_detail`
- **Triggers (3):**
  - `trg_vehicle_custody_records_closed_guard` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_guard_closed_record_mutation()`
  - `trg_vehicle_custody_records_tenant_guard` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_enforce_senthur_tenant_guard()`
  - `trg_vehicle_custody_records_touch_updated_at` (BEFORE UPDATE FOR EACH ROW) -> `fn_trg_touch_updated_at()`
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_guard_closed_record_mutation()`

### `vehicle_expenses`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Vehicle Inventory, Marketplace & Recovery
- **Purpose:** Refurbishment, repair, and maintenance expenses incurred on inventory vehicles.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `vehicle_id` | `uuid` | NO | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `expense_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `description` | `character varying(500)` | NO | — | — | Not explicitly documented in source SQL. |
| `amount` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`vehicle_expenses_pkey`)
- **Foreign Keys:**
  - `fk_expenses_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_expenses_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (6):**
  - `ft_ve_description`: `GIN` on `(to_tsvector('simple'::regconfig, (description)::text))`
  - `idx_ve_amount`: `BTREE` on `(amount)`
  - `idx_ve_expense_date`: `BTREE` on `(expense_date)`
  - `idx_ve_finance_id`: `BTREE` on `(finance_id)`
  - `idx_ve_vehicle_date`: `BTREE` on `(vehicle_id, expense_date)`
  - `idx_ve_vehicle_id`: `BTREE` on `(vehicle_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `vehicle_detail`; Referenced by: `acc_vouchers`
- **Triggers:** None
- **Referenced by Functions:** None

### `vehicle_media`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Vehicle Inventory, Marketplace & Recovery
- **Purpose:** Hosted and inventory vehicle image and video assets (`front`, `side`, `back`, `interior`, `additional`, `video`) with thumbnail and primary flag.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `vehicle_id` | `uuid` | NO | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `media_url` | `character varying(500)` | NO | — | — | Storage URL/path of the vehicle photo or video (sign before exposing if stored in private S3/R2). |
| `media_type` | `vehicle_media_type_enum` | NO | — | — | Media angle/type (`vehicle_media_type_enum`: `front`, `side`, `back`, `interior`, `additional`, `video`). |
| `thumbnail_url` | `character varying(500)` | YES | `` | — | Optional thumbnail URL for fast list rendering. |
| `is_primary` | `smallint` | YES | `0` | — | Primary cover image indicator (`1` = primary thumbnail, `0` = secondary). |
| `file_size` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `duration_seconds` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `upload_date` | `date` | YES | `CURRENT_DATE` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | YES | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`vehicle_media_pkey`)
- **Foreign Keys:**
  - `fk_media_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_media_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (4):**
  - `idx_vm_finance_id`: `BTREE` on `(finance_id)`
  - `idx_vm_media_type`: `BTREE` on `(media_type)`
  - `idx_vm_primary`: `BTREE` on `(is_primary)`
  - `idx_vm_vehicle_id`: `BTREE` on `(vehicle_id)`
- **ENUM Usage:** `media_type` -> [`vehicle_media_type_enum`](./enums_documentation.md#vehicle-media-type-enum)
- **Related Tables:** References: `finance_detail`, `vehicle_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `wishlist`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Customer Identity, Auth & App Engagement
- **Purpose:** Customer Mobile App saved/liked hosted vehicle wishlist (`UNIQUE(customer_account_id, vehicle_detail_id)`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_account_id` | `uuid` | NO | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `vehicle_detail_id` | `uuid` | NO | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`wishlist_pkey`)
- **Foreign Keys:**
  - `fk_wishlist_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_wishlist_vehicle`: `(vehicle_detail_id)` -> `public.vehicle_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT wishlist_customer_account_id_vehicle_detail_id_key UNIQUE (customer_account_id, vehicle_detail_id)`
- **Check Constraints:** None
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** References: `customer_accounts`, `vehicle_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `app_release_policy`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Authoritative CU AutoFinex desktop OTA release policy (Mandatory vs Optional) and Tauri v2 platform manifest.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `channel` | `TEXT` | NO | `'stable'` | PK | Not explicitly documented in source SQL. |
| `latest_version` | `TEXT` | NO | — | — | Not explicitly documented in source SQL. |
| `min_required_version` | `TEXT` | NO | — | — | Not explicitly documented in source SQL. |
| `release_notes` | `TEXT` | NO | `''` | — | Not explicitly documented in source SQL. |
| `pub_date` | `TIMESTAMPTZ` | NO | `NOW()` | — | Not explicitly documented in source SQL. |
| `platforms` | `JSONB` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `updated_by` | `TEXT` | YES | — | — | Not explicitly documented in source SQL. |
| `updated_at` | `TIMESTAMPTZ` | NO | `NOW()` | — | Record last-modification timestamp. |

- **Primary Key:** `(channel)`
- **Foreign Keys:** None
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** None (no explicit FKs)
- **Triggers:** None
- **Referenced by Functions:** None

### `platform_settings`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Global Rimi FinanceHub admin platform settings (system branding, maintenance mode, login hours, password policy, referral & approval flags).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `key` | `TEXT` | NO | — | PK | Not explicitly documented in source SQL. |
| `value` | `JSONB` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `updated_by` | `TEXT` | YES | — | — | Not explicitly documented in source SQL. |
| `updated_at` | `TIMESTAMPTZ` | NO | `NOW()` | — | Record last-modification timestamp. |

- **Primary Key:** `(key)` (`platform_settings_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_ps_key_len CHECK (length(btrim(key)) >= 1 AND length(key) <= 80)`
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** None (no explicit FKs)
- **Triggers:** None
- **Referenced by Functions:** None

### `admin_activity_logs`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Functional Module:** Finance Company, Subscriptions, RBAC & Platform
- **Purpose:** Immutable audit trail of super-admin operations across plans, subscriptions, add-ons, features, releases, and settings.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `UUID` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `action` | `TEXT` | NO | — | — | Not explicitly documented in source SQL. |
| `module` | `TEXT` | NO | — | — | Not explicitly documented in source SQL. |
| `performed_by` | `TEXT` | NO | `'Super Admin'` | — | Not explicitly documented in source SQL. |
| `target_type` | `TEXT` | YES | — | — | Not explicitly documented in source SQL. |
| `target_id` | `TEXT` | YES | — | — | Not explicitly documented in source SQL. |
| `status` | `TEXT` | NO | `'success'` | — | Not explicitly documented in source SQL. |
| `metadata` | `JSONB` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `created_at` | `TIMESTAMPTZ` | NO | `NOW()` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`admin_activity_logs_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_aal_action_len CHECK (length(btrim(action)) >= 1 AND length(action) <= 255)`
  - `CONSTRAINT chk_aal_module_len CHECK (length(btrim(module)) >= 1 AND length(module) <= 50)`
  - `CONSTRAINT chk_aal_performed_by_len CHECK (length(btrim(performed_by)) >= 1 AND length(performed_by) <= 100)`
  - `CONSTRAINT chk_aal_status CHECK (status IN ('success', 'warning', 'error'))`
- **Indexes (2):**
  - `idx_aal_created_desc`: `BTREE` on `(created_at DESC)`
  - `idx_aal_module_created_desc`: `BTREE` on `(module, created_at DESC)`
- **ENUM Usage:** None
- **Related Tables:** None (no explicit FKs)
- **Triggers:** None
- **Referenced by Functions:** None

## Part 2: Accounting & GST Invoicing Tables (`Autofinex_account_schema.sql` — 27 Tables)

### `acc_audit_log`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Field-level audit log recording INSERT/UPDATE/DELETE changes across accounting tables.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `table_name` | `character varying(60)` | NO | — | — | Not explicitly documented in source SQL. |
| `record_id` | `character varying(40)` | NO | — | — | Not explicitly documented in source SQL. |
| `field_name` | `character varying(80)` | NO | — | — | Not explicitly documented in source SQL. |
| `old_value` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `new_value` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `action` | `acc_audit_action_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `changed_by` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `changed_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `ip_address` | `character varying(45)` | YES | `` | — | Not explicitly documented in source SQL. |
| `session_id` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`acc_audit_log_pkey`)
- **Foreign Keys:**
  - `fk_aal_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_aal_finance_id`: `BTREE` on `(finance_id)`
  - `idx_aal_table_record`: `BTREE` on `(table_name, record_id)`
- **ENUM Usage:** `action` -> [`acc_audit_action_enum`](./enums_documentation.md#acc-audit-action-enum)
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_cost_centres`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Hierarchical cost centres per finance company, optionally linked to a specific vehicle.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `centre_code` | `character varying(30)` | NO | — | — | Not explicitly documented in source SQL. |
| `centre_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `parent_id` | `uuid` | YES | — | FK -> `acc_cost_centres(id)` | Not explicitly documented in source SQL. |
| `vehicle_id` | `uuid` | YES | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `is_active` | `boolean` | YES | `true` | — | Active status flag controlling whether the record is active. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_cost_centres_pkey`)
- **Foreign Keys:**
  - `fk_acc_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_acc_parent`: `(parent_id)` -> `public.acc_cost_centres(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_acc_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_centre_code_finance UNIQUE (finance_id, centre_code)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_acc_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `acc_cost_centres`, `finance_detail`, `vehicle_detail`; Referenced by: `acc_cost_centres`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_financial_years`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Accounting financial year periods (e.g. `2025-2026`) with current and lock flags per finance company.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `year_label` | `character(9)` | NO | — | — | Not explicitly documented in source SQL. |
| `start_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `end_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `is_current` | `boolean` | YES | `false` | — | Not explicitly documented in source SQL. |
| `is_locked` | `boolean` | YES | `false` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`acc_financial_years_pkey`)
- **Foreign Keys:**
  - `fk_afy_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_year_finance UNIQUE (finance_id, year_label)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_afy_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_group_master`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Global canonical 28 TallyPrime accounting system groups (15 primary + 13 secondary) shared by all finance companies.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `group_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `parent_id` | `uuid` | YES | — | FK -> `acc_group_master(id)` | Not explicitly documented in source SQL. |
| `nature` | `acc_group_nature_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `affects_gross_profit` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `behaves_like_subledger` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `nett_balance_report` | `acc_nett_balance_report_enum` | NO | `'Both'::acc_nett_balance_report_enum` | — | Not explicitly documented in source SQL. |
| `sequence_order` | `smallint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |

- **Primary Key:** `(id)` (`acc_group_master_pkey`)
- **Foreign Keys:**
  - `fk_agm_parent`: `(parent_id)` -> `public.acc_group_master(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_master_group_name UNIQUE (group_name)`
- **Check Constraints:** None
- **Indexes (3):**
  - `idx_agm_is_active`: `BTREE` on `(is_active)`
  - `idx_agm_nature`: `BTREE` on `(nature)`
  - `idx_agm_parent_id`: `BTREE` on `(parent_id)`
- **ENUM Usage:** `nature` -> [`acc_group_nature_enum`](./enums_documentation.md#acc-group-nature-enum), `nett_balance_report` -> [`acc_nett_balance_report_enum`](./enums_documentation.md#acc-nett-balance-report-enum)
- **Related Tables:** References: `acc_group_master`; Referenced by: `acc_group_master`, `acc_ledger_groups`, `acc_ledgers`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_groups`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Tenant-scoped custom and system-mapped accounting ledger groups forming the chart-of-accounts tree.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `group_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `alias` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `alias_lang` | `jsonb` | YES | — | — | Not explicitly documented in source SQL. |
| `parent_group_id` | `uuid` | YES | — | FK -> `acc_ledger_groups(id)` | Not explicitly documented in source SQL. |
| `nature` | `acc_group_nature_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `affects_gross_profit` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `behaves_like_subledger` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `nett_balance_report` | `acc_nett_balance_report_enum` | NO | `'Both'::acc_nett_balance_report_enum` | — | Not explicitly documented in source SQL. |
| `used_for_calculation` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `allocation_method` | `acc_allocation_method_enum` | NO | `'Not Applicable'::acc_allocation_method_enum` | — | Not explicitly documented in source SQL. |
| `is_system` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `system_group_type` | `acc_system_group_type_enum` | NO | `'Custom'::acc_system_group_type_enum` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `system_parent_id` | `uuid` | YES | — | FK -> `acc_group_master(id)` | Not explicitly documented in source SQL. |
| `custom_parent_id` | `uuid` | YES | — | FK -> `acc_ledger_groups(id)` | Not explicitly documented in source SQL. |
| `root_master_id` | `uuid` | YES | — | FK -> `acc_group_master(id)` | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`acc_ledger_groups_pkey`)
- **Foreign Keys:**
  - `fk_alg_custom_parent`: `(custom_parent_id)` -> `public.acc_ledger_groups(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_alg_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_alg_parent`: `(parent_group_id)` -> `public.acc_ledger_groups(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_alg_root_master`: `(root_master_id)` -> `public.acc_group_master(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_alg_sys_parent`: `(system_parent_id)` -> `public.acc_group_master(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_group_name_finance UNIQUE (finance_id, group_name)`
- **Check Constraints:** None
- **Indexes (8):**
  - `idx_alg_custom_parent_id`: `BTREE` on `(custom_parent_id)`
  - `idx_alg_finance_id`: `BTREE` on `(finance_id)`
  - `idx_alg_finance_nature`: `BTREE` on `(finance_id, nature)`
  - `idx_alg_is_active`: `BTREE` on `(is_active)`
  - `idx_alg_nature`: `BTREE` on `(nature)`
  - `idx_alg_parent_id`: `BTREE` on `(parent_group_id)`
  - `idx_alg_root_master_id`: `BTREE` on `(root_master_id)`
  - `idx_alg_sys_parent_id`: `BTREE` on `(system_parent_id)`
- **ENUM Usage:** `nature` -> [`acc_group_nature_enum`](./enums_documentation.md#acc-group-nature-enum), `nett_balance_report` -> [`acc_nett_balance_report_enum`](./enums_documentation.md#acc-nett-balance-report-enum), `allocation_method` -> [`acc_allocation_method_enum`](./enums_documentation.md#acc-allocation-method-enum), `system_group_type` -> [`acc_system_group_type_enum`](./enums_documentation.md#acc-system-group-type-enum)
- **Related Tables:** References: `acc_group_master`, `acc_ledger_groups`, `finance_detail`; Referenced by: `acc_ledger_groups`, `acc_ledgers`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledgers`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Tenant-scoped chart-of-accounts ledgers (bank, cash, customer, vehicle, income, expense, tax) in 3NF.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_code` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ledger_name` | `character varying(200)` | NO | — | — | Not explicitly documented in source SQL. |
| `alias` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `alias_regional` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `group_id` | `uuid` | YES | — | FK -> `acc_ledger_groups(id)` | Not explicitly documented in source SQL. |
| `master_group_id` | `uuid` | YES | — | FK -> `acc_group_master(id)` | Not explicitly documented in source SQL. |
| `reporting_under` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `inactive` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `opening_balance` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `ob_type` | `acc_entry_type_enum` | NO | `'Dr'::acc_entry_type_enum` | — | Not explicitly documented in source SQL. |
| `effective_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `freeze_balance` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `inv_values_affected` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `type_of_ledger` | `acc_ledger_type_enum` | NO | `'Not Applicable'::acc_ledger_type_enum` | — | Not explicitly documented in source SQL. |
| `rounding_method` | `acc_rounding_method_enum` | NO | `'Not Applicable'::acc_rounding_method_enum` | — | Not explicitly documented in source SQL. |
| `rounding_limit` | `numeric(10,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `appropriation_method` | `acc_appropriation_method_enum` | NO | `'Not Applicable'::acc_appropriation_method_enum` | — | Not explicitly documented in source SQL. |
| `method_to_allocate` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_additional_cost` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `cost_centre_applicable` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `cost_centre_allocation` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `ledger_flushing_method` | `acc_flushing_method_enum` | NO | `'Default'::acc_flushing_method_enum` | — | Not explicitly documented in source SQL. |
| `include_in_buyer_ledger` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `include_in_seller_ledger` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `customer_id` | `uuid` | YES | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `vehicle_id` | `uuid` | YES | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `is_bank_account` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_system` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledgers_pkey`)
- **Foreign Keys:**
  - `fk_al_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_al_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_al_group`: `(group_id)` -> `public.acc_ledger_groups(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_al_master_group`: `(master_group_id)` -> `public.acc_group_master(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_al_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_name_finance UNIQUE (finance_id, ledger_name)`
- **Check Constraints:**
  - `CONSTRAINT chk_ledger_under_exclusivity CHECK ((((group_id IS NOT NULL) AND (master_group_id IS NULL)) OR ((group_id IS NULL) AND (master_group_id IS NOT NULL))))`
- **Indexes (9):**
  - `idx_al_customer_id`: `BTREE` on `(customer_id)`
  - `idx_al_finance_id`: `BTREE` on `(finance_id)`
  - `idx_al_group_id`: `BTREE` on `(group_id)`
  - `idx_al_inactive`: `BTREE` on `(inactive)`
  - `idx_al_is_active`: `BTREE` on `(is_active)`
  - `idx_al_master_group_id`: `BTREE` on `(master_group_id)`
  - `idx_al_vehicle_id`: `BTREE` on `(vehicle_id)`
  - `idx_al_fin_active_name`: `BTREE` on `(finance_id, ledger_name)` `WHERE is_active = true AND NOT inactive`
  - `idx_al_ledger_name_trgm`: `GIN` on `(ledger_name gin_trgm_ops)`
- **ENUM Usage:** `ob_type` -> [`acc_entry_type_enum`](./enums_documentation.md#acc-entry-type-enum), `type_of_ledger` -> [`acc_ledger_type_enum`](./enums_documentation.md#acc-ledger-type-enum), `rounding_method` -> [`acc_rounding_method_enum`](./enums_documentation.md#acc-rounding-method-enum), `appropriation_method` -> [`acc_appropriation_method_enum`](./enums_documentation.md#acc-appropriation-method-enum), `ledger_flushing_method` -> [`acc_flushing_method_enum`](./enums_documentation.md#acc-flushing-method-enum)
- **Related Tables:** References: `acc_group_master`, `acc_ledger_groups`, `customers`, `finance_detail`, `vehicle_detail`; Referenced by: `acc_bill_references`, `acc_ledger_balances`, `acc_ledger_bank_config`, `acc_ledger_banking`, `acc_ledger_billwise`, `acc_ledger_loan_config`, `acc_ledger_mailing`, `acc_ledger_statutory`, `acc_ledger_tax_config`, `acc_ledger_tax`, `acc_voucher_entries`, `bad_debt_records`, `binding_loan_ledgers`, `binding_loan_receipts`, `deposit_ledgers`, `deposit_receipts`, `finance_settings`, `hl_charge_batches`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`

### `acc_ledger_balances`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Per-financial-year running Debit/Credit balance cache per ledger with generated `closing_dr` and `closing_cr`, auto-updated on voucher entry insert.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `financial_year` | `character(9)` | NO | — | — | Not explicitly documented in source SQL. |
| `opening_dr` | `numeric(15,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `opening_cr` | `numeric(15,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `period_dr` | `numeric(15,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `period_cr` | `numeric(15,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `closing_dr` | `numeric(15,2)` | YES | *Generated* | GENERATED ALWAYS AS ((opening_dr + period_dr)) STORED | Not explicitly documented in source SQL. |
| `closing_cr` | `numeric(15,2)` | YES | *Generated* | GENERATED ALWAYS AS ((opening_cr + period_cr)) STORED | Not explicitly documented in source SQL. |
| `last_updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`acc_ledger_balances_pkey`)
- **Foreign Keys:**
  - `fk_albal_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_albal_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_year UNIQUE (finance_id, ledger_id, financial_year)`
- **Check Constraints:** None
- **Indexes (3):**
  - `idx_albal_finance_id`: `BTREE` on `(finance_id)`
  - `idx_albal_financial_year`: `BTREE` on `(financial_year)`
  - `idx_albal_ledger_id`: `BTREE` on `(ledger_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `acc_ledgers`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_update_ledger_balance_after_insert()`

### `acc_ledger_bank_config`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** 1:1 bank reconciliation and cheque printing configuration for bank ledgers.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `recon_effective_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `set_alter_cheque_books` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `enable_cheque_printing` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `cheque_print_bank_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_bank_config_pkey`)
- **Foreign Keys:**
  - `fk_albc_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_albc_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_bank_config UNIQUE (ledger_id)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_albc_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `acc_ledgers`, `finance_detail`; Referenced by: `acc_ledger_cheque_books`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_banking`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Bank account details (account number, IFSC, SWIFT, UPI) attached to accounting ledgers.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `provide_bank_details` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `account_holder_name` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `bank_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `account_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ifsc_code` | `character varying(11)` | YES | `` | — | Not explicitly documented in source SQL. |
| `swift_code` | `character varying(11)` | YES | `` | — | Not explicitly documented in source SQL. |
| `branch_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `acc_type` | `acc_bank_acc_type_enum` | NO | `'Current'::acc_bank_acc_type_enum` | — | Not explicitly documented in source SQL. |
| `upi_id` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `is_primary` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_banking_pkey`)
- **Foreign Keys:**
  - `fk_alb_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_alb_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_account UNIQUE (finance_id, ledger_id, account_number)`
- **Check Constraints:** None
- **Indexes (3):**
  - `idx_alb_finance_id`: `BTREE` on `(finance_id)`
  - `idx_alb_ledger_id`: `BTREE` on `(ledger_id)`
  - `uk_ledger_primary`: UNIQUE `BTREE` on `(ledger_id)` `WHERE (is_primary = true)`
- **ENUM Usage:** `acc_type` -> [`acc_bank_acc_type_enum`](./enums_documentation.md#acc-bank-acc-type-enum)
- **Related Tables:** References: `acc_ledgers`, `finance_detail`; Referenced by: `acc_ledger_banking_txn_types`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_banking_txn_types`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Supported banking transaction types (ATM, Card, Cheque, ECS, e-Fund Transfer, etc.) per `acc_ledger_banking`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_banking_id` | `uuid` | NO | — | FK -> `acc_ledger_banking(id)` | Not explicitly documented in source SQL. |
| `txn_type` | `acc_bank_txn_type_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_banking_txn_types_pkey`)
- **Foreign Keys:**
  - `fk_albtt_banking`: `(ledger_banking_id)` -> `public.acc_ledger_banking(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_albtt_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_banking_txn_type UNIQUE (ledger_banking_id, txn_type)`
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_albtt_banking_id`: `BTREE` on `(ledger_banking_id)`
  - `idx_albtt_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** `txn_type` -> [`acc_bank_txn_type_enum`](./enums_documentation.md#acc-bank-txn-type-enum)
- **Related Tables:** References: `acc_ledger_banking`, `finance_detail`; Referenced by: `acc_ledger_txn_type_config`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_billwise`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** 1:1 bill-by-bill tracking, credit days, and credit limit settings per ledger.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `bill_wise` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `credit_days` | `smallint` | YES | `30` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `credit_limit` | `numeric(15,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `separate_discount` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`acc_ledger_billwise_pkey`)
- **Foreign Keys:**
  - `fk_albw_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_albw_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_billwise UNIQUE (ledger_id)`
- **Check Constraints:**
  - `CONSTRAINT chk_credit_days CHECK ((credit_days >= 0))`
- **Indexes (2):**
  - `idx_albw_bill_wise`: `BTREE` on `(bill_wise)`
  - `idx_albw_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `acc_ledgers`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_cheque_books`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Cheque book number ranges configured under `acc_ledger_bank_config`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `bank_config_id` | `uuid` | NO | — | FK -> `acc_ledger_bank_config(id)` | Not explicitly documented in source SQL. |
| `book_name` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `from_number` | `character varying(20)` | NO | — | — | Not explicitly documented in source SQL. |
| `to_number` | `character varying(20)` | NO | — | — | Not explicitly documented in source SQL. |
| `cheque_length` | `smallint` | NO | `6` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_cheque_books_pkey`)
- **Foreign Keys:**
  - `fk_alcb_bank_config`: `(bank_config_id)` -> `public.acc_ledger_bank_config(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_alcb_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_alcb_bank_config_id`: `BTREE` on `(bank_config_id)`
  - `idx_alcb_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** None
- **Related Tables:** References: `acc_ledger_bank_config`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_loan_config`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** 1:1 loan interest, penalty, and EMI type metadata linked to a loan accounting ledger.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `interest_pct` | `numeric(5,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `penalty_pct` | `numeric(5,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `emi_type` | `acc_emi_type_enum` | YES | `'EMI'::acc_emi_type_enum` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_loan_config_pkey`)
- **Foreign Keys:**
  - `fk_allc_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_allc_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_allc_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_loan_config UNIQUE (ledger_id)`
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_allc_finance_id`: `BTREE` on `(finance_id)`
  - `idx_allc_loan_id`: `BTREE` on `(loan_id)`
- **ENUM Usage:** `emi_type` -> [`acc_emi_type_enum`](./enums_documentation.md#acc-emi-type-enum)
- **Related Tables:** References: `acc_ledgers`, `finance_detail`, `loans`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_mailing`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** 1:1 party mailing address and contact details for an accounting ledger.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `mailing_name` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `addr_line1` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `addr_line2` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `addr_line3` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `addr_line4` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `city` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `district` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `state` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `country` | `character varying(100)` | YES | `'India'::character varying` | — | Not explicitly documented in source SQL. |
| `pin_code` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `show_mailing_details` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `provide_contact` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `contact_person` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `telephone` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `mobile` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `primary_mobile` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `fax` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `email` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `email_cc` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `website` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_mailing_pkey`)
- **Foreign Keys:**
  - `fk_alm_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_alm_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_mailing UNIQUE (ledger_id)`
- **Check Constraints:** None
- **Indexes (3):**
  - `idx_alm_city`: `BTREE` on `(city)`
  - `idx_alm_finance_id`: `BTREE` on `(finance_id)`
  - `idx_alm_state`: `BTREE` on `(state)`
- **ENUM Usage:** None
- **Related Tables:** References: `acc_ledgers`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_statutory`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** 1:1 MSME/Udyam, e-Invoice, and e-Way bill statutory settings per ledger.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `msme_registered` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `udyam_number` | `character varying(19)` | YES | `` | — | Not explicitly documented in source SQL. |
| `einvoice_applicable` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `default_supply_type` | `acc_default_supply_type_enum` | NO | `'B2B'::acc_default_supply_type_enum` | — | Not explicitly documented in source SQL. |
| `eway_bill_applicable` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `default_transport_mode` | `acc_default_transport_mode_enum` | NO | `'Road'::acc_default_transport_mode_enum` | — | Not explicitly documented in source SQL. |
| `default_distance_km` | `numeric(8,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_statutory_pkey`)
- **Foreign Keys:**
  - `fk_als_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_als_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_statutory UNIQUE (ledger_id)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_als_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** `default_supply_type` -> [`acc_default_supply_type_enum`](./enums_documentation.md#acc-default-supply-type-enum), `default_transport_mode` -> [`acc_default_transport_mode_enum`](./enums_documentation.md#acc-default-transport-mode-enum)
- **Related Tables:** References: `acc_ledgers`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_tax`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** 1:1 party PAN, GSTIN, GST registration type, TAN, and TDS/TCS applicability per ledger.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `pan_number` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `gstin` | `character varying(15)` | YES | `` | — | Not explicitly documented in source SQL. |
| `reg_type` | `acc_gst_reg_type_enum` | NO | `'Unregistered'::acc_gst_reg_type_enum` | — | Not explicitly documented in source SQL. |
| `assessee_other_territory` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `territory` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `tan_number` | `character varying(10)` | YES | `` | — | Not explicitly documented in source SQL. |
| `deductor_category` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `collection_account_no` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `tax_type` | `acc_party_tax_type_enum` | NO | `'None'::acc_party_tax_type_enum` | — | Not explicitly documented in source SQL. |
| `deductee_type` | `acc_deductee_type_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `buyer_type` | `acc_buyer_type_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `tds_applicable` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `tcs_applicable` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_tax_pkey`)
- **Foreign Keys:**
  - `fk_alt_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_alt_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_tax UNIQUE (ledger_id)`
- **Check Constraints:** None
- **Indexes (3):**
  - `idx_alt_finance_id`: `BTREE` on `(finance_id)`
  - `idx_alt_gstin`: `BTREE` on `(gstin)`
  - `idx_alt_pan`: `BTREE` on `(pan_number)`
- **ENUM Usage:** `reg_type` -> [`acc_gst_reg_type_enum`](./enums_documentation.md#acc-gst-reg-type-enum), `tax_type` -> [`acc_party_tax_type_enum`](./enums_documentation.md#acc-party-tax-type-enum), `deductee_type` -> [`acc_deductee_type_enum`](./enums_documentation.md#acc-deductee-type-enum), `buyer_type` -> [`acc_buyer_type_enum`](./enums_documentation.md#acc-buyer-type-enum)
- **Related Tables:** References: `acc_ledgers`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_tax_config`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** 1:1 GST/HSN/SAC/duty rate configuration per tax or revenue/expense ledger.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `gst_applicable` | `acc_gst_applicability_enum` | NO | `'Undefined'::acc_gst_applicability_enum` | — | Not explicitly documented in source SQL. |
| `set_alter_gst_details` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `gst_description` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `applicable_from` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `hsn_sac_code` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `hsn_sac_details` | `acc_hsn_details_mode_enum` | NO | `'As per Company'::acc_hsn_details_mode_enum` | — | Not explicitly documented in source SQL. |
| `source_of_details` | `acc_hsn_source_mode_enum` | NO | `'As per Company'::acc_hsn_source_mode_enum` | — | Not explicitly documented in source SQL. |
| `hsn_description` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `type_of_supply` | `acc_type_of_supply_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `taxability` | `acc_taxability_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `igst_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `cgst_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `sgst_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `cess_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `cess_type` | `acc_cess_type_enum` | NO | `'Valorem'::acc_cess_type_enum` | — | Not explicitly documented in source SQL. |
| `cess_per_unit` | `numeric(10,4)` | YES | `` | — | Not explicitly documented in source SQL. |
| `cess_unit` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `reverse_charge` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `include_in_assessable` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `appropriate_to` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `method_of_appropriation` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `gst_status` | `acc_gst_status_enum` | NO | `'Active'::acc_gst_status_enum` | — | Not explicitly documented in source SQL. |
| `cancelled_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `nature_of_transaction` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `hsn_igst_rate` | `numeric(5,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `duty_tax_type` | `acc_duty_tax_type_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `duty_tax_sub_type` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `duty_percentage` | `numeric(5,2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `calc_based_on` | `acc_duty_calc_based_enum` | NO | `'On Total Sales'::acc_duty_calc_based_enum` | — | Not explicitly documented in source SQL. |
| `used_in_vat_returns` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `method_of_calculation_duty` | `acc_method_calc_duty_enum` | NO | `'On Total Sales'::acc_method_calc_duty_enum` | — | Not explicitly documented in source SQL. |
| `gst_type` | `acc_gst_type_enum` | YES | `'CGST'::acc_gst_type_enum` | — | Not explicitly documented in source SQL. |
| `tax_percentage` | `numeric(5,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `default_tax_ledger_id` | `uuid` | YES | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_tax_config_pkey`)
- **Foreign Keys:**
  - `fk_altc_default_tax_ledger`: `(default_tax_ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_altc_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_altc_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_ledger_tax_config UNIQUE (ledger_id)`
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_altc_finance_id`: `BTREE` on `(finance_id)`
  - `idx_altc_hsn_code`: `BTREE` on `(hsn_sac_code)`
- **ENUM Usage:** `gst_applicable` -> [`acc_gst_applicability_enum`](./enums_documentation.md#acc-gst-applicability-enum), `hsn_sac_details` -> [`acc_hsn_details_mode_enum`](./enums_documentation.md#acc-hsn-details-mode-enum), `source_of_details` -> [`acc_hsn_source_mode_enum`](./enums_documentation.md#acc-hsn-source-mode-enum), `type_of_supply` -> [`acc_type_of_supply_enum`](./enums_documentation.md#acc-type-of-supply-enum), `taxability` -> [`acc_taxability_enum`](./enums_documentation.md#acc-taxability-enum), `cess_type` -> [`acc_cess_type_enum`](./enums_documentation.md#acc-cess-type-enum), `gst_status` -> [`acc_gst_status_enum`](./enums_documentation.md#acc-gst-status-enum), `duty_tax_type` -> [`acc_duty_tax_type_enum`](./enums_documentation.md#acc-duty-tax-type-enum), `calc_based_on` -> [`acc_duty_calc_based_enum`](./enums_documentation.md#acc-duty-calc-based-enum), `method_of_calculation_duty` -> [`acc_method_calc_duty_enum`](./enums_documentation.md#acc-method-calc-duty-enum), `gst_type` -> [`acc_gst_type_enum`](./enums_documentation.md#acc-gst-type-enum)
- **Related Tables:** References: `acc_ledgers`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_ledger_txn_type_config`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** 1:1 instrument-specific default details (card/cheque/ECS/EFT) per `acc_ledger_banking_txn_types`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `txn_type_id` | `uuid` | NO | — | FK -> `acc_ledger_banking_txn_types(id)` | Not explicitly documented in source SQL. |
| `txn_type` | `acc_bank_txn_type_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `atm_id` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `card_type` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `card_number` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `auth_required` | `boolean` | YES | — | — | Not explicitly documented in source SQL. |
| `cheque_no` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `printing_enabled` | `boolean` | YES | — | — | Not explicitly documented in source SQL. |
| `range_from` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `range_to` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `mandate_no` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ref_no` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `eft_account_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `eft_ifsc` | `character varying(11)` | YES | `` | — | Not explicitly documented in source SQL. |
| `ref_format` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `txn_identifier` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `instrument_no` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `issue_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `bank_name` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `branch` | `character varying(150)` | YES | `` | — | Not explicitly documented in source SQL. |
| `narration` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `description` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `reference` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `remarks` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_ledger_txn_type_config_pkey`)
- **Foreign Keys:**
  - `fk_alttc_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_alttc_txn_type`: `(txn_type_id)` -> `public.acc_ledger_banking_txn_types(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT acc_ledger_txn_type_config_txn_type_id_key UNIQUE (txn_type_id)`
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_alttc_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** `txn_type` -> [`acc_bank_txn_type_enum`](./enums_documentation.md#acc-bank-txn-type-enum)
- **Related Tables:** References: `acc_ledger_banking_txn_types`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_voucher_groups`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Optional batch grouping for related accounting vouchers.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `group_name` | `character varying(150)` | NO | — | — | Not explicitly documented in source SQL. |
| `group_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `description` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `status` | `acc_voucher_group_status_enum` | NO | `'Open'::acc_voucher_group_status_enum` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_voucher_groups_pkey`)
- **Foreign Keys:**
  - `fk_avg_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (2):**
  - `idx_avg_date`: `BTREE` on `(group_date)`
  - `idx_avg_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** `status` -> [`acc_voucher_group_status_enum`](./enums_documentation.md#acc-voucher-group-status-enum)
- **Related Tables:** References: `finance_detail`; Referenced by: `acc_vouchers`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_voucher_types`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Per-finance voucher type definitions (Receipt, Payment, Contra, Journal, LoanDisbursement, LoanRepayment, etc.) and numbering config.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `type_code` | `character varying(30)` | NO | — | — | Not explicitly documented in source SQL. |
| `type_name` | `character varying(100)` | NO | — | — | Not explicitly documented in source SQL. |
| `class` | `acc_voucher_class_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `prefix` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `numbering_mode` | `acc_numbering_mode_enum` | NO | `'Auto'::acc_numbering_mode_enum` | — | Not explicitly documented in source SQL. |
| `last_number` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `affects_stock` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_system` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `notes` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `padding_digits` | `smallint` | NO | `4` | — | Not explicitly documented in source SQL. |
| `include_fy` | `boolean` | NO | `true` | — | Not explicitly documented in source SQL. |
| `last_fy` | `character varying(15)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`acc_voucher_types_pkey`)
- **Foreign Keys:**
  - `fk_avt_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_type_code_finance UNIQUE (finance_id, type_code)`
- **Check Constraints:**
  - `CONSTRAINT chk_avt_padding_digits CHECK (((padding_digits >= 1) AND (padding_digits <= 10)))`
- **Indexes (2):**
  - `idx_avt_class`: `BTREE` on `(class)`
  - `idx_avt_finance_id`: `BTREE` on `(finance_id)`
- **ENUM Usage:** `class` -> [`acc_voucher_class_enum`](./enums_documentation.md#acc-voucher-class-enum), `numbering_mode` -> [`acc_numbering_mode_enum`](./enums_documentation.md#acc-numbering-mode-enum)
- **Related Tables:** References: `finance_detail`; Referenced by: `acc_voucher_type_fy_counters`, `acc_vouchers`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_voucher_type_fy_counters`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Financial-year-scoped sequential voucher numbering counters per `(finance_id, voucher_type_id, financial_year)`.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `voucher_type_id` | `uuid` | NO | — | PK; FK -> `acc_voucher_types(id)` | Not explicitly documented in source SQL. |
| `financial_year` | `character(9)` | NO | — | PK | Not explicitly documented in source SQL. |
| `last_number` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(finance_id, voucher_type_id, financial_year)` (`acc_voucher_type_fy_counters_pkey`)
- **Foreign Keys:**
  - `fk_avtfc_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_avtfc_voucher_type`: `(voucher_type_id)` -> `public.acc_voucher_types(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_avtfc_last_number_nonneg CHECK ((last_number >= 0))`
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** References: `acc_voucher_types`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_vouchers`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Double-entry accounting voucher headers linked to customers, loans, payments, vehicles, and vehicle expenses, with generated `base_amount`.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `voucher_number` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `voucher_type_id` | `uuid` | NO | — | FK -> `acc_voucher_types(id)` | Not explicitly documented in source SQL. |
| `voucher_group_id` | `uuid` | YES | — | FK -> `acc_voucher_groups(id)` | Not explicitly documented in source SQL. |
| `voucher_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `financial_year` | `character(9)` | NO | — | — | Not explicitly documented in source SQL. |
| `narration` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `total_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `customer_id` | `uuid` | YES | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `vehicle_id` | `uuid` | YES | — | FK -> `vehicle_detail(id)` | Vehicle inventory identifier referencing `vehicle_detail.id`. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `payment_id` | `uuid` | YES | — | FK -> `payments(id)` | Not explicitly documented in source SQL. |
| `vehicle_expense_id` | `uuid` | YES | — | FK -> `vehicle_expenses(id)` | Not explicitly documented in source SQL. |
| `payment_mode` | `acc_payment_mode_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `cheque_number` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `cheque_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `bank_ref` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `status` | `acc_voucher_status_enum` | NO | `'Draft'::acc_voucher_status_enum` | — | Not explicitly documented in source SQL. |
| `is_reconciled` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `reconciled_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `reconciled_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `gst_applicable` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `gst_number` | `character varying(50)` | YES | `` | — | Not explicitly documented in source SQL. |
| `cancelled_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `cancelled_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `cancel_reason` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `currency_code` | `character(3)` | NO | `'INR'::bpchar` | — | Not explicitly documented in source SQL. |
| `exchange_rate` | `numeric(18,6)` | NO | `1.000000` | — | Not explicitly documented in source SQL. |
| `base_amount` | `numeric(15,2)` | YES | *Generated* | GENERATED ALWAYS AS (round((total_amount * exchange_rate), 2)) STORED | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `updated_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_vouchers_pkey`)
- **Foreign Keys:**
  - `fk_av_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_av_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_av_group`: `(voucher_group_id)` -> `public.acc_voucher_groups(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_av_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_av_payment`: `(payment_id)` -> `public.payments(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_av_type`: `(voucher_type_id)` -> `public.acc_voucher_types(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_av_vehicle`: `(vehicle_id)` -> `public.vehicle_detail(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_av_vehicle_expense`: `(vehicle_expense_id)` -> `public.vehicle_expenses(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_voucher_number_finance UNIQUE (finance_id, voucher_number)`
- **Check Constraints:** None
- **Indexes (10):**
  - `idx_av_customer_id`: `BTREE` on `(customer_id)`
  - `idx_av_finance_id`: `BTREE` on `(finance_id)`
  - `idx_av_financial_year`: `BTREE` on `(financial_year)`
  - `idx_av_status`: `BTREE` on `(status)`
  - `idx_av_vehicle_id`: `BTREE` on `(vehicle_id)`
  - `idx_av_voucher_date`: `BTREE` on `(voucher_date)`
  - `ux_acc_vouchers_fin_vno_lower`: UNIQUE `BTREE` on `(finance_id, lower(btrim((voucher_number)::text)))`
  - `idx_av_fin_status_date_created_desc`: `BTREE` on `(finance_id, voucher_date DESC, created_at DESC, id DESC)` `WHERE status IN ('Posted'::public.acc_voucher_status_enum, 'Cancelled'::public.acc_voucher_status_enum)`
  - `idx_av_fin_type_fy`: `BTREE` on `(finance_id, voucher_type_id, financial_year)`
  - `idx_av_voucher_no_trgm`: `GIN` on `(voucher_number gin_trgm_ops)`
- **ENUM Usage:** `payment_mode` -> [`acc_payment_mode_enum`](./enums_documentation.md#acc-payment-mode-enum), `status` -> [`acc_voucher_status_enum`](./enums_documentation.md#acc-voucher-status-enum)
- **Related Tables:** References: `acc_voucher_groups`, `acc_voucher_types`, `customers`, `finance_detail`, `loans`, `payments`, `vehicle_detail`, `vehicle_expenses`; Referenced by: `acc_bill_references`, `acc_voucher_entries`, `bad_debt_records`, `binding_loan_ledgers`, `binding_loan_receipts`, `deposit_ledgers`, `deposit_receipts`, `hl_charge_batches`, `loan_charge_invoices`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_enforce_senthur_tenant_guard()`, `fn_trg_update_ledger_balance_after_insert()`, `fn_trg_voucher_entry_balance_check()`

### `acc_bill_references`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Bill-wise outstanding receivable/payable references tied to ledgers and vouchers.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | FK -> `acc_vouchers(id)` | Not explicitly documented in source SQL. |
| `bill_number` | `character varying(80)` | NO | — | — | Not explicitly documented in source SQL. |
| `bill_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `bill_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `pending_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `due_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `is_settled` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `is_opening_balance` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `settled_at` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `ref_type` | `acc_bill_ref_type_enum` | YES | `'New Ref'::acc_bill_ref_type_enum` | — | Not explicitly documented in source SQL. |
| `narration` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`acc_bill_references_pkey`)
- **Foreign Keys:**
  - `fk_abr_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_abr_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_abr_voucher`: `(voucher_id)` -> `public.acc_vouchers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uk_bill_ledger_number UNIQUE (finance_id, ledger_id, bill_number)`
- **Check Constraints:** None
- **Indexes (5):**
  - `idx_abr_bill_date`: `BTREE` on `(bill_date)`
  - `idx_abr_finance_id`: `BTREE` on `(finance_id)`
  - `idx_abr_is_settled`: `BTREE` on `(is_settled)`
  - `idx_abr_ledger_id`: `BTREE` on `(ledger_id)`
  - `idx_abr_voucher_id`: `BTREE` on `(voucher_id)`
- **ENUM Usage:** `ref_type` -> [`acc_bill_ref_type_enum`](./enums_documentation.md#acc-bill-ref-type-enum)
- **Related Tables:** References: `acc_ledgers`, `acc_vouchers`, `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** None

### `acc_voucher_entries`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Individual Debit/Credit line items of `acc_vouchers`, guarded by balance-check and ledger-balance-sync triggers.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `voucher_id` | `uuid` | NO | — | FK -> `acc_vouchers(id)` | Not explicitly documented in source SQL. |
| `ledger_id` | `uuid` | NO | — | FK -> `acc_ledgers(id)` | Not explicitly documented in source SQL. |
| `entry_type` | `acc_entry_type_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `amount` | `numeric(15,2)` | NO | — | — | Not explicitly documented in source SQL. |
| `narration` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `tax_type` | `acc_tax_type_enum` | YES | `'None'::acc_tax_type_enum` | — | Not explicitly documented in source SQL. |
| `tax_rate` | `numeric(5,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `tax_amount` | `numeric(15,2)` | YES | `0.00` | — | Not explicitly documented in source SQL. |
| `sort_order` | `smallint` | YES | `0` | — | Not explicitly documented in source SQL. |
| `created_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`acc_voucher_entries_pkey`)
- **Foreign Keys:**
  - `fk_ave_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ave_ledger`: `(ledger_id)` -> `public.acc_ledgers(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_ave_voucher`: `(voucher_id)` -> `public.acc_vouchers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (6):**
  - `idx_ave_entry_type`: `BTREE` on `(entry_type)`
  - `idx_ave_finance_id`: `BTREE` on `(finance_id)`
  - `idx_ave_ledger_id`: `BTREE` on `(ledger_id)`
  - `idx_ave_voucher_id`: `BTREE` on `(voucher_id)`
  - `idx_ave_fin_ledger_voucher`: `BTREE` on `(finance_id, ledger_id, voucher_id)`
  - `idx_ave_voucher_sort`: `BTREE` on `(voucher_id, sort_order ASC)`
- **ENUM Usage:** `entry_type` -> [`acc_entry_type_enum`](./enums_documentation.md#acc-entry-type-enum), `tax_type` -> [`acc_tax_type_enum`](./enums_documentation.md#acc-tax-type-enum)
- **Related Tables:** References: `acc_ledgers`, `acc_vouchers`, `finance_detail`
- **Triggers (2):**
  - `trg_update_ledger_balance_after_insert` (AFTER INSERT FOR EACH ROW) -> `fn_trg_update_ledger_balance_after_insert()`
  - `trg_voucher_entry_balance_check` (AFTER INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_voucher_entry_balance_check()`
- **Referenced by Functions:** `fn_trg_voucher_entry_balance_check()`
- **Determinable Business Rules:**
  - Trigger `trg_voucher_entry_balance_check` rejects Posted vouchers where `ABS(SUM(Dr) - SUM(Cr)) > 0.01`; `trg_update_ledger_balance_after_insert` auto-updates `acc_ledger_balances`.

### `gst_document_counters`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Atomic per-financial-year sequential counters for GST `tax_invoice`, `bill_of_supply`, and `credit_note` documents.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `financial_year` | `character varying(12)` | NO | — | PK | Not explicitly documented in source SQL. |
| `doc_type` | `character varying(30)` | NO | — | PK | Not explicitly documented in source SQL. |
| `last_number` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(finance_id, financial_year, doc_type)` (`pk_gst_document_counters`)
- **Foreign Keys:**
  - `fk_gdc_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_gdc_doc_type CHECK (((doc_type)::text = ANY ((ARRAY['tax_invoice'::character varying, 'bill_of_supply'::character varying, 'credit_note'::character varying])::text[])))`
  - `CONSTRAINT chk_gdc_fy_fmt CHECK (((financial_year)::text ~ '^[0-9]{4}-[0-9]{2,4}$'::text))`
  - `CONSTRAINT chk_gdc_last_number CHECK ((last_number >= 0))`
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** `fn_next_gst_doc_number()`

### `loan_charge_invoices`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** GST Tax Invoices (taxable loan fees), Bills of Supply (exempt interest/EMI), and Credit Notes linked to loans, payments, and vouchers.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | YES | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `payment_id` | `uuid` | YES | — | FK -> `payments(id)` | Not explicitly documented in source SQL. |
| `doc_type` | `character varying(20)` | NO | — | — | Not explicitly documented in source SQL. |
| `invoice_number` | `character varying(50)` | NO | — | — | Not explicitly documented in source SQL. |
| `financial_year` | `character varying(12)` | NO | — | — | Not explicitly documented in source SQL. |
| `invoice_date` | `date` | NO | — | — | Not explicitly documented in source SQL. |
| `supply_type` | `character varying(20)` | NO | `'intra_state'::character varying` | — | Not explicitly documented in source SQL. |
| `pricing_mode` | `character varying(15)` | NO | `'exclusive'::character varying` | — | Not explicitly documented in source SQL. |
| `place_of_supply_state_code` | `character(2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `supplier_gstin` | `character varying(15)` | YES | `` | — | Not explicitly documented in source SQL. |
| `supplier_state_code` | `character(2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `customer_name` | `character varying(255)` | YES | `` | — | Not explicitly documented in source SQL. |
| `customer_gstin` | `character varying(15)` | YES | `` | — | Not explicitly documented in source SQL. |
| `customer_state_code` | `character(2)` | YES | `` | — | Not explicitly documented in source SQL. |
| `customer_address` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `sac_code` | `character varying(10)` | NO | `'997113'::character varying` | — | Not explicitly documented in source SQL. |
| `taxable_value` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `exempt_value` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `non_gst_value` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `cgst_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `cgst_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `sgst_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `sgst_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `igst_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `igst_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `total_tax_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `grand_total` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `payment_mode` | `character varying(30)` | YES | `'cash'::character varying` | — | Not explicitly documented in source SQL. |
| `voucher_id` | `uuid` | YES | — | FK -> `acc_vouchers(id)` | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'issued'::character varying` | — | Not explicitly documented in source SQL. |
| `original_invoice_id` | `uuid` | YES | — | FK -> `loan_charge_invoices(id)` | Not explicitly documented in source SQL. |
| `credit_note_id` | `uuid` | YES | — | FK -> `loan_charge_invoices(id)` | Not explicitly documented in source SQL. |
| `cancel_reason` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `cancelled_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `cancelled_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`loan_charge_invoices_pkey`)
- **Foreign Keys:**
  - `fk_lci_cancelled_by`: `(cancelled_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_lci_created_by`: `(created_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_lci_credit_note`: `(credit_note_id)` -> `public.loan_charge_invoices(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_lci_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_lci_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_lci_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_lci_original_invoice`: `(original_invoice_id)` -> `public.loan_charge_invoices(id)` (`ON DELETE RESTRICT`, `ON UPDATE NO ACTION`)
  - `fk_lci_payment`: `(payment_id)` -> `public.payments(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_lci_voucher`: `(voucher_id)` -> `public.acc_vouchers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_lci_finance_invoice_number UNIQUE (finance_id, invoice_number)`
- **Check Constraints:**
  - `CONSTRAINT chk_lci_amounts_nonneg CHECK (((taxable_value >= 0.00) AND (exempt_value >= 0.00) AND (non_gst_value >= 0.00) AND (cgst_rate >= 0.00) AND (cgst_amount >= 0.00) AND (sgst_rate >= 0.00) AND (sgst_amount >= 0.00) AND (igst_rate >= 0.00) AND (igst_amount >= 0.00) AND (total_tax_amount >= 0.00) AND (grand_total >= 0.00)))`
  - `CONSTRAINT chk_lci_bos_zero_tax CHECK ((((doc_type)::text <> 'bill_of_supply'::text) OR ((taxable_value = 0.00) AND (cgst_amount = 0.00) AND (sgst_amount = 0.00) AND (igst_amount = 0.00) AND (total_tax_amount = 0.00))))`
  - `CONSTRAINT chk_lci_credit_note_link CHECK ((((doc_type)::text <> 'credit_note'::text) OR (original_invoice_id IS NOT NULL)))`
  - `CONSTRAINT chk_lci_doc_type CHECK (((doc_type)::text = ANY ((ARRAY['tax_invoice'::character varying, 'bill_of_supply'::character varying, 'credit_note'::character varying])::text[])))`
  - `CONSTRAINT chk_lci_grand_total CHECK ((round((((taxable_value + exempt_value) + non_gst_value) + total_tax_amount), 2) = round(grand_total, 2)))`
  - `CONSTRAINT chk_lci_pricing_mode CHECK (((pricing_mode)::text = ANY ((ARRAY['exclusive'::character varying, 'inclusive'::character varying])::text[])))`
  - `CONSTRAINT chk_lci_status CHECK (((status)::text = ANY ((ARRAY['issued'::character varying, 'cancelled'::character varying])::text[])))`
  - `CONSTRAINT chk_lci_supply_type CHECK (((supply_type)::text = ANY ((ARRAY['intra_state'::character varying, 'inter_state'::character varying, 'exempt'::character varying])::text[])))`
  - `CONSTRAINT chk_lci_tax_sum CHECK ((round(((cgst_amount + sgst_amount) + igst_amount), 2) = round(total_tax_amount, 2)))`
- **Indexes (5):**
  - `idx_lci_finance_customer`: `BTREE` on `(finance_id, customer_id)` `WHERE (customer_id IS NOT NULL)`
  - `idx_lci_finance_date`: `BTREE` on `(finance_id, invoice_date DESC)`
  - `idx_lci_finance_loan`: `BTREE` on `(finance_id, loan_id)` `WHERE (loan_id IS NOT NULL)`
  - `idx_lci_finance_payment`: `BTREE` on `(finance_id, payment_id)` `WHERE (payment_id IS NOT NULL)`
  - `idx_lci_finance_type_status_date`: `BTREE` on `(finance_id, doc_type, status, invoice_date)`
- **ENUM Usage:** None
- **Related Tables:** References: `acc_vouchers`, `customers`, `finance_detail`, `loan_charge_invoices`, `loans`, `payments`, `users`; Referenced by: `loan_charge_invoice_items`, `loan_charge_invoices`, `loans`, `payments`
- **Triggers:** None
- **Referenced by Functions:** None
- **Determinable Business Rules:**
  - Check constraints enforce zero GST on `bill_of_supply`, mandatory `original_invoice_id` on `credit_note`, and exact arithmetic equality on tax sums and `grand_total`.

### `loan_charge_invoice_items`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Functional Module:** Double-Entry Accounting & GST Invoicing
- **Purpose:** Tax-bucketed line items (`taxable_fee`, `exempt_interest`, `non_gst_principal`, `non_gst_reimbursement`) for `loan_charge_invoices`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `invoice_id` | `uuid` | NO | — | FK -> `loan_charge_invoices(id)` | Not explicitly documented in source SQL. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `sort_order` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `charge_head` | `character varying(40)` | NO | — | — | Not explicitly documented in source SQL. |
| `tax_bucket` | `character varying(30)` | NO | `'taxable_fee'::character varying` | — | Not explicitly documented in source SQL. |
| `description` | `character varying(255)` | NO | — | — | Not explicitly documented in source SQL. |
| `sac_code` | `character varying(10)` | NO | `'997113'::character varying` | — | Not explicitly documented in source SQL. |
| `taxable_value` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `gst_rate` | `numeric(5,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `cgst_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `sgst_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `igst_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `line_total` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`loan_charge_invoice_items_pkey`)
- **Foreign Keys:**
  - `fk_lcii_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_lcii_invoice`: `(invoice_id)` -> `public.loan_charge_invoices(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_lcii_amounts_nonneg CHECK (((taxable_value >= 0.00) AND (gst_rate >= 0.00) AND (cgst_amount >= 0.00) AND (sgst_amount >= 0.00) AND (igst_amount >= 0.00) AND (line_total >= 0.00)))`
  - `CONSTRAINT chk_lcii_line_total CHECK ((round((((taxable_value + cgst_amount) + sgst_amount) + igst_amount), 2) = round(line_total, 2)))`
  - `CONSTRAINT chk_lcii_only_taxable_fees_carry_gst CHECK ((((tax_bucket)::text = 'taxable_fee'::text) OR ((gst_rate = 0.00) AND (cgst_amount = 0.00) AND (sgst_amount = 0.00) AND (igst_amount = 0.00))))`
  - `CONSTRAINT chk_lcii_tax_bucket CHECK (((tax_bucket)::text = ANY ((ARRAY['taxable_fee'::character varying, 'exempt_interest'::character varying, 'non_gst_principal'::character varying, 'non_gst_reimbursement'::character varying])::text[])))`
- **Indexes (2):**
  - `idx_lcii_finance_sac_head`: `BTREE` on `(finance_id, tax_bucket, sac_code, charge_head)`
  - `idx_lcii_invoice`: `BTREE` on `(invoice_id, sort_order)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `loan_charge_invoices`
- **Triggers:** None
- **Referenced by Functions:** None

## Part 3: AI Assistant & Voice AI Tables (`AutoFinex_ai_voice_schema.sql` — 17 Base/Parent Tables + 2 Default Partitions)

### `ai_call_queue_batches`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Batch dispatch headers for queued outbound AI telecalling campaigns per finance company.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `created_by_user_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `status` | `character varying(24)` | NO | `'pending'::character varying` | — | Not explicitly documented in source SQL. |
| `max_concurrency` | `integer` | NO | `1` | — | Not explicitly documented in source SQL. |
| `total_items` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `completed_items` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `failed_items` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `cancelled_items` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `idempotency_key` | `character varying(120)` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `now()` | — | Record creation timestamp. |
| `started_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `completed_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `updated_at` | `timestamp with time zone` | NO | `now()` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`ai_call_queue_batches_pkey`)
- **Foreign Keys:**
  - `ai_call_queue_batches_finance_id_fkey`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_acqb_tenant_idempotency UNIQUE (finance_id, idempotency_key)`
- **Check Constraints:**
  - `CONSTRAINT ai_call_queue_batches_max_concurrency_check CHECK (((max_concurrency >= 1) AND (max_concurrency <= 5)))`
  - `CONSTRAINT ai_call_queue_batches_status_check CHECK (((status)::text = ANY ((ARRAY['pending'::character varying, 'processing'::character varying, 'completed'::character varying, 'cancelled'::character varying, 'partial_failed'::character varying])::text[])))`
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`; Referenced by: `ai_call_queue_items`
- **Triggers:** None
- **Referenced by Functions:** None

### `ai_conversations`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** AI Assistant and voice-call conversation threads supporting Customer App (`channel = 'mobile_app'`), staff chat, and voice calls.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | YES | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_account_id` | `uuid` | YES | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `customer_id` | `uuid` | YES | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `user_id` | `uuid` | YES | — | FK -> `users(id)` | Staff/agent user identifier referencing `users.id`. |
| `channel` | `character varying(30)` | NO | `'mobile_app'::character varying` | — | Interaction channel (defaults to `'mobile_app'`; `'voice_call'` auto-created by `trg_voice_call_log_before_insert`). |
| `title` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `sentiment` | `ai_sentiment_enum` | NO | `'neutral'::ai_sentiment_enum` | — | Detected conversation sentiment (`ai_sentiment_enum`). |
| `status` | `ai_conversation_status_enum` | NO | `'active'::ai_conversation_status_enum` | — | Conversation resolution state (`ai_conversation_status_enum`). |
| `risk_score` | `integer` | YES | `0` | — | Risk score (`0`–`100`) captured on the conversation. |
| `complaint_category` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `tags` | `text[]` | YES | `'{}'::text[]` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`ai_conversations_pkey`)
- **Foreign Keys:**
  - `fk_aic_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_aic_customer_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_aic_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_aic_user`: `(user_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT ai_conversations_risk_score_check CHECK (((risk_score >= 0) AND (risk_score <= 100)))`
- **Indexes (3):**
  - `idx_aic_account`: `BTREE` on `(customer_account_id)`
  - `idx_aic_customer`: `BTREE` on `(customer_id)`
  - `idx_aic_finance_sentiment`: `BTREE` on `(finance_id, sentiment, created_at DESC)`
- **ENUM Usage:** `sentiment` -> [`ai_sentiment_enum`](./enums_documentation.md#ai-sentiment-enum), `status` -> [`ai_conversation_status_enum`](./enums_documentation.md#ai-conversation-status-enum)
- **Related Tables:** References: `customer_accounts`, `customers`, `finance_detail`, `users`; Referenced by: `ai_customer_memory`, `ai_messages`, `ai_telecalling_call_logs`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_voice_call_log_before_insert()`

### `ai_customer_memory`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Atomic long-term memory facts (preferences, complaints, financial facts, risk indicators) linked to `customer_id` and/or `customer_account_id`.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `customer_id` | `uuid` | YES | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `customer_account_id` | `uuid` | YES | — | FK -> `customer_accounts(id)` | Global Customer Mobile App account identifier referencing `customer_accounts.id`. |
| `memory_category` | `ai_memory_category_enum` | NO | — | — | Fact classification (`ai_memory_category_enum`). |
| `memory_key` | `character varying(100)` | YES | `` | — | Short structured attribute key. |
| `memory_value` | `text` | NO | — | — | Stored memory fact text. |
| `confidence_score` | `numeric(4,3)` | NO | `1.000` | — | Extraction confidence score (`0.000`–`1.000`). |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `source_conversation_id` | `uuid` | YES | — | FK -> `ai_conversations(id)` | Originating conversation in `ai_conversations.id`. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`ai_customer_memory_pkey`)
- **Foreign Keys:**
  - `fk_acm_account`: `(customer_account_id)` -> `public.customer_accounts(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_acm_conversation`: `(source_conversation_id)` -> `public.ai_conversations(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_acm_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT ai_customer_memory_confidence_score_check CHECK (((confidence_score >= (0)::numeric) AND (confidence_score <= (1)::numeric)))`
  - `CONSTRAINT chk_memory_target CHECK (((customer_id IS NOT NULL) OR (customer_account_id IS NOT NULL)))`
- **Indexes (2):**
  - `idx_acm_account_category`: `BTREE` on `(customer_account_id, memory_category)`
  - `idx_acm_cust_category`: `BTREE` on `(customer_id, memory_category)`
- **ENUM Usage:** `memory_category` -> [`ai_memory_category_enum`](./enums_documentation.md#ai-memory-category-enum)
- **Related Tables:** References: `ai_conversations`, `customer_accounts`, `customers`
- **Triggers:** None
- **Referenced by Functions:** `fn_get_precall_memory_bundle()`

### `ai_messages`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Individual messages/turns inside `ai_conversations` with sender role, structured JSONB payload, sentiment, and token count.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `conversation_id` | `uuid` | NO | — | FK -> `ai_conversations(id)` | Parent conversation referencing `ai_conversations.id`. |
| `sender_type` | `ai_sender_type_enum` | NO | — | — | Message author (`'ai'`, `'customer'`, `'staff'`, `'system'`). |
| `message_text` | `text` | NO | — | — | Message body text. |
| `payload` | `jsonb` | YES | — | — | Optional structured JSONB metadata (tool results, cards, call timestamps). |
| `sentiment` | `ai_sentiment_enum` | YES | — | — | Not explicitly documented in source SQL. |
| `tokens_used` | `integer` | YES | `0` | — | LLM tokens consumed by this turn. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |

- **Primary Key:** `(id)` (`ai_messages_pkey`)
- **Foreign Keys:**
  - `fk_aim_conversation`: `(conversation_id)` -> `public.ai_conversations(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:** None
- **Indexes (1):**
  - `idx_aim_conv_created`: `BTREE` on `(conversation_id, created_at)`
- **ENUM Usage:** `sender_type` -> [`ai_sender_type_enum`](./enums_documentation.md#ai-sender-type-enum), `sentiment` -> [`ai_sentiment_enum`](./enums_documentation.md#ai-sentiment-enum)
- **Related Tables:** References: `ai_conversations`
- **Triggers:** None
- **Referenced by Functions:** `fn_trg_voice_call_log_after_insert()`

### `ai_settings`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Per-finance AI Assistant and Voice Telecalling JSONB configuration (`company_rules`, `voice_config`, `collection_policy`, `chatbot_voice_config`).
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `company_rules` | `jsonb` | NO | `'{"leaveDate": null, "leaveReason": null, "notificationsEnabled": true}'::jsonb` | — | Not explicitly documented in source SQL. |
| `system_instructions` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `behavior_flags` | `jsonb` | NO | `'{"autoReply": true, "paymentReminder": true, "escalationAlerts": true, "followUpReminder": true}'::jsonb` | — | Not explicitly documented in source SQL. |
| `escalation_policy` | `jsonb` | NO | `'{"autoFollowUp": true, "negativeAction": "notify_admin", "noResponseHours": 24}'::jsonb` | — | Not explicitly documented in source SQL. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `updated_by` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `voice_config` | `jsonb` | NO | `'{"enabled": true, "timezone": "Asia/Kolkata", "biometrics_mode": "off", "max_daily_calls": 100, "default_language": "ta-IN", "allow_part_payment": true, "calling_window_end": "19:30", "max_ptp_days_ahead": 10, "memory_token_budget": 450, "supported_languages": ["ta-IN", "en-IN"], "whatsapp_qr_enabled": true, "calling_window_start": "09:00", "max_attempts_per_day": 2, "max_concurrent_calls": 3, "min_part_payment_pct": 25.0, "min_retry_gap_minutes": 180, "memory_recent_calls_limit": 5}'::jsonb` | — | Not explicitly documented in source SQL. |
| `config_version` | `bigint` | NO | `1` | — | Not explicitly documented in source SQL. |
| `collection_policy` | `jsonb` | NO | `'{"policy_version": 1, "allow_extension": true, "escalation_action": "assign_agent_callback", "escalation_enabled": true, "allow_partial_payment": true, "maximum_extension_days": 7, "overdue_threshold_days": 30, "immediate_payment_required": true, "minimum_partial_payment_pct": 25.0, "minimum_partial_payment_amount": 0, "repossession_eligibility_policy": {"min_overdue_days": 60, "approved_notice_text_en": "", "approved_notice_text_ta": "", "require_verified_notice": true, "communication_authorized": false}, "require_at_least_one_emi_on_partial": true}'::jsonb` | — | Not explicitly documented in source SQL. |
| `chatbot_voice_config` | `jsonb` | NO | `'{"language_code": "ta-IN", "voice_id": "priya", "tts_pace": 1.0, "tts_enabled": true}'::jsonb` | — | Not explicitly documented in source SQL. |
| `leads_last_refreshed_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`ai_settings_pkey`)
- **Foreign Keys:**
  - `fk_ais_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_ais_updated_by`: `(updated_by)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT ai_settings_finance_id_key UNIQUE (finance_id)`
- **Check Constraints:** None
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `users`
- **Triggers:** None
- **Referenced by Functions:** `fn_check_voice_call_eligibility()`, `fn_claim_due_voice_leads()`, `fn_get_precall_memory_bundle()`

### `ai_telecalling_leads`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Materialized overdue borrower calling queue per `(finance_id, customer_id)` kept synchronized by database reconciliation triggers.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `days_overdue` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `call_status` | `lead_call_status_enum` | NO | `'uncalled'::lead_call_status_enum` | — | Not explicitly documented in source SQL. |
| `last_call_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `last_call_duration` | `character varying(30)` | YES | `` | — | Not explicitly documented in source SQL. |
| `duration_seconds` | `integer` | YES | `0` | — | Not explicitly documented in source SQL. |
| `call_outcome_note` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `scheduled_time` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `schedule_preset` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `assigned_agent_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `ptp_id` | `uuid` | YES | — | FK -> `promise_to_pay(id)` | Not explicitly documented in source SQL. |
| `notes` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `phone_e164` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `installment_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `overdue_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `total_balance_amount` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `pending_emi_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `earliest_unpaid_due_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `next_due_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `attempt_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `daily_attempt_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `daily_attempt_date` | `date` | YES | — | — | Not explicitly documented in source SQL. |
| `priority` | `smallint` | NO | `5` | — | Not explicitly documented in source SQL. |
| `callback_requested` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `locked_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `lock_expires_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `is_suppressed` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `suppression_reason` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`ai_telecalling_leads_pkey`)
- **Foreign Keys:**
  - `ai_telecalling_leads_loan_id_fkey`: `(loan_id)` -> `public.loans(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_atl_agent`: `(assigned_agent_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_atl_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_atl_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_atl_ptp`: `(ptp_id)` -> `public.promise_to_pay(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT ai_telecalling_leads_priority_check CHECK (((priority >= 1) AND (priority <= 10)))`
- **Indexes (5):**
  - `idx_atl_customer`: `BTREE` on `(customer_id)`
  - `idx_atl_dispatch_queue`: `BTREE` on `(priority DESC, COALESCE(scheduled_time, created_at))` `WHERE ((call_status = ANY (ARRAY['uncalled'::lead_call_status_enum, 'scheduled'::lead_call_status_enum, 'not_responded'::lead_call_status_enum, 'failed'::lead_call_status_enum])) AND (is_suppressed = false) AND (overdue_amount > (0)::numeric))`
  - `idx_atl_finance_status`: `BTREE` on `(finance_id, call_status)`
  - `idx_atl_scheduled`: `BTREE` on `(scheduled_time)`
  - `ux_atl_finance_customer`: UNIQUE `BTREE` on `(finance_id, customer_id)`
- **ENUM Usage:** `call_status` -> [`lead_call_status_enum`](./enums_documentation.md#lead-call-status-enum)
- **Related Tables:** References: `customers`, `finance_detail`, `loans`, `promise_to_pay`, `users`; Referenced by: `ai_telecalling_call_logs`
- **Triggers:** None
- **Referenced by Functions:** `fn_check_voice_call_eligibility()`, `fn_claim_due_voice_leads()`, `fn_complete_voice_call()`, `fn_reconcile_customer_voice_state()`, `fn_record_telecall_outcome()`, `fn_refresh_daily_overdue_leads()`, `fn_trg_voice_ptp_after_status()`, `fn_trg_voice_suppression_sync()`

### `ai_telecalling_call_logs`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Detailed AI and agent telecalling logs storing lifecycle state, transcripts, S3 recording keys, latency/token/STT/TTS telemetry, and disposition.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `lead_id` | `uuid` | NO | — | FK -> `ai_telecalling_leads(id)` | Not explicitly documented in source SQL. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `call_status` | `lead_call_status_enum` | NO | — | — | Not explicitly documented in source SQL. |
| `call_duration_seconds` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `started_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Not explicitly documented in source SQL. |
| `ended_at` | `timestamp without time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `transcript` | `jsonb` | YES | `'[]'::jsonb` | — | Not explicitly documented in source SQL. |
| `call_outcome_note` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `disposition` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `audio_recording_url` | `character varying(500)` | YES | `` | — | Not explicitly documented in source SQL. |
| `caller_type` | `character varying(30)` | NO | `'ai_bot'::character varying` | — | Not explicitly documented in source SQL. |
| `called_by_user_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `created_at` | `timestamp without time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `conversation_id` | `uuid` | YES | — | FK -> `ai_conversations(id)` | Not explicitly documented in source SQL. |
| `provider_call_id` | `character varying(120)` | YES | `` | — | Not explicitly documented in source SQL. |
| `phone_e164` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `language_used` | `character varying(16)` | NO | `'ta-IN'::character varying` | — | Not explicitly documented in source SQL. |
| `sentiment` | `ai_sentiment_enum` | NO | `'neutral'::ai_sentiment_enum` | — | Not explicitly documented in source SQL. |
| `identity_verified` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `due_amount_at_call` | `numeric(15,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `memory_tokens` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `prompt_tokens` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `completion_tokens` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `greeting_latency_ms` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `turn_latency_p50_ms` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `barge_in_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `config_version` | `bigint` | YES | — | — | Not explicitly documented in source SQL. |
| `policy_version` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `callback_id` | `uuid` | YES | — | — | Not explicitly documented in source SQL. |
| `owning_worker_id` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `call_lifecycle_status` | `character varying(24)` | NO | `'initiated'::character varying` | — | Not explicitly documented in source SQL. |
| `answered` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `customer_spoke` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `recording_s3_key` | `character varying(512)` | YES | `` | — | Not explicitly documented in source SQL. |
| `recording_status` | `character varying(24)` | NO | `'not_recorded'::character varying` | — | Not explicitly documented in source SQL. |
| `recording_duration_seconds` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `recording_size_bytes` | `bigint` | YES | — | — | Not explicitly documented in source SQL. |
| `error_detail` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `idempotency_key` | `character varying(120)` | YES | `` | — | Not explicitly documented in source SQL. |
| `total_tokens` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `tts_characters` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `stt_seconds` | `numeric(10,2)` | NO | `0.00` | — | Not explicitly documented in source SQL. |
| `llm_model` | `character varying(80)` | YES | `` | — | Not explicitly documented in source SQL. |
| `tts_model` | `character varying(80)` | YES | `` | — | Not explicitly documented in source SQL. |
| `stt_model` | `character varying(80)` | YES | `` | — | Not explicitly documented in source SQL. |
| `call_outcome` | `character varying(40)` | YES | — | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(id)` (`ai_telecalling_call_logs_pkey`)
- **Foreign Keys:**
  - `ai_telecalling_call_logs_conversation_id_fkey`: `(conversation_id)` -> `public.ai_conversations(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `ai_telecalling_call_logs_loan_id_fkey`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_atcl_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_atcl_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_atcl_lead`: `(lead_id)` -> `public.ai_telecalling_leads(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_atcl_user`: `(called_by_user_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT chk_atcl_lifecycle_status CHECK (((call_lifecycle_status)::text = ANY ((ARRAY['initiated'::character varying, 'queued'::character varying, 'ringing'::character varying, 'in_progress'::character varying, 'completed'::character varying, 'failed'::character varying, 'cancelled'::character varying])::text[])))`
  - `CONSTRAINT chk_atcl_recording_s3_prefix CHECK (((recording_s3_key IS NULL) OR (((recording_s3_key)::text ~~ 'voice-recordings/%'::text) AND ((recording_s3_key)::text !~~ '%..%'::text) AND ((recording_s3_key)::text !~~ 'http://%'::text) AND ((recording_s3_key)::text !~~ 'https://%'::text))))`
  - `CONSTRAINT chk_atcl_recording_status CHECK (((recording_status)::text = ANY ((ARRAY['not_recorded'::character varying, 'pending'::character varying, 'uploading'::character varying, 'ready'::character varying, 'failed'::character varying])::text[])))`
  - `CONSTRAINT chk_atcl_telemetry_nonneg CHECK ((((recording_duration_seconds IS NULL) OR (recording_duration_seconds >= 0)) AND ((recording_size_bytes IS NULL) OR (recording_size_bytes >= 0)) AND (total_tokens >= 0) AND (tts_characters >= 0) AND (stt_seconds >= (0)::numeric)))`
- **Indexes (7):**
  - `idx_atcl_active_lifecycle`: `BTREE` on `(finance_id, customer_id, started_at DESC)` `WHERE ((call_lifecycle_status)::text = ANY ((ARRAY['initiated'::character varying, 'queued'::character varying, 'ringing'::character varying, 'in_progress'::character varying])::text[]))`
  - `idx_atcl_finance_customer_recent`: `BTREE` on `(finance_id, customer_id, started_at DESC)`
  - `idx_atcl_finance_started`: `BTREE` on `(finance_id, started_at DESC)`
  - `idx_atcl_lead_date`: `BTREE` on `(lead_id, created_at DESC)`
  - `idx_atcl_spoken_calls`: `BTREE` on `(finance_id, started_at DESC, customer_id)` `WHERE ((answered = true) AND (customer_spoke = true))`
  - `uq_atcl_finance_idem`: UNIQUE `BTREE` on `(finance_id, idempotency_key)` `WHERE (idempotency_key IS NOT NULL)`
  - `ux_atcl_provider_call_id`: UNIQUE `BTREE` on `(provider_call_id)` `WHERE (provider_call_id IS NOT NULL)`
- **ENUM Usage:** `call_status` -> [`lead_call_status_enum`](./enums_documentation.md#lead-call-status-enum), `sentiment` -> [`ai_sentiment_enum`](./enums_documentation.md#ai-sentiment-enum)
- **Related Tables:** References: `ai_conversations`, `ai_telecalling_leads`, `customers`, `finance_detail`, `loans`, `users`; Referenced by: `ai_call_queue_items`, `promise_to_pay`, `qr_payment_requests`, `voice_call_biometrics`, `voice_call_summaries`, `voice_callbacks`, `voice_contact_suppressions`, `voice_customer_memory`, `voice_speaker_profiles`
- **Triggers (2):**
  - `trg_voice_call_log_after_insert` (AFTER INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_voice_call_log_after_insert()`
  - `trg_voice_call_log_before_insert` (BEFORE INSERT OR UPDATE FOR EACH ROW) -> `fn_trg_voice_call_log_before_insert()`
- **Referenced by Functions:** `fn_check_voice_call_eligibility()`, `fn_claim_due_voice_leads()`, `fn_complete_voice_call()`, `fn_record_telecall_outcome()`

### `ai_call_queue_items`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Per-customer queued call jobs inside an `ai_call_queue_batches` batch with worker leasing and retry tracking.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `batch_id` | `uuid` | NO | — | FK -> `ai_call_queue_batches(id)` | Not explicitly documented in source SQL. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `queue_position` | `integer` | NO | — | — | Not explicitly documented in source SQL. |
| `status` | `character varying(24)` | NO | `'pending'::character varying` | — | Not explicitly documented in source SQL. |
| `attempt_number` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `max_attempts` | `integer` | NO | `2` | — | Not explicitly documented in source SQL. |
| `next_run_at` | `timestamp with time zone` | NO | `now()` | — | Not explicitly documented in source SQL. |
| `locked_by` | `character varying(100)` | YES | — | — | Not explicitly documented in source SQL. |
| `lease_expires_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `call_log_id` | `uuid` | YES | — | FK -> `ai_telecalling_call_logs(id)` | Not explicitly documented in source SQL. |
| `skip_or_error_code` | `character varying(80)` | YES | — | — | Not explicitly documented in source SQL. |
| `error_detail` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `now()` | — | Record creation timestamp. |
| `started_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `ended_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `updated_at` | `timestamp with time zone` | NO | `now()` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`ai_call_queue_items_pkey`)
- **Foreign Keys:**
  - `ai_call_queue_items_batch_id_fkey`: `(batch_id)` -> `public.ai_call_queue_batches(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `ai_call_queue_items_call_log_id_fkey`: `(call_log_id)` -> `public.ai_telecalling_call_logs(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `ai_call_queue_items_customer_id_fkey`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `ai_call_queue_items_finance_id_fkey`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `ai_call_queue_items_loan_id_fkey`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT ai_call_queue_items_queue_position_check CHECK ((queue_position >= 1))`
  - `CONSTRAINT ai_call_queue_items_status_check CHECK (((status)::text = ANY ((ARRAY['pending'::character varying, 'processing'::character varying, 'completed'::character varying, 'failed'::character varying, 'cancelled'::character varying])::text[])))`
- **Indexes (3):**
  - `idx_acqi_claim_pending`: `BTREE` on `(finance_id, status, next_run_at, queue_position)` `WHERE ((status)::text = 'pending'::text)`
  - `idx_acqi_stale_lease`: `BTREE` on `(status, lease_expires_at)` `WHERE ((status)::text = 'processing'::text)`
  - `uq_acqi_active_customer`: UNIQUE `BTREE` on `(finance_id, customer_id)` `WHERE ((status)::text = ANY ((ARRAY['pending'::character varying, 'processing'::character varying])::text[]))`
- **ENUM Usage:** None
- **Related Tables:** References: `ai_call_queue_batches`, `ai_telecalling_call_logs`, `customers`, `finance_detail`, `loans`
- **Triggers:** None
- **Referenced by Functions:** None

### `voice_call_summaries`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Range-partitioned (by `call_date`) Level-2 structured post-call summaries, tone, aggression flags, and stated facts for Voice AI.
- **Partitioning:** `PARTITION BY RANGE (call_date)` (includes explicit default partition `voice_call_summaries_default` and rolling monthly partitions managed by `fn_ensure_voice_monthly_partitions()`)
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `call_log_id` | `uuid` | NO | — | FK -> `ai_telecalling_call_logs(id)` | Not explicitly documented in source SQL. |
| `ptp_id` | `uuid` | YES | — | FK -> `promise_to_pay(id)` | Not explicitly documented in source SQL. |
| `call_date` | `timestamp with time zone` | NO | `now()` | PK | Not explicitly documented in source SQL. |
| `language_used` | `character varying(16)` | NO | `'ta-IN'::character varying` | — | Not explicitly documented in source SQL. |
| `outcome` | `character varying(40)` | NO | — | — | Not explicitly documented in source SQL. |
| `summary_short` | `character varying(320)` | NO | — | — | Not explicitly documented in source SQL. |
| `customer_stated_reason` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `commitment_summary` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `observable_tone` | `character varying(24)` | NO | `'calm'::character varying` | — | Not explicitly documented in source SQL. |
| `stated_facts` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `ai_inferences` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `summary_tokens` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `is_superseded` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `now()` | — | Record creation timestamp. |
| `aggression_level` | `character varying(20)` | NO | `'none'::character varying` | — | Not explicitly documented in source SQL. |
| `requested_human` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `observation_flags` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(finance_id, call_date, id)` (`voice_call_summaries_pkey`)
- **Foreign Keys:**
  - `fk_vcs_call_log`: `(call_log_id)` -> `public.ai_telecalling_call_logs(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcs_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcs_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcs_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_vcs_ptp`: `(ptp_id)` -> `public.promise_to_pay(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_vcs_call_log UNIQUE (finance_id, call_log_id, call_date)`
- **Check Constraints:**
  - `CONSTRAINT voice_call_summaries_observable_tone_check CHECK (((observable_tone)::text = ANY ((ARRAY['calm'::character varying, 'cooperative'::character varying, 'hesitant'::character varying, 'rushed'::character varying, 'frustrated'::character varying, 'angry'::character varying, 'confused'::character varying])::text[])))`
  - `CONSTRAINT voice_call_summaries_outcome_check CHECK (((outcome)::text = ANY ((ARRAY['ptp_confirmed'::character varying, 'part_payment_promised'::character varying, 'callback_requested'::character varying, 'paid_claimed'::character varying, 'qr_sent'::character varying, 'dispute'::character varying, 'hardship'::character varying, 'wrong_number'::character varying, 'family_answered'::character varying, 'opt_out'::character varying, 'completed_info'::character varying])::text[])))`
  - `CONSTRAINT voice_call_summaries_summary_tokens_check CHECK ((summary_tokens >= 0))`
- **Indexes (2):**
  - `idx_vcs_recent_active`: `BTREE` on `(finance_id, customer_id, call_date DESC)` `WHERE (is_superseded = false)`
  - `idx_vcs_tenant_cust_loan_recent`: `BTREE` on `(finance_id, customer_id, loan_id, call_date DESC)` `WHERE (is_superseded = false)`
- **ENUM Usage:** None
- **Related Tables:** References: `ai_telecalling_call_logs`, `customers`, `finance_detail`, `loans`, `promise_to_pay`
- **Triggers:** None
- **Referenced by Functions:** `fn_complete_voice_call()`, `fn_ensure_voice_monthly_partitions()`, `fn_get_precall_memory_bundle()`

### `voice_callbacks`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Scheduled customer-requested or retry callbacks managed by Voice AI workers with single-active-callback enforcement.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)`; FK -> `voice_callbacks(finance_id,id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Loan contract identifier referencing `loans.id`. |
| `call_id` | `uuid` | YES | — | FK -> `ai_telecalling_call_logs(id)` | Not explicitly documented in source SQL. |
| `phone_e164` | `character varying(20)` | YES | `` | — | Not explicitly documented in source SQL. |
| `requested_at` | `timestamp with time zone` | NO | `now()` | — | Not explicitly documented in source SQL. |
| `scheduled_at` | `timestamp with time zone` | NO | — | — | Not explicitly documented in source SQL. |
| `timezone` | `character varying(40)` | NO | `'Asia/Kolkata'::character varying` | — | Not explicitly documented in source SQL. |
| `callback_status` | `character varying(28)` | NO | `'scheduled'::character varying` | — | Not explicitly documented in source SQL. |
| `source` | `character varying(36)` | NO | `'customer_voice_request'::character varying` | — | Not explicitly documented in source SQL. |
| `customer_note` | `character varying(300)` | YES | `` | — | Not explicitly documented in source SQL. |
| `attempt_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `max_attempts` | `integer` | NO | `2` | — | Not explicitly documented in source SQL. |
| `claimed_by_worker` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `lease_expires_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `superseded_by_id` | `uuid` | YES | — | FK -> `voice_callbacks(finance_id,id)` | Not explicitly documented in source SQL. |
| `cancel_reason` | `character varying(160)` | YES | `` | — | Not explicitly documented in source SQL. |
| `idempotency_key` | `character varying(120)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `now()` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `now()` | — | Record last-modification timestamp. |

- **Primary Key:** `(finance_id, id)` (`voice_callbacks_pkey`)
- **Foreign Keys:**
  - `fk_vcbk_call`: `(call_id)` -> `public.ai_telecalling_call_logs(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_vcbk_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcbk_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcbk_loan`: `(loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_vcbk_superseded`: `(finance_id, superseded_by_id)` -> `public.voice_callbacks(finance_id, id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT voice_callbacks_attempt_count_check CHECK ((attempt_count >= 0))`
  - `CONSTRAINT voice_callbacks_callback_status_check CHECK (((callback_status)::text = ANY ((ARRAY['scheduled'::character varying, 'claimed'::character varying, 'dialing'::character varying, 'completed'::character varying, 'cancelled_paid'::character varying, 'cancelled_suppressed'::character varying, 'superseded'::character varying, 'failed_max_retries'::character varying, 'expired'::character varying])::text[])))`
  - `CONSTRAINT voice_callbacks_max_attempts_check CHECK ((max_attempts >= 1))`
  - `CONSTRAINT voice_callbacks_source_check CHECK (((source)::text = ANY ((ARRAY['customer_voice_request'::character varying, 'busy_momentary_deferral'::character varying, 'third_party_available_later'::character varying, 'worker_interrupted_retry'::character varying, 'manual_staff'::character varying])::text[])))`
- **Indexes (4):**
  - `idx_vcbk_due`: `BTREE` on `(scheduled_at, finance_id)` `WHERE ((callback_status)::text = 'scheduled'::text)`
  - `idx_vcbk_finance_cust`: `BTREE` on `(finance_id, customer_id, created_at DESC)`
  - `uq_vcbk_idem`: UNIQUE `BTREE` on `(finance_id, idempotency_key)` `WHERE (idempotency_key IS NOT NULL)`
  - `uq_vcbk_one_active`: UNIQUE `BTREE` on `(finance_id, customer_id)` `WHERE ((callback_status)::text = ANY ((ARRAY['scheduled'::character varying, 'claimed'::character varying, 'dialing'::character varying])::text[]))`
- **ENUM Usage:** None
- **Related Tables:** References: `ai_telecalling_call_logs`, `customers`, `finance_detail`, `loans`, `voice_callbacks`; Referenced by: `voice_callbacks`
- **Triggers:** None
- **Referenced by Functions:** `fn_complete_voice_call()`, `fn_get_precall_memory_bundle()`, `fn_reconcile_customer_voice_state()`, `fn_trg_voice_suppression_sync()`

### `voice_contact_suppressions`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Authoritative Do-Not-Call (DNC) / opt-out / wrong-number suppression registry synchronized with `contacts.is_dnc` and `ai_telecalling_leads`.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `phone_e164` | `character varying(20)` | NO | — | — | Not explicitly documented in source SQL. |
| `channel` | `character varying(24)` | NO | `'ai_voice_calls'::character varying` | — | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'active'::character varying` | — | Not explicitly documented in source SQL. |
| `suppression_source` | `character varying(32)` | NO | `'customer_explicit_opt_out'::character varying` | — | Not explicitly documented in source SQL. |
| `reason_excerpt` | `character varying(320)` | YES | `` | — | Not explicitly documented in source SQL. |
| `source_call_id` | `uuid` | YES | — | FK -> `ai_telecalling_call_logs(id)` | Not explicitly documented in source SQL. |
| `lifted_by_user_id` | `uuid` | YES | — | FK -> `users(id)` | Not explicitly documented in source SQL. |
| `lifted_reason` | `character varying(240)` | YES | `` | — | Not explicitly documented in source SQL. |
| `lifted_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `idempotency_key` | `character varying(120)` | YES | `` | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `now()` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `now()` | — | Record last-modification timestamp. |

- **Primary Key:** `(finance_id, id)` (`voice_contact_suppressions_pkey`)
- **Foreign Keys:**
  - `fk_vcsup_call`: `(source_call_id)` -> `public.ai_telecalling_call_logs(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_vcsup_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcsup_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcsup_lifted_by`: `(lifted_by_user_id)` -> `public.users(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:** None
- **Check Constraints:**
  - `CONSTRAINT voice_contact_suppressions_channel_check CHECK (((channel)::text = ANY ((ARRAY['ai_voice_calls'::character varying, 'whatsapp_qr'::character varying, 'all_automated'::character varying])::text[])))`
  - `CONSTRAINT voice_contact_suppressions_status_check CHECK (((status)::text = ANY ((ARRAY['active'::character varying, 'lifted'::character varying])::text[])))`
  - `CONSTRAINT voice_contact_suppressions_suppression_source_check CHECK (((suppression_source)::text = ANY ((ARRAY['customer_explicit_opt_out'::character varying, 'wrong_number'::character varying, 'regulatory_dnc'::character varying, 'admin_manual'::character varying, 'legal_hold'::character varying])::text[])))`
- **Indexes (3):**
  - `idx_vcsup_lookup`: `BTREE` on `(finance_id, customer_id, phone_e164)` `WHERE ((status)::text = 'active'::text)`
  - `uq_vcsup_active_phone`: UNIQUE `BTREE` on `(finance_id, phone_e164, channel)` `WHERE ((status)::text = 'active'::text)`
  - `uq_vcsup_idem`: UNIQUE `BTREE` on `(finance_id, idempotency_key)` `WHERE (idempotency_key IS NOT NULL)`
- **ENUM Usage:** None
- **Related Tables:** References: `ai_telecalling_call_logs`, `customers`, `finance_detail`, `users`
- **Triggers (1):**
  - `trg_voice_suppression_sync` (AFTER INSERT OR UPDATE OF status FOR EACH ROW) -> `fn_trg_voice_suppression_sync()`
- **Referenced by Functions:** `fn_check_voice_call_eligibility()`, `fn_claim_due_voice_leads()`, `fn_complete_voice_call()`, `fn_reconcile_customer_voice_state()`, `fn_trg_voice_suppression_sync()`

### `voice_customer_memory`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Level-3 rolling Voice AI borrower profile storing preferred language, call time, communication style, PTP kept/broken counters, and rolling summary.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `active_loan_id` | `uuid` | YES | — | FK -> `loans(id)` | Not explicitly documented in source SQL. |
| `preferred_language` | `character varying(16)` | NO | `'ta-IN'::character varying` | — | Not explicitly documented in source SQL. |
| `language_confirmed` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `preferred_call_time` | `character varying(80)` | YES | `` | — | Not explicitly documented in source SQL. |
| `communication_style` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `recurring_delay_reason` | `character varying(200)` | YES | `` | — | Not explicitly documented in source SQL. |
| `rolling_summary` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `profile_tokens` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `total_calls` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `answered_calls` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `ptp_kept_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `ptp_broken_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `last_call_log_id` | `uuid` | YES | — | FK -> `ai_telecalling_call_logs(id)` | Not explicitly documented in source SQL. |
| `last_outcome` | `character varying(40)` | YES | `` | — | Not explicitly documented in source SQL. |
| `last_called_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `now()` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `now()` | — | Record last-modification timestamp. |
| `communication_preferences` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `recent_interaction_digest` | `character varying(320)` | YES | `` | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(finance_id, id)` (`voice_customer_memory_pkey`)
- **Foreign Keys:**
  - `fk_vcm_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcm_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcm_last_call`: `(last_call_log_id)` -> `public.ai_telecalling_call_logs(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_vcm_loan`: `(active_loan_id)` -> `public.loans(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_vcm_finance_customer UNIQUE (finance_id, customer_id)`
- **Check Constraints:**
  - `CONSTRAINT voice_customer_memory_answered_calls_check CHECK ((answered_calls >= 0))`
  - `CONSTRAINT voice_customer_memory_profile_tokens_check CHECK ((profile_tokens >= 0))`
  - `CONSTRAINT voice_customer_memory_ptp_broken_count_check CHECK ((ptp_broken_count >= 0))`
  - `CONSTRAINT voice_customer_memory_ptp_kept_count_check CHECK ((ptp_kept_count >= 0))`
  - `CONSTRAINT voice_customer_memory_rolling_summary_check CHECK (((rolling_summary IS NULL) OR (char_length(rolling_summary) <= 600)))`
  - `CONSTRAINT voice_customer_memory_total_calls_check CHECK ((total_calls >= 0))`
- **Indexes (2):**
  - `idx_vcm_finance_customer`: `BTREE` on `(finance_id, customer_id)`
  - `idx_vcm_finance_updated`: `BTREE` on `(finance_id, updated_at DESC)`
- **ENUM Usage:** None
- **Related Tables:** References: `ai_telecalling_call_logs`, `customers`, `finance_detail`, `loans`
- **Triggers:** None
- **Referenced by Functions:** `fn_complete_voice_call()`, `fn_get_precall_memory_bundle()`, `fn_trg_voice_call_log_after_insert()`, `fn_trg_voice_ptp_after_status()`

### `voice_outbox_events`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Transactional outbox table emitting idempotent Voice AI domain events (`voice.call.completed`, `customer.payment.reconciled`) for worker delivery.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `aggregate_type` | `character varying(40)` | NO | — | — | Not explicitly documented in source SQL. |
| `aggregate_id` | `uuid` | NO | — | — | Not explicitly documented in source SQL. |
| `event_type` | `character varying(60)` | NO | — | — | Not explicitly documented in source SQL. |
| `payload` | `jsonb` | NO | `'{}'::jsonb` | — | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'pending'::character varying` | — | Not explicitly documented in source SQL. |
| `attempt_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `max_attempts` | `integer` | NO | `6` | — | Not explicitly documented in source SQL. |
| `next_retry_at` | `timestamp with time zone` | NO | `now()` | — | Not explicitly documented in source SQL. |
| `locked_by` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `lock_expires_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `last_error` | `text` | YES | — | — | Not explicitly documented in source SQL. |
| `idempotency_key` | `character varying(140)` | NO | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `now()` | — | Record creation timestamp. |
| `processed_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |

- **Primary Key:** `(finance_id, id)` (`voice_outbox_events_pkey`)
- **Foreign Keys:**
  - `fk_voe_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_voe_finance_idem UNIQUE (finance_id, idempotency_key)`
- **Check Constraints:**
  - `CONSTRAINT voice_outbox_events_attempt_count_check CHECK ((attempt_count >= 0))`
  - `CONSTRAINT voice_outbox_events_max_attempts_check CHECK ((max_attempts >= 1))`
  - `CONSTRAINT voice_outbox_events_status_check CHECK (((status)::text = ANY ((ARRAY['pending'::character varying, 'processing'::character varying, 'published'::character varying, 'dead_letter'::character varying])::text[])))`
- **Indexes (1):**
  - `idx_voe_pending`: `BTREE` on `(next_retry_at, id)` `WHERE ((status)::text = 'pending'::text)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`
- **Triggers:** None
- **Referenced by Functions:** `fn_complete_voice_call()`, `fn_reconcile_customer_voice_state()`

### `voice_speaker_profiles`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Consent-gated 192-dim ECAPA-TDNN voiceprint embeddings per `(finance_id, customer_id, speaker_role)` for caller speaker verification.
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `speaker_role` | `character varying(24)` | NO | `'borrower'::character varying` | — | Not explicitly documented in source SQL. |
| `speaker_label` | `character varying(100)` | YES | `` | — | Not explicitly documented in source SQL. |
| `consent_status` | `character varying(20)` | NO | `'pending'::character varying` | — | Not explicitly documented in source SQL. |
| `consent_language` | `character varying(16)` | YES | `` | — | Not explicitly documented in source SQL. |
| `consent_call_log_id` | `uuid` | YES | — | FK -> `ai_telecalling_call_logs(id)` | Not explicitly documented in source SQL. |
| `consented_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `revoked_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `model_name` | `character varying(80)` | NO | `'speechbrain/spkrec-ecapa-voxceleb'::character varying` | — | Not explicitly documented in source SQL. |
| `embedding_dim` | `smallint` | NO | `192` | — | Not explicitly documented in source SQL. |
| `embedding` | `real[]` | YES | — | — | Not explicitly documented in source SQL. |
| `enrolled_samples_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `total_voiced_seconds` | `real` | NO | `0.0` | — | Not explicitly documented in source SQL. |
| `avg_snr_db` | `real` | YES | — | — | Not explicitly documented in source SQL. |
| `status` | `character varying(20)` | NO | `'collecting'::character varying` | — | Not explicitly documented in source SQL. |
| `last_verified_at` | `timestamp with time zone` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `now()` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `now()` | — | Record last-modification timestamp. |

- **Primary Key:** `(finance_id, id)` (`voice_speaker_profiles_pkey`)
- **Foreign Keys:**
  - `fk_vsp_consent_call`: `(consent_call_log_id)` -> `public.ai_telecalling_call_logs(id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
  - `fk_vsp_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vsp_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_vsp_customer_role UNIQUE (finance_id, customer_id, speaker_role)`
- **Check Constraints:**
  - `CONSTRAINT chk_vsp_consent_embedding CHECK (((embedding IS NULL) OR ((consent_status)::text = 'granted'::text)))`
  - `CONSTRAINT voice_speaker_profiles_consent_status_check CHECK (((consent_status)::text = ANY ((ARRAY['pending'::character varying, 'granted'::character varying, 'declined'::character varying, 'revoked'::character varying])::text[])))`
  - `CONSTRAINT voice_speaker_profiles_embedding_check CHECK (((embedding IS NULL) OR (array_length(embedding, 1) = 192)))`
  - `CONSTRAINT voice_speaker_profiles_embedding_dim_check CHECK ((embedding_dim = 192))`
  - `CONSTRAINT voice_speaker_profiles_enrolled_samples_count_check CHECK ((enrolled_samples_count >= 0))`
  - `CONSTRAINT voice_speaker_profiles_speaker_role_check CHECK (((speaker_role)::text = ANY ((ARRAY['borrower'::character varying, 'guarantor'::character varying, 'authorized_family'::character varying])::text[])))`
  - `CONSTRAINT voice_speaker_profiles_status_check CHECK (((status)::text = ANY ((ARRAY['collecting'::character varying, 'active'::character varying, 'suspended'::character varying, 'erased'::character varying])::text[])))`
  - `CONSTRAINT voice_speaker_profiles_total_voiced_seconds_check CHECK ((total_voiced_seconds >= (0)::double precision))`
- **Indexes (1):**
  - `idx_vsp_active_lookup`: `BTREE` on `(finance_id, customer_id)` `WHERE (((status)::text = 'active'::text) AND ((consent_status)::text = 'granted'::text))`
- **ENUM Usage:** None
- **Related Tables:** References: `ai_telecalling_call_logs`, `customers`, `finance_detail`; Referenced by: `voice_call_biometrics`
- **Triggers:** None
- **Referenced by Functions:** None
- **Determinable Business Rules:**
  - `chk_vsp_consent_embedding` guarantees no biometric embedding vector can be stored unless `consent_status = 'granted'` and length equals `192`.

### `voice_call_biometrics`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Range-partitioned (by `created_at`) per-call speaker verification similarity scores, diarization telemetry, and disclosure policy decisions.
- **Partitioning:** `PARTITION BY RANGE (created_at)` (includes explicit default partition `voice_call_biometrics_default` and rolling monthly partitions managed by `fn_ensure_voice_monthly_partitions()`)
- **Row-Level Security (RLS):** Enabled (tenant-isolated for `autofinex_voice_ro` via `app.current_finance_id`).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `finance_id` | `uuid` | NO | — | PK; FK -> `finance_detail(id)`; FK -> `voice_speaker_profiles(finance_id,id)` | Tenant identifier referencing `finance_detail.id`. |
| `customer_id` | `uuid` | NO | — | FK -> `customers(id)` | Finance-scoped borrower identifier referencing `customers.id`. |
| `call_log_id` | `uuid` | NO | — | FK -> `ai_telecalling_call_logs(id)` | Not explicitly documented in source SQL. |
| `matched_profile_id` | `uuid` | YES | — | FK -> `voice_speaker_profiles(finance_id,id)` | Not explicitly documented in source SQL. |
| `biometrics_mode` | `character varying(16)` | NO | `'shadow'::character varying` | — | Not explicitly documented in source SQL. |
| `cosine_similarity` | `real` | YES | — | — | Not explicitly documented in source SQL. |
| `verification_decision` | `character varying(24)` | NO | `'not_enrolled'::character varying` | — | Not explicitly documented in source SQL. |
| `policy_action` | `character varying(32)` | NO | `'verbal_confirm_required'::character varying` | — | Not explicitly documented in source SQL. |
| `voiced_duration_sec` | `real` | NO | `0.0` | — | Not explicitly documented in source SQL. |
| `estimated_snr_db` | `real` | YES | — | — | Not explicitly documented in source SQL. |
| `speaker_count` | `smallint` | NO | `1` | — | Not explicitly documented in source SQL. |
| `speaker_handoff_detected` | `boolean` | NO | `false` | — | Not explicitly documented in source SQL. |
| `overlap_ratio` | `real` | NO | `0.0` | — | Not explicitly documented in source SQL. |
| `diarization_segments` | `jsonb` | NO | `'[]'::jsonb` | — | Not explicitly documented in source SQL. |
| `caller_presentation` | `character varying(24)` | NO | `'uncertain'::character varying` | — | Not explicitly documented in source SQL. |
| `presentation_confidence` | `real` | NO | `0.0` | — | Not explicitly documented in source SQL. |
| `inference_latency_ms` | `integer` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `now()` | PK | Record creation timestamp. |

- **Primary Key:** `(finance_id, created_at, id)` (`voice_call_biometrics_pkey`)
- **Foreign Keys:**
  - `fk_vcb_call_log`: `(call_log_id)` -> `public.ai_telecalling_call_logs(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcb_customer`: `(customer_id)` -> `public.customers(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcb_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_vcb_profile`: `(finance_id, matched_profile_id)` -> `public.voice_speaker_profiles(finance_id, id)` (`ON DELETE SET NULL`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_vcb_call_log UNIQUE (finance_id, call_log_id, created_at)`
- **Check Constraints:**
  - `CONSTRAINT voice_call_biometrics_biometrics_mode_check CHECK (((biometrics_mode)::text = ANY ((ARRAY['shadow'::character varying, 'enforce'::character varying])::text[])))`
  - `CONSTRAINT voice_call_biometrics_caller_presentation_check CHECK (((caller_presentation)::text = ANY ((ARRAY['adult_male_like'::character varying, 'adult_female_like'::character varying, 'uncertain'::character varying])::text[])))`
  - `CONSTRAINT voice_call_biometrics_cosine_similarity_check CHECK (((cosine_similarity IS NULL) OR ((cosine_similarity >= ('-1.0'::numeric)::double precision) AND (cosine_similarity <= (1.0)::double precision))))`
  - `CONSTRAINT voice_call_biometrics_overlap_ratio_check CHECK (((overlap_ratio >= (0.0)::double precision) AND (overlap_ratio <= (1.0)::double precision)))`
  - `CONSTRAINT voice_call_biometrics_policy_action_check CHECK (((policy_action)::text = ANY ((ARRAY['disclose_permitted'::character varying, 'verbal_confirm_required'::character varying, 'safe_message_only'::character varying])::text[])))`
  - `CONSTRAINT voice_call_biometrics_presentation_confidence_check CHECK (((presentation_confidence >= (0.0)::double precision) AND (presentation_confidence <= (1.0)::double precision)))`
  - `CONSTRAINT voice_call_biometrics_speaker_count_check CHECK ((speaker_count >= 0))`
  - `CONSTRAINT voice_call_biometrics_verification_decision_check CHECK (((verification_decision)::text = ANY ((ARRAY['high_match'::character varying, 'probable_match'::character varying, 'uncertain'::character varying, 'mismatch'::character varying, 'insufficient_audio'::character varying, 'not_enrolled'::character varying])::text[])))`
- **Indexes (1):**
  - `idx_vcb_finance_customer`: `BTREE` on `(finance_id, customer_id, created_at DESC)`
- **ENUM Usage:** None
- **Related Tables:** References: `ai_telecalling_call_logs`, `customers`, `finance_detail`, `voice_speaker_profiles`
- **Triggers:** None
- **Referenced by Functions:** `fn_ensure_voice_monthly_partitions()`

### `ai_voice_pricing_rates`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Internal model metering rate table (integer units per divisor) for LLM, STT, and TTS categories used by `fn_record_ai_voice_usage()`.

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `model_key` | `character varying(80)` | NO | — | — | Unique AI provider model identifier (e.g., `gemini-3.5-flash-lite`, `saaras:v3`, `bulbul:v4-flash`). |
| `category` | `character varying(16)` | NO | — | — | Metering category (`'llm'`, `'stt'`, or `'tts'`). |
| `input_rate_paise_per_unit` | `bigint` | NO | `0` | — | Internal metering weight per input unit divisor (platform internal). |
| `output_rate_paise_per_unit` | `bigint` | NO | `0` | — | Internal metering weight per output unit divisor (platform internal). |
| `unit_divisor` | `bigint` | NO | — | — | Unit denominator (e.g., token/second/char batch size; must be `> 0`). |
| `is_active` | `boolean` | NO | `true` | — | Active status flag controlling whether the record is active. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`ai_voice_pricing_rates_pkey`)
- **Foreign Keys:** None
- **Unique Constraints:**
  - `CONSTRAINT uq_avpr_model_key UNIQUE (model_key)`
- **Check Constraints:**
  - `CONSTRAINT chk_avpr_category CHECK (((category)::text = ANY ((ARRAY['llm'::character varying, 'stt'::character varying, 'tts'::character varying])::text[])))`
  - `CONSTRAINT chk_avpr_nonneg CHECK (((input_rate_paise_per_unit >= 0) AND (output_rate_paise_per_unit >= 0)))`
  - `CONSTRAINT chk_avpr_divisor_pos CHECK ((unit_divisor > 0))`
- **Indexes:** None *(other than implicit PK/UNIQUE indexes)*
- **ENUM Usage:** None
- **Related Tables:** None (no explicit FKs)
- **Triggers:** None
- **Referenced by Functions:** `fn_record_ai_voice_usage()`

### `ai_voice_usage_monthly`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Functional Module:** AI Assistant, Telecalling & Voice AI
- **Purpose:** Owner- and finance-scoped monthly AI Voice & Chatbot usage counters (turns, tokens, STT seconds, TTS chars, credit consumption).

| Column | Data Type | Nullable | Default | Constraints | Description |
|---|---|---|---|---|---|
| `id` | `uuid` | NO | `uuidv7()` | PK | Primary key UUID (generated via PostgreSQL 18 `uuidv7()`). |
| `owner_id` | `uuid` | NO | — | FK -> `owner(id)` | License owner identifier referencing `owner.id`. |
| `finance_id` | `uuid` | NO | — | FK -> `finance_detail(id)` | Tenant identifier referencing `finance_detail.id`. |
| `billing_month` | `date` | NO | — | — | First day of IST billing month (`EXTRACT(day FROM billing_month) = 1`). |
| `turns_count` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `llm_input_tokens` | `bigint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `llm_output_tokens` | `bigint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `llm_thinking_tokens` | `bigint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `stt_audio_seconds` | `integer` | NO | `0` | — | Not explicitly documented in source SQL. |
| `tts_characters` | `bigint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `estimated_llm_cost_paise` | `bigint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `estimated_stt_cost_paise` | `bigint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `estimated_tts_cost_paise` | `bigint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `total_estimated_cost_paise` | `bigint` | NO | `0` | — | Not explicitly documented in source SQL. |
| `allocated_budget_credits` | `bigint` | NO | `10000` | — | Monthly credit cap allocated to the owner. |
| `consumed_credits` | `bigint` | NO | `0` | — | Credits consumed by this finance branch during the month (aggregated across owner branches for quota gating). |
| `llm_model_last` | `character varying(80)` | YES | — | — | Not explicitly documented in source SQL. |
| `tts_model_last` | `character varying(40)` | YES | — | — | Not explicitly documented in source SQL. |
| `created_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record creation timestamp. |
| `updated_at` | `timestamp with time zone` | NO | `CURRENT_TIMESTAMP` | — | Record last-modification timestamp. |

- **Primary Key:** `(id)` (`ai_voice_usage_monthly_pkey`)
- **Foreign Keys:**
  - `fk_avum_owner`: `(owner_id)` -> `public.owner(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
  - `fk_avum_finance`: `(finance_id)` -> `public.finance_detail(id)` (`ON DELETE CASCADE`, `ON UPDATE NO ACTION`)
- **Unique Constraints:**
  - `CONSTRAINT uq_avum_finance_month UNIQUE (finance_id, billing_month)`
- **Check Constraints:**
  - `CONSTRAINT chk_avum_first_of_month CHECK ((EXTRACT(day FROM billing_month) = (1)::numeric))`
  - `CONSTRAINT chk_avum_nonneg CHECK (((turns_count >= 0) AND (llm_input_tokens >= 0) AND (llm_output_tokens >= 0) AND (llm_thinking_tokens >= 0) AND (stt_audio_seconds >= 0) AND (tts_characters >= 0) AND (estimated_llm_cost_paise >= 0) AND (estimated_stt_cost_paise >= 0) AND (estimated_tts_cost_paise >= 0) AND (total_estimated_cost_paise >= 0) AND (allocated_budget_credits > 0) AND (consumed_credits >= 0)))`
- **Indexes (2):**
  - `idx_avum_owner_month`: `BTREE` on `(owner_id, billing_month DESC)`
  - `idx_avum_month_cost`: `BTREE` on `(billing_month DESC, total_estimated_cost_paise DESC)`
- **ENUM Usage:** None
- **Related Tables:** References: `finance_detail`, `owner`
- **Triggers:** None
- **Referenced by Functions:** `fn_record_ai_voice_usage()`

---

## Explicit Default Partition Child Tables (`AutoFinex_ai_voice_schema.sql` — 2 Tables)

PostgreSQL declarative range partitioning defines two explicit default partition tables alongside rolling monthly child partitions created by `fn_ensure_voice_monthly_partitions()`:

1. **`public.voice_call_summaries_default`** — `PARTITION OF public.voice_call_summaries DEFAULT` (inherits all 21 columns, composite PK `(finance_id, call_date, id)`, check constraints, FKs, and tenant-isolated RLS policies via `$rls_voice_summaries_partitions$` block).
2. **`public.voice_call_biometrics_default`** — `PARTITION OF public.voice_call_biometrics DEFAULT` (inherits all 19 columns, composite PK `(finance_id, created_at, id)`, check constraints, and FKs).
