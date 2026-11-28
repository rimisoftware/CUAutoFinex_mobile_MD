# AutoFinex Database Relationships & Foreign Key Architecture

Complete reference of all **391 explicit PostgreSQL foreign-key constraints** (`370` inline/table constraints + `21` `ALTER TABLE` constraints), junction tables, cross-file dependencies, cross-schema view projections (`public` -> `ai_ro`), dependency chains, and explicitly tagged **`[Inferred]`** logical relationships.

---

## 1. Relationship Architecture Overview

### Core Multi-Tenant & Customer App Entity Hierarchy

```mermaid
erDiagram
    owner ||--o{ finance_detail : owns
    owner ||--o{ owner_subscriptions : subscribes
    subscription_plans ||--o{ owner_subscriptions : defines
    owner ||--o{ owner_features : entitled_to
    finance_detail ||--o{ finance_bank_accounts : settles_into
    finance_detail ||--o{ vehicle_detail : lists_hosted
    vehicle_info ||--o{ vehicle_detail : specs_for
    vehicle_detail ||--o{ vehicle_media : has_media
    vehicle_detail ||--o{ vehicle_assured : has_assurances
    customer_accounts ||--o{ wishlist : likes
    vehicle_detail ||--o{ wishlist : wishlisted_in
    customer_accounts ||--o{ loan_applications : submits
    vehicle_detail ||--o{ loan_applications : requested_for
    finance_detail ||--o{ loan_applications : reviews
    loan_applications ||--o{ loan_application_stage_history : tracks_stages
    loan_applications ||--o{ mobile_down_payment : initial_payment
    loan_applications ||--o{ loan_terms_agreements : signs_terms
    customer_accounts ||--o{ mob_customers : linked_profiles
    customers ||--|| mob_customers : maps_aadhaar
    finance_detail ||--o{ customers : holds_borrower
    customers ||--|| customer_live_locations : tracks_gps
    customers ||--o{ loans : borrows
    loans ||--o{ delivery_checklist : handover_steps
    loans ||--o{ provider_reviews : verified_review
    customer_accounts ||--o{ provider_reviews : writes
    customers ||--o{ mobile_app_payment : pays_online
    mobile_app_payment ||--o| receipts : generates
    mobile_down_payment ||--o| receipts : generates
    mobile_app_payment ||--o{ payments : reconciles_into
    mobile_app_payment ||--o{ sub_due : settles_partial
    loans ||--o{ penalties : accrues
    customer_accounts ||--o{ app_payment_methods : saves
    customer_accounts ||--o{ notifications : receives
    customer_accounts ||--o{ ai_conversations : chats_with_ai
    ai_conversations ||--o{ ai_messages : contains
```

---

## 2. Junction / Associative Tables (M:N Bridges)

| Junction Table | Side A Parent | Side B Parent | Cardinality & Rule |
|---|---|---|---|
| `plan_features` | `subscription_plans` | `system_features` | M:N mapping between subscription plans and included features (`UNIQUE(plan_id, feature_code)`). |
| `role_permissions` | `roles` | `permissions` | M:N Hybrid RBAC grant mapping between roles and canonical permissions (`PK(role_id, permission_code)`). |
| `user_allowed_companies` | `users` | `finance_detail` | M:N multi-tenant staff membership mapping users to authorized finance companies with role assignment (`UNIQUE(user_id, finance_id)`). |
| `mob_customers` | `customer_accounts` | `customers` | Cross-tenant bridge linking 1 global Customer App account to N borrower profiles across multiple finance companies (`UNIQUE(customer_id)` + composite FK `(finance_id, aadhar_id)`). |
| `wishlist` | `customer_accounts` | `vehicle_detail` | M:N Customer App marketplace likes/wishlist (`UNIQUE(customer_account_id, vehicle_detail_id)`). |
| `agent_invitation_redemptions` | `agent_invitations` | `users` | M:N redemption audit mapping shareable/direct invitations to redeemed users (`UNIQUE(invitation_id, user_id)`). |
| `owner_features` | `owner` | `system_features` | M:N effective feature entitlement table per owner (`UNIQUE(owner_id, feature_code)`). |
| `acc_ledger_banking_txn_types` | `acc_ledger_banking` | `finance_detail` | Multi-value transaction type mapping per accounting bank ledger (`UNIQUE(ledger_banking_id, txn_type)`). |

---

## 3. Cross-File Foreign Key Dependencies (101 FKs)

The three schema files have strict topological execution ordering (**File 1 -> File 2 -> File 3**). Forward FKs are declared inline in File 2 and File 3; circular/backward FKs from File 1 tables to File 2/File 3 tables are attached via `ALTER TABLE ... ADD CONSTRAINT` in dedicated final sections.

| Child Table (`Source File`) | Child Column(s) | Parent Table (`Source File`) | Parent Column(s) | Defined In | Cascade (`ON DELETE` / `ON UPDATE`) |
|---|---|---|---|---|---|
| `ai_call_queue_batches` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_call_queue_items` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_call_queue_items` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_call_queue_items` (`AutoFinex_ai_voice_schema.sql`) | `loan_id` | `loans` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `ai_conversations` (`AutoFinex_ai_voice_schema.sql`) | `customer_account_id` | `customer_accounts` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_conversations` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `ai_conversations` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_conversations` (`AutoFinex_ai_voice_schema.sql`) | `user_id` | `users` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `ai_customer_memory` (`AutoFinex_ai_voice_schema.sql`) | `customer_account_id` | `customer_accounts` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_customer_memory` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_settings` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_settings` (`AutoFinex_ai_voice_schema.sql`) | `updated_by` | `users` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `ai_telecalling_call_logs` (`AutoFinex_ai_voice_schema.sql`) | `called_by_user_id` | `users` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `ai_telecalling_call_logs` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_telecalling_call_logs` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_telecalling_call_logs` (`AutoFinex_ai_voice_schema.sql`) | `loan_id` | `loans` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `ai_telecalling_leads` (`AutoFinex_ai_voice_schema.sql`) | `assigned_agent_id` | `users` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `ai_telecalling_leads` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_telecalling_leads` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_telecalling_leads` (`AutoFinex_ai_voice_schema.sql`) | `loan_id` | `loans` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_telecalling_leads` (`AutoFinex_ai_voice_schema.sql`) | `ptp_id` | `promise_to_pay` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `ai_voice_usage_monthly` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `ai_voice_usage_monthly` (`AutoFinex_ai_voice_schema.sql`) | `owner_id` | `owner` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `promise_to_pay` (`AutoFinex_final_schema.sql`) | `call_log_id` | `ai_telecalling_call_logs` (`AutoFinex_ai_voice_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `qr_payment_requests` (`AutoFinex_final_schema.sql`) | `call_log_id` | `ai_telecalling_call_logs` (`AutoFinex_ai_voice_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `voice_call_biometrics` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_call_biometrics` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_call_summaries` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_call_summaries` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_call_summaries` (`AutoFinex_ai_voice_schema.sql`) | `loan_id` | `loans` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `voice_call_summaries` (`AutoFinex_ai_voice_schema.sql`) | `ptp_id` | `promise_to_pay` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `voice_callbacks` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_callbacks` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_callbacks` (`AutoFinex_ai_voice_schema.sql`) | `loan_id` | `loans` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `voice_contact_suppressions` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_contact_suppressions` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_contact_suppressions` (`AutoFinex_ai_voice_schema.sql`) | `lifted_by_user_id` | `users` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `voice_customer_memory` (`AutoFinex_ai_voice_schema.sql`) | `active_loan_id` | `loans` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `SET NULL` / `NO ACTION` |
| `voice_customer_memory` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_customer_memory` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_outbox_events` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_speaker_profiles` (`AutoFinex_ai_voice_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `voice_speaker_profiles` (`AutoFinex_ai_voice_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `AutoFinex_ai_voice_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_audit_log` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_bill_references` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_cost_centres` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_cost_centres` (`Autofinex_account_schema.sql`) | `vehicle_id` | `vehicle_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `acc_financial_years` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_balances` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_bank_config` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_banking` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_banking_txn_types` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_billwise` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_cheque_books` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_groups` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_loan_config` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_loan_config` (`Autofinex_account_schema.sql`) | `loan_id` | `loans` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `acc_ledger_mailing` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_statutory` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_tax` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_tax_config` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledger_txn_type_config` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledgers` (`Autofinex_account_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `acc_ledgers` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_ledgers` (`Autofinex_account_schema.sql`) | `vehicle_id` | `vehicle_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `acc_voucher_entries` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_voucher_groups` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_voucher_type_fy_counters` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_voucher_types` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_vouchers` (`Autofinex_account_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `acc_vouchers` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `acc_vouchers` (`Autofinex_account_schema.sql`) | `loan_id` | `loans` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `acc_vouchers` (`Autofinex_account_schema.sql`) | `payment_id` | `payments` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `acc_vouchers` (`Autofinex_account_schema.sql`) | `vehicle_expense_id` | `vehicle_expenses` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `acc_vouchers` (`Autofinex_account_schema.sql`) | `vehicle_id` | `vehicle_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `bad_debt_records` (`AutoFinex_final_schema.sql`) | `credit_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `bad_debt_records` (`AutoFinex_final_schema.sql`) | `voucher_id` | `acc_vouchers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `binding_loan_ledgers` (`AutoFinex_final_schema.sql`) | `party_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `binding_loan_ledgers` (`AutoFinex_final_schema.sql`) | `payment_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `binding_loan_ledgers` (`AutoFinex_final_schema.sql`) | `voucher_id` | `acc_vouchers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `binding_loan_receipts` (`AutoFinex_final_schema.sql`) | `payment_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `binding_loan_receipts` (`AutoFinex_final_schema.sql`) | `voucher_id` | `acc_vouchers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `deposit_ledgers` (`AutoFinex_final_schema.sql`) | `party_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `deposit_ledgers` (`AutoFinex_final_schema.sql`) | `payment_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `deposit_ledgers` (`AutoFinex_final_schema.sql`) | `voucher_id` | `acc_vouchers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `deposit_receipts` (`AutoFinex_final_schema.sql`) | `payment_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `deposit_receipts` (`AutoFinex_final_schema.sql`) | `voucher_id` | `acc_vouchers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `finance_settings` (`AutoFinex_final_schema.sql`) | `default_bank_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `finance_settings` (`AutoFinex_final_schema.sql`) | `default_cash_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `gst_document_counters` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `hl_charge_batches` (`AutoFinex_final_schema.sql`) | `payment_ledger_id` | `acc_ledgers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `hl_charge_batches` (`AutoFinex_final_schema.sql`) | `voucher_id` | `acc_vouchers` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `loan_charge_invoice_items` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `loan_charge_invoices` (`Autofinex_account_schema.sql`) | `cancelled_by` | `users` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `loan_charge_invoices` (`Autofinex_account_schema.sql`) | `created_by` | `users` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `loan_charge_invoices` (`Autofinex_account_schema.sql`) | `customer_id` | `customers` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `loan_charge_invoices` (`Autofinex_account_schema.sql`) | `finance_id` | `finance_detail` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `CASCADE` / `NO ACTION` |
| `loan_charge_invoices` (`Autofinex_account_schema.sql`) | `loan_id` | `loans` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `loan_charge_invoices` (`Autofinex_account_schema.sql`) | `payment_id` | `payments` (`AutoFinex_final_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `loans` (`AutoFinex_final_schema.sql`) | `fee_tax_invoice_id` | `loan_charge_invoices` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |
| `payments` (`AutoFinex_final_schema.sql`) | `bill_of_supply_invoice_id` | `loan_charge_invoices` (`Autofinex_account_schema.sql`) | `id` | `Autofinex_account_schema.sql` | `SET NULL` / `NO ACTION` |

---

## 4. Cross-Schema References (`public` <-> `ai_ro`)

- **Base Tables:** All 144 logical tables (+ 2 default partitions) reside in schema `public` — there are **zero** cross-schema table-to-table foreign keys.
- **Read-Only AI Projection Schema (`ai_ro`):** `AutoFinex_ai_voice_schema.sql` creates schema `ai_ro` containing **45 `security_barrier = true` views** that project tenant-filtered rows (`WHERE finance_id = NULLIF(current_setting('app.current_finance_id', true), '')::uuid`) from `public.*` tables for the restricted `autofinex_ai_sql_ro` database role.
- **`ai_ro` Views Covering `public` Tables:** `acc_bill_references`, `acc_cost_centres`, `acc_financial_years`, `acc_group_master`, `acc_ledger_balances`, `acc_ledger_groups`, `acc_ledgers`, `acc_voucher_entries`, `acc_voucher_types`, `acc_vouchers`, `address_history`, `addresses`, `ai_telecalling_call_logs`, `ai_telecalling_leads`, `bad_debt_records`, `bank_accounts`, `binding_loan_ledgers`, `binding_loan_receipts`, `contacts`, `customer_agent_assignments`, `customers`, `deposit_ledgers`, `deposit_receipts`, `field_posting_batches`, `field_posting_items`, `finance_detail`, `godowns`, `guardians`, `hl_charge_batches`, `hl_charge_items`, `loans`, `office_expenses`, `payments`, `penalties`, `promise_to_pay`, `seizing_vehicle`, `staff_members` *(joins `users` + `user_allowed_companies` + `users_details` + `roles`)*, `sub_due`, `vehicle_custody_records`, `vehicle_detail`, `vehicle_expenses`, `vehicle_info`, `voice_call_summaries`, `voice_callbacks`, `voice_customer_memory`.

---

## 5. Core Dependency Chains (Topological Insertion Order)

1. **Tenant & Entitlement Chain:** `subscription_plans` + `system_features` -> `plan_features` -> `owner` -> `owner_subscriptions` -> `owner_features` / `owner_addons` -> `finance_detail` -> `finance_settings` / `finance_bank_accounts` / `finance_branding_assets`.
2. **Marketplace Listing Chain:** `vehicle_info` + `finance_detail` -> `vehicle_detail` (`status = 'hosted'`) -> `vehicle_media` & `vehicle_assured` -> `wishlist`.
3. **Customer App Auth & Application Chain:** `otp_verifications` -> `customer_accounts` -> `refresh_tokens` / `notification_settings` / `app_payment_methods` -> `addresses` -> `loan_applications` -> `mobile_down_payment` / `loan_terms_agreements` / `kyc_documents` -> `loan_application_stage_history`.
4. **Loan Conversion & Handover Chain:** `loan_applications (status='approved')` -> `customers` (auto-triggers `mob_customers` via `aadhar_id`) + `contacts` + `guardians` + `address_history` -> `loans` -> `delivery_checklist` + `documents` + `provider_reviews`.
5. **EMI Payment & Settlement Chain:** `finance_bank_accounts` + `customers` -> `mobile_app_payment` -> `receipts` & `fn_process_customer_payment()` -> `payments` & `sub_due` -> `loan_charge_invoices` + `acc_vouchers` + `acc_voucher_entries` -> `acc_ledger_balances` (+ automatic Voice AI reconciliation on `ai_telecalling_leads`, `promise_to_pay`, `voice_callbacks`).
6. **Location Tracking Chain:** `customers` (`home_latitude`, `home_longitude`) -> `fn_record_customer_live_location()` -> `customer_live_locations` -> `vw_customer_live_tracking`.

---

## 6. Complete Explicit Foreign Key Catalog (391 Constraints)

| # | Parent Table | Parent Column(s) | Child Table | Child Column(s) | Rel Type | Cascade (`ON DELETE` / `ON UPDATE`) | Constraint Name | Source File |
|---:|---|---|---|---|---|---|---|---|
| 1 | `acc_cost_centres` | `id` | `acc_cost_centres` | `parent_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_acc_parent` | `Autofinex_account_schema.sql` |
| 2 | `acc_group_master` | `id` | `acc_group_master` | `parent_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_agm_parent` | `Autofinex_account_schema.sql` |
| 3 | `acc_group_master` | `id` | `acc_ledger_groups` | `root_master_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_alg_root_master` | `Autofinex_account_schema.sql` |
| 4 | `acc_group_master` | `id` | `acc_ledger_groups` | `system_parent_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_alg_sys_parent` | `Autofinex_account_schema.sql` |
| 5 | `acc_group_master` | `id` | `acc_ledgers` | `master_group_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_al_master_group` | `Autofinex_account_schema.sql` |
| 6 | `acc_ledger_bank_config` | `id` | `acc_ledger_cheque_books` | `bank_config_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_alcb_bank_config` | `Autofinex_account_schema.sql` |
| 7 | `acc_ledger_banking` | `id` | `acc_ledger_banking_txn_types` | `ledger_banking_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_albtt_banking` | `Autofinex_account_schema.sql` |
| 8 | `acc_ledger_banking_txn_types` | `id` | `acc_ledger_txn_type_config` | `txn_type_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_alttc_txn_type` | `Autofinex_account_schema.sql` |
| 9 | `acc_ledger_groups` | `id` | `acc_ledger_groups` | `custom_parent_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_alg_custom_parent` | `Autofinex_account_schema.sql` |
| 10 | `acc_ledger_groups` | `id` | `acc_ledger_groups` | `parent_group_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_alg_parent` | `Autofinex_account_schema.sql` |
| 11 | `acc_ledger_groups` | `id` | `acc_ledgers` | `group_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_al_group` | `Autofinex_account_schema.sql` |
| 12 | `acc_ledgers` | `id` | `acc_bill_references` | `ledger_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_abr_ledger` | `Autofinex_account_schema.sql` |
| 13 | `acc_ledgers` | `id` | `acc_ledger_balances` | `ledger_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_albal_ledger` | `Autofinex_account_schema.sql` |
| 14 | `acc_ledgers` | `id` | `acc_ledger_bank_config` | `ledger_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_albc_ledger` | `Autofinex_account_schema.sql` |
| 15 | `acc_ledgers` | `id` | `acc_ledger_banking` | `ledger_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_alb_ledger` | `Autofinex_account_schema.sql` |
| 16 | `acc_ledgers` | `id` | `acc_ledger_billwise` | `ledger_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_albw_ledger` | `Autofinex_account_schema.sql` |
| 17 | `acc_ledgers` | `id` | `acc_ledger_loan_config` | `ledger_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_allc_ledger` | `Autofinex_account_schema.sql` |
| 18 | `acc_ledgers` | `id` | `acc_ledger_mailing` | `ledger_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_alm_ledger` | `Autofinex_account_schema.sql` |
| 19 | `acc_ledgers` | `id` | `acc_ledger_statutory` | `ledger_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_als_ledger` | `Autofinex_account_schema.sql` |
| 20 | `acc_ledgers` | `id` | `acc_ledger_tax` | `ledger_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_alt_ledger` | `Autofinex_account_schema.sql` |
| 21 | `acc_ledgers` | `id` | `acc_ledger_tax_config` | `default_tax_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_altc_default_tax_ledger` | `Autofinex_account_schema.sql` |
| 22 | `acc_ledgers` | `id` | `acc_ledger_tax_config` | `ledger_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_altc_ledger` | `Autofinex_account_schema.sql` |
| 23 | `acc_ledgers` | `id` | `acc_voucher_entries` | `ledger_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_ave_ledger` | `Autofinex_account_schema.sql` |
| 24 | `acc_ledgers` | `id` | `bad_debt_records` | `credit_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_bad_debt_credit_ledger` | `Autofinex_account_schema.sql` |
| 25 | `acc_ledgers` | `id` | `binding_loan_ledgers` | `party_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_loans_party_ledger` | `Autofinex_account_schema.sql` |
| 26 | `acc_ledgers` | `id` | `binding_loan_ledgers` | `payment_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_loans_pay_ledger` | `Autofinex_account_schema.sql` |
| 27 | `acc_ledgers` | `id` | `binding_loan_receipts` | `payment_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_receipts_pay_ledger` | `Autofinex_account_schema.sql` |
| 28 | `acc_ledgers` | `id` | `deposit_ledgers` | `party_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_ledgers_party_ledger` | `Autofinex_account_schema.sql` |
| 29 | `acc_ledgers` | `id` | `deposit_ledgers` | `payment_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_ledgers_pay_ledger` | `Autofinex_account_schema.sql` |
| 30 | `acc_ledgers` | `id` | `deposit_receipts` | `payment_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_receipts_pay_ledger` | `Autofinex_account_schema.sql` |
| 31 | `acc_ledgers` | `id` | `finance_settings` | `default_bank_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_fs_default_bank_ledger` | `Autofinex_account_schema.sql` |
| 32 | `acc_ledgers` | `id` | `finance_settings` | `default_cash_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_fs_default_cash_ledger` | `Autofinex_account_schema.sql` |
| 33 | `acc_ledgers` | `id` | `hl_charge_batches` | `payment_ledger_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_hl_charge_batches_pay_ledger` | `Autofinex_account_schema.sql` |
| 34 | `acc_voucher_groups` | `id` | `acc_vouchers` | `voucher_group_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_av_group` | `Autofinex_account_schema.sql` |
| 35 | `acc_voucher_types` | `id` | `acc_voucher_type_fy_counters` | `voucher_type_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_avtfc_voucher_type` | `Autofinex_account_schema.sql` |
| 36 | `acc_voucher_types` | `id` | `acc_vouchers` | `voucher_type_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_av_type` | `Autofinex_account_schema.sql` |
| 37 | `acc_vouchers` | `id` | `acc_bill_references` | `voucher_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_abr_voucher` | `Autofinex_account_schema.sql` |
| 38 | `acc_vouchers` | `id` | `acc_voucher_entries` | `voucher_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ave_voucher` | `Autofinex_account_schema.sql` |
| 39 | `acc_vouchers` | `id` | `bad_debt_records` | `voucher_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_bad_debt_voucher` | `Autofinex_account_schema.sql` |
| 40 | `acc_vouchers` | `id` | `binding_loan_ledgers` | `voucher_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_loans_voucher` | `Autofinex_account_schema.sql` |
| 41 | `acc_vouchers` | `id` | `binding_loan_receipts` | `voucher_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_receipts_voucher` | `Autofinex_account_schema.sql` |
| 42 | `acc_vouchers` | `id` | `deposit_ledgers` | `voucher_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_ledgers_voucher` | `Autofinex_account_schema.sql` |
| 43 | `acc_vouchers` | `id` | `deposit_receipts` | `voucher_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_receipts_voucher` | `Autofinex_account_schema.sql` |
| 44 | `acc_vouchers` | `id` | `hl_charge_batches` | `voucher_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_hl_charge_batches_voucher` | `Autofinex_account_schema.sql` |
| 45 | `acc_vouchers` | `id` | `loan_charge_invoices` | `voucher_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_lci_voucher` | `Autofinex_account_schema.sql` |
| 46 | `addresses` | `id` | `address_history` | `address_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_address_history_address` | `AutoFinex_final_schema.sql` |
| 47 | `addresses` | `id` | `binding_loan_ledgers` | `address_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_loans_address` | `AutoFinex_final_schema.sql` |
| 48 | `addresses` | `id` | `deposit_ledgers` | `address_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_ledgers_address` | `AutoFinex_final_schema.sql` |
| 49 | `addresses` | `id` | `finance_detail` | `address_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_finance_address` | `AutoFinex_final_schema.sql` |
| 50 | `addresses` | `id` | `loan_applications` | `customer_address_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loanapp_customer_address` | `AutoFinex_final_schema.sql` |
| 51 | `addresses` | `id` | `loan_applications` | `guardian_address_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loanapp_guardian_address` | `AutoFinex_final_schema.sql` |
| 52 | `agent_invitations` | `id` | `agent_invitation_redemptions` | `invitation_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_air_invitation` | `AutoFinex_final_schema.sql` |
| 53 | `ai_call_queue_batches` | `id` | `ai_call_queue_items` | `batch_id` | `1:N` | `CASCADE` / `NO ACTION` | `ai_call_queue_items_batch_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 54 | `ai_conversations` | `id` | `ai_customer_memory` | `source_conversation_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_acm_conversation` | `AutoFinex_ai_voice_schema.sql` |
| 55 | `ai_conversations` | `id` | `ai_messages` | `conversation_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_aim_conversation` | `AutoFinex_ai_voice_schema.sql` |
| 56 | `ai_conversations` | `id` | `ai_telecalling_call_logs` | `conversation_id` | `1:N` | `SET NULL` / `NO ACTION` | `ai_telecalling_call_logs_conversation_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 57 | `ai_telecalling_call_logs` | `id` | `ai_call_queue_items` | `call_log_id` | `1:N` | `SET NULL` / `NO ACTION` | `ai_call_queue_items_call_log_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 58 | `ai_telecalling_call_logs` | `id` | `promise_to_pay` | `call_log_id` | `1:N` | `SET NULL` / `NO ACTION` | `promise_to_pay_call_log_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 59 | `ai_telecalling_call_logs` | `id` | `qr_payment_requests` | `call_log_id` | `1:N` | `SET NULL` / `NO ACTION` | `qr_payment_requests_call_log_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 60 | `ai_telecalling_call_logs` | `id` | `voice_call_biometrics` | `call_log_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcb_call_log` | `AutoFinex_ai_voice_schema.sql` |
| 61 | `ai_telecalling_call_logs` | `id` | `voice_call_summaries` | `call_log_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcs_call_log` | `AutoFinex_ai_voice_schema.sql` |
| 62 | `ai_telecalling_call_logs` | `id` | `voice_callbacks` | `call_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcbk_call` | `AutoFinex_ai_voice_schema.sql` |
| 63 | `ai_telecalling_call_logs` | `id` | `voice_contact_suppressions` | `source_call_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcsup_call` | `AutoFinex_ai_voice_schema.sql` |
| 64 | `ai_telecalling_call_logs` | `id` | `voice_customer_memory` | `last_call_log_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcm_last_call` | `AutoFinex_ai_voice_schema.sql` |
| 65 | `ai_telecalling_call_logs` | `id` | `voice_speaker_profiles` | `consent_call_log_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vsp_consent_call` | `AutoFinex_ai_voice_schema.sql` |
| 66 | `ai_telecalling_leads` | `id` | `ai_telecalling_call_logs` | `lead_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_atcl_lead` | `AutoFinex_ai_voice_schema.sql` |
| 67 | `app_payment_methods` | `id` | `auto_debit_mandates` | `payment_method_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_mandate_method` | `AutoFinex_final_schema.sql` |
| 68 | `auto_debit_mandates` | `id` | `auto_debit_execution_logs` | `mandate_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_adel_mandate` | `AutoFinex_final_schema.sql` |
| 69 | `bank_accounts` | `id` | `binding_loan_ledgers` | `bank_account_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_loans_bank_account` | `AutoFinex_final_schema.sql` |
| 70 | `bank_accounts` | `id` | `deposit_ledgers` | `bank_account_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_ledgers_bank_account` | `AutoFinex_final_schema.sql` |
| 71 | `binding_loan_ledgers` | `id` | `binding_loan_receipts` | `binding_loan_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_binding_receipts_loan` | `AutoFinex_final_schema.sql` |
| 72 | `customer_accounts` | `id` | `ai_conversations` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_aic_customer_account` | `AutoFinex_ai_voice_schema.sql` |
| 73 | `customer_accounts` | `id` | `ai_customer_memory` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_acm_account` | `AutoFinex_ai_voice_schema.sql` |
| 74 | `customer_accounts` | `id` | `app_payment_methods` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_apm_account` | `AutoFinex_final_schema.sql` |
| 75 | `customer_accounts` | `id` | `auto_debit_mandates` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_mandate_account` | `AutoFinex_final_schema.sql` |
| 76 | `customer_accounts` | `id` | `documents` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_doc_account` | `AutoFinex_final_schema.sql` |
| 77 | `customer_accounts` | `id` | `loan_applications` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_loanapp_account` | `AutoFinex_final_schema.sql` |
| 78 | `customer_accounts` | `id` | `mob_customers` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_mc_account` | `AutoFinex_final_schema.sql` |
| 79 | `customer_accounts` | `id` | `mobile_down_payment` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_mdp_account` | `AutoFinex_final_schema.sql` |
| 80 | `customer_accounts` | `id` | `notification_settings` | `customer_account_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_notifsettings_account` | `AutoFinex_final_schema.sql` |
| 81 | `customer_accounts` | `id` | `notifications` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_notif_account` | `AutoFinex_final_schema.sql` |
| 82 | `customer_accounts` | `id` | `provider_reviews` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_review_account` | `AutoFinex_final_schema.sql` |
| 83 | `customer_accounts` | `id` | `qr_login_sessions` | `authenticated_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_qls_account` | `AutoFinex_final_schema.sql` |
| 84 | `customer_accounts` | `id` | `referrals` | `referred_customer_account_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_referral_referred` | `AutoFinex_final_schema.sql` |
| 85 | `customer_accounts` | `id` | `referrals` | `referrer_customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_referral_referrer` | `AutoFinex_final_schema.sql` |
| 86 | `customer_accounts` | `id` | `refresh_tokens` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_refresh_tokens_account` | `AutoFinex_final_schema.sql` |
| 87 | `customer_accounts` | `id` | `rewards_ledger` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_rewards_account` | `AutoFinex_final_schema.sql` |
| 88 | `customer_accounts` | `id` | `support_tickets` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ticket_account` | `AutoFinex_final_schema.sql` |
| 89 | `customer_accounts` | `id` | `wishlist` | `customer_account_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_wishlist_account` | `AutoFinex_final_schema.sql` |
| 90 | `customer_agent_assignments` | `id` | `assignment_history` | `assignment_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ah_assignment` | `AutoFinex_final_schema.sql` |
| 91 | `customers` | `id` | `acc_ledgers` | `customer_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_al_customer` | `Autofinex_account_schema.sql` |
| 92 | `customers` | `id` | `acc_vouchers` | `customer_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_av_customer` | `Autofinex_account_schema.sql` |
| 93 | `customers` | `id` | `ai_call_queue_items` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `ai_call_queue_items_customer_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 94 | `customers` | `id` | `ai_conversations` | `customer_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_aic_customer` | `AutoFinex_ai_voice_schema.sql` |
| 95 | `customers` | `id` | `ai_customer_memory` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_acm_customer` | `AutoFinex_ai_voice_schema.sql` |
| 96 | `customers` | `id` | `ai_telecalling_call_logs` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_atcl_customer` | `AutoFinex_ai_voice_schema.sql` |
| 97 | `customers` | `id` | `ai_telecalling_leads` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_atl_customer` | `AutoFinex_ai_voice_schema.sql` |
| 98 | `customers` | `id` | `assignment_history` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ah_customer` | `AutoFinex_final_schema.sql` |
| 99 | `customers` | `id` | `bad_debt_records` | `customer_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_bad_debt_customer` | `AutoFinex_final_schema.sql` |
| 100 | `customers` | `id` | `binding_loan_ledgers` | `customer_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_loans_customer` | `AutoFinex_final_schema.sql` |
| 101 | `customers` | `id` | `contacts` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_contacts_customer` | `AutoFinex_final_schema.sql` |
| 102 | `customers` | `id` | `customer_agent_assignments` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_caa_customer` | `AutoFinex_final_schema.sql` |
| 103 | `customers` | `id` | `customer_live_locations` | `customer_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_cll_customer` | `AutoFinex_final_schema.sql` |
| 104 | `customers` | `id` | `field_posting_items` | `customer_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_field_posting_items_customer` | `AutoFinex_final_schema.sql` |
| 105 | `customers` | `id` | `guardians` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_guardians_customer` | `AutoFinex_final_schema.sql` |
| 106 | `customers` | `id` | `history_entries` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_history_customer` | `AutoFinex_final_schema.sql` |
| 107 | `customers` | `id` | `hl_charge_items` | `customer_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_hl_charge_items_customer` | `AutoFinex_final_schema.sql` |
| 108 | `customers` | `id` | `loan_applications` | `converted_customer_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loanapp_converted_customer` | `AutoFinex_final_schema.sql` |
| 109 | `customers` | `id` | `loan_charge_invoices` | `customer_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_lci_customer` | `Autofinex_account_schema.sql` |
| 110 | `customers` | `id` | `loans` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_loans_customer` | `AutoFinex_final_schema.sql` |
| 111 | `customers` | `id` | `mob_customers` | `customer_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_mc_customer` | `AutoFinex_final_schema.sql` |
| 112 | `customers` | `finance_id, aadhar_id` | `mob_customers` | `finance_id, aadhar_id` | `1:N` | `CASCADE` / `CASCADE` | `fk_mc_finance_aadhar` | `AutoFinex_final_schema.sql` |
| 113 | `customers` | `id` | `mobile_app_payment` | `customer_id` | `1:N` | `NO ACTION` / `NO ACTION` | `mobile_app_payment_customer_id_fkey` | `AutoFinex_final_schema.sql` |
| 114 | `customers` | `id` | `promise_to_pay` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ptp_customer` | `AutoFinex_final_schema.sql` |
| 115 | `customers` | `id` | `qr_payment_requests` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_qpr_customer` | `AutoFinex_final_schema.sql` |
| 116 | `customers` | `id` | `seizing_vehicle` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_seizing_customer` | `AutoFinex_final_schema.sql` |
| 117 | `customers` | `id` | `staff_customer_visits` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_scv_customer` | `AutoFinex_final_schema.sql` |
| 118 | `customers` | `id` | `sub_due` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_subdue_customer` | `AutoFinex_final_schema.sql` |
| 119 | `customers` | `id` | `vehicle_custody_records` | `customer_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_vehicle_custody_customer` | `AutoFinex_final_schema.sql` |
| 120 | `customers` | `id` | `voice_call_biometrics` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcb_customer` | `AutoFinex_ai_voice_schema.sql` |
| 121 | `customers` | `id` | `voice_call_summaries` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcs_customer` | `AutoFinex_ai_voice_schema.sql` |
| 122 | `customers` | `id` | `voice_callbacks` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcbk_customer` | `AutoFinex_ai_voice_schema.sql` |
| 123 | `customers` | `id` | `voice_contact_suppressions` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcsup_customer` | `AutoFinex_ai_voice_schema.sql` |
| 124 | `customers` | `id` | `voice_customer_memory` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcm_customer` | `AutoFinex_ai_voice_schema.sql` |
| 125 | `customers` | `id` | `voice_speaker_profiles` | `customer_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vsp_customer` | `AutoFinex_ai_voice_schema.sql` |
| 126 | `deposit_ledgers` | `id` | `deposit_receipts` | `deposit_ledger_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_deposit_receipts_ledger` | `AutoFinex_final_schema.sql` |
| 127 | `field_posting_batches` | `id` | `field_posting_items` | `batch_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_field_posting_items_batch` | `AutoFinex_final_schema.sql` |
| 128 | `field_posting_items` | `id` | `hl_charge_items` | `released_posting_item_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_hl_charge_items_posting_item` | `AutoFinex_final_schema.sql` |
| 129 | `finance_detail` | `id` | `acc_audit_log` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_aal_finance` | `Autofinex_account_schema.sql` |
| 130 | `finance_detail` | `id` | `acc_bill_references` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_abr_finance` | `Autofinex_account_schema.sql` |
| 131 | `finance_detail` | `id` | `acc_cost_centres` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_acc_finance` | `Autofinex_account_schema.sql` |
| 132 | `finance_detail` | `id` | `acc_financial_years` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_afy_finance` | `Autofinex_account_schema.sql` |
| 133 | `finance_detail` | `id` | `acc_ledger_balances` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_albal_finance` | `Autofinex_account_schema.sql` |
| 134 | `finance_detail` | `id` | `acc_ledger_bank_config` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_albc_finance` | `Autofinex_account_schema.sql` |
| 135 | `finance_detail` | `id` | `acc_ledger_banking` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_alb_finance` | `Autofinex_account_schema.sql` |
| 136 | `finance_detail` | `id` | `acc_ledger_banking_txn_types` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_albtt_finance` | `Autofinex_account_schema.sql` |
| 137 | `finance_detail` | `id` | `acc_ledger_billwise` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_albw_finance` | `Autofinex_account_schema.sql` |
| 138 | `finance_detail` | `id` | `acc_ledger_cheque_books` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_alcb_finance` | `Autofinex_account_schema.sql` |
| 139 | `finance_detail` | `id` | `acc_ledger_groups` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_alg_finance` | `Autofinex_account_schema.sql` |
| 140 | `finance_detail` | `id` | `acc_ledger_loan_config` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_allc_finance` | `Autofinex_account_schema.sql` |
| 141 | `finance_detail` | `id` | `acc_ledger_mailing` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_alm_finance` | `Autofinex_account_schema.sql` |
| 142 | `finance_detail` | `id` | `acc_ledger_statutory` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_als_finance` | `Autofinex_account_schema.sql` |
| 143 | `finance_detail` | `id` | `acc_ledger_tax` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_alt_finance` | `Autofinex_account_schema.sql` |
| 144 | `finance_detail` | `id` | `acc_ledger_tax_config` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_altc_finance` | `Autofinex_account_schema.sql` |
| 145 | `finance_detail` | `id` | `acc_ledger_txn_type_config` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_alttc_finance` | `Autofinex_account_schema.sql` |
| 146 | `finance_detail` | `id` | `acc_ledgers` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_al_finance` | `Autofinex_account_schema.sql` |
| 147 | `finance_detail` | `id` | `acc_voucher_entries` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ave_finance` | `Autofinex_account_schema.sql` |
| 148 | `finance_detail` | `id` | `acc_voucher_groups` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_avg_finance` | `Autofinex_account_schema.sql` |
| 149 | `finance_detail` | `id` | `acc_voucher_type_fy_counters` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_avtfc_finance` | `Autofinex_account_schema.sql` |
| 150 | `finance_detail` | `id` | `acc_voucher_types` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_avt_finance` | `Autofinex_account_schema.sql` |
| 151 | `finance_detail` | `id` | `acc_vouchers` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_av_finance` | `Autofinex_account_schema.sql` |
| 152 | `finance_detail` | `id` | `agent_area_allocations` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_aaa_finance` | `AutoFinex_final_schema.sql` |
| 153 | `finance_detail` | `id` | `agent_invitation_redemptions` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_air_finance` | `AutoFinex_final_schema.sql` |
| 154 | `finance_detail` | `id` | `agent_invitations` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ai_finance` | `AutoFinex_final_schema.sql` |
| 155 | `finance_detail` | `id` | `ai_call_queue_batches` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `ai_call_queue_batches_finance_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 156 | `finance_detail` | `id` | `ai_call_queue_items` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `ai_call_queue_items_finance_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 157 | `finance_detail` | `id` | `ai_conversations` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_aic_finance` | `AutoFinex_ai_voice_schema.sql` |
| 158 | `finance_detail` | `id` | `ai_settings` | `finance_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_ais_finance` | `AutoFinex_ai_voice_schema.sql` |
| 159 | `finance_detail` | `id` | `ai_telecalling_call_logs` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_atcl_finance` | `AutoFinex_ai_voice_schema.sql` |
| 160 | `finance_detail` | `id` | `ai_telecalling_leads` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_atl_finance` | `AutoFinex_ai_voice_schema.sql` |
| 161 | `finance_detail` | `id` | `ai_voice_usage_monthly` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_avum_finance` | `AutoFinex_ai_voice_schema.sql` |
| 162 | `finance_detail` | `id` | `assignment_history` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ah_finance` | `AutoFinex_final_schema.sql` |
| 163 | `finance_detail` | `id` | `bad_debt_records` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_bad_debt_finance` | `AutoFinex_final_schema.sql` |
| 164 | `finance_detail` | `id` | `bank_accounts` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_bank_accounts_finance` | `AutoFinex_final_schema.sql` |
| 165 | `finance_detail` | `id` | `binding_loan_ledgers` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_binding_loans_finance` | `AutoFinex_final_schema.sql` |
| 166 | `finance_detail` | `id` | `binding_loan_receipts` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_binding_receipts_finance` | `AutoFinex_final_schema.sql` |
| 167 | `finance_detail` | `id` | `cash_variance_records` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_cvr_finance` | `AutoFinex_final_schema.sql` |
| 168 | `finance_detail` | `id` | `contacts` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_contacts_finance` | `AutoFinex_final_schema.sql` |
| 169 | `finance_detail` | `id` | `customer_agent_assignments` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_caa_finance` | `AutoFinex_final_schema.sql` |
| 170 | `finance_detail` | `id` | `customers` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_customers_finance` | `AutoFinex_final_schema.sql` |
| 171 | `finance_detail` | `id` | `deposit_ledgers` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_deposit_ledgers_finance` | `AutoFinex_final_schema.sql` |
| 172 | `finance_detail` | `id` | `deposit_receipts` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_deposit_receipts_finance` | `AutoFinex_final_schema.sql` |
| 173 | `finance_detail` | `id` | `field_posting_batches` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_field_posting_batches_finance` | `AutoFinex_final_schema.sql` |
| 174 | `finance_detail` | `id` | `field_posting_items` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_field_posting_items_finance` | `AutoFinex_final_schema.sql` |
| 175 | `finance_detail` | `id` | `finance_bank_accounts` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_fba_finance` | `AutoFinex_final_schema.sql` |
| 176 | `finance_detail` | `id` | `finance_branding_assets` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_fba_finance` | `AutoFinex_final_schema.sql` |
| 177 | `finance_detail` | `id` | `finance_settings` | `finance_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_fs_finance` | `AutoFinex_final_schema.sql` |
| 178 | `finance_detail` | `id` | `godowns` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_godown_finance` | `AutoFinex_final_schema.sql` |
| 179 | `finance_detail` | `id` | `gst_document_counters` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_gdc_finance` | `Autofinex_account_schema.sql` |
| 180 | `finance_detail` | `id` | `guardians` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_guardians_finance` | `AutoFinex_final_schema.sql` |
| 181 | `finance_detail` | `id` | `history_entries` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_history_finance` | `AutoFinex_final_schema.sql` |
| 182 | `finance_detail` | `id` | `hl_charge_batches` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_hl_charge_batches_finance` | `AutoFinex_final_schema.sql` |
| 183 | `finance_detail` | `id` | `hl_charge_items` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_hl_charge_items_finance` | `AutoFinex_final_schema.sql` |
| 184 | `finance_detail` | `id` | `idempotency_keys` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_idem_finance` | `AutoFinex_final_schema.sql` |
| 185 | `finance_detail` | `id` | `loan_applications` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loanapp_finance` | `AutoFinex_final_schema.sql` |
| 186 | `finance_detail` | `id` | `loan_charge_invoice_items` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_lcii_finance` | `Autofinex_account_schema.sql` |
| 187 | `finance_detail` | `id` | `loan_charge_invoices` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_lci_finance` | `Autofinex_account_schema.sql` |
| 188 | `finance_detail` | `id` | `loans` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loans_finance` | `AutoFinex_final_schema.sql` |
| 189 | `finance_detail` | `id` | `mobile_app_payment` | `finance_id` | `1:N` | `NO ACTION` / `NO ACTION` | `mobile_app_payment_finance_id_fkey` | `AutoFinex_final_schema.sql` |
| 190 | `finance_detail` | `id` | `mobile_down_payment` | `finance_id` | `1:N` | `NO ACTION` / `NO ACTION` | `fk_mdp_finance` | `AutoFinex_final_schema.sql` |
| 191 | `finance_detail` | `id` | `ocr_batches` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `ocr_batches_finance_id_fkey` | `AutoFinex_final_schema.sql` |
| 192 | `finance_detail` | `id` | `ocr_jobs` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `ocr_jobs_finance_id_fkey` | `AutoFinex_final_schema.sql` |
| 193 | `finance_detail` | `id` | `office_expenses` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `office_expenses_ibfk_1` | `AutoFinex_final_schema.sql` |
| 194 | `finance_detail` | `id` | `owner_referrals` | `referred_finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_oref_referred_finance` | `AutoFinex_final_schema.sql` |
| 195 | `finance_detail` | `id` | `owner_rewards_ledger` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_orl_finance` | `AutoFinex_final_schema.sql` |
| 196 | `finance_detail` | `id` | `promise_to_pay` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ptp_finance` | `AutoFinex_final_schema.sql` |
| 197 | `finance_detail` | `id` | `provider_reviews` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_review_finance` | `AutoFinex_final_schema.sql` |
| 198 | `finance_detail` | `id` | `qr_payment_requests` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_qpr_finance` | `AutoFinex_final_schema.sql` |
| 199 | `finance_detail` | `id` | `recent_activity` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `recent_activity_finance_id_fkey` | `AutoFinex_final_schema.sql` |
| 200 | `finance_detail` | `id` | `roles` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_roles_finance` | `AutoFinex_final_schema.sql` |
| 201 | `finance_detail` | `id` | `rsp_bank_master` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_rsp_finance` | `AutoFinex_final_schema.sql` |
| 202 | `finance_detail` | `id` | `seizing_vehicle` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_seizing_finance` | `AutoFinex_final_schema.sql` |
| 203 | `finance_detail` | `id` | `staff_payroll_records` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_spr_finance` | `AutoFinex_final_schema.sql` |
| 204 | `finance_detail` | `id` | `staff_salary_advances` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ssa_finance` | `AutoFinex_final_schema.sql` |
| 205 | `finance_detail` | `id` | `staff_salary_structures` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_sss_finance` | `AutoFinex_final_schema.sql` |
| 206 | `finance_detail` | `id` | `sub_due` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_subdue_finance` | `AutoFinex_final_schema.sql` |
| 207 | `finance_detail` | `id` | `support_tickets` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ticket_finance` | `AutoFinex_final_schema.sql` |
| 208 | `finance_detail` | `id` | `tenant_document_counters` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_tdc_finance` | `AutoFinex_final_schema.sql` |
| 209 | `finance_detail` | `id` | `user_allowed_companies` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_uac_finance` | `AutoFinex_final_schema.sql` |
| 210 | `finance_detail` | `id` | `users_details` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_users_details_finance` | `AutoFinex_final_schema.sql` |
| 211 | `finance_detail` | `id` | `vehicle_assured` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vehicle_assured_finance` | `AutoFinex_final_schema.sql` |
| 212 | `finance_detail` | `id` | `vehicle_custody_records` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vehicle_custody_finance` | `AutoFinex_final_schema.sql` |
| 213 | `finance_detail` | `id` | `vehicle_detail` | `finance_id` | `1:N` | `NO ACTION` / `NO ACTION` | `fk_vehicle_finance` | `AutoFinex_final_schema.sql` |
| 214 | `finance_detail` | `id` | `vehicle_expenses` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_expenses_finance` | `AutoFinex_final_schema.sql` |
| 215 | `finance_detail` | `id` | `vehicle_media` | `finance_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_media_finance` | `AutoFinex_final_schema.sql` |
| 216 | `finance_detail` | `id` | `voice_call_biometrics` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcb_finance` | `AutoFinex_ai_voice_schema.sql` |
| 217 | `finance_detail` | `id` | `voice_call_summaries` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcs_finance` | `AutoFinex_ai_voice_schema.sql` |
| 218 | `finance_detail` | `id` | `voice_callbacks` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcbk_finance` | `AutoFinex_ai_voice_schema.sql` |
| 219 | `finance_detail` | `id` | `voice_contact_suppressions` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcsup_finance` | `AutoFinex_ai_voice_schema.sql` |
| 220 | `finance_detail` | `id` | `voice_customer_memory` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vcm_finance` | `AutoFinex_ai_voice_schema.sql` |
| 221 | `finance_detail` | `id` | `voice_outbox_events` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_voe_finance` | `AutoFinex_ai_voice_schema.sql` |
| 222 | `finance_detail` | `id` | `voice_speaker_profiles` | `finance_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vsp_finance` | `AutoFinex_ai_voice_schema.sql` |
| 223 | `godowns` | `id` | `finance_settings` | `default_seizing_godown_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_fs_default_seizing_godown` | `AutoFinex_final_schema.sql` |
| 224 | `godowns` | `id` | `seizing_vehicle` | `godown_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_seizing_godown` | `AutoFinex_final_schema.sql` |
| 225 | `hl_charge_batches` | `id` | `hl_charge_items` | `batch_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_hl_charge_items_batch` | `AutoFinex_final_schema.sql` |
| 226 | `loan_applications` | `id` | `loan_application_stage_history` | `loan_application_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_lash_app` | `AutoFinex_final_schema.sql` |
| 227 | `loan_applications` | `id` | `loan_cancellations` | `loan_application_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_cancel_loanapp` | `AutoFinex_final_schema.sql` |
| 228 | `loan_applications` | `id` | `loan_terms_agreements` | `loan_application_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_terms_loanapp` | `AutoFinex_final_schema.sql` |
| 229 | `loan_applications` | `id` | `mobile_down_payment` | `loan_application_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_mdp_loanapp` | `AutoFinex_final_schema.sql` |
| 230 | `loan_charge_invoices` | `id` | `loan_charge_invoice_items` | `invoice_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_lcii_invoice` | `Autofinex_account_schema.sql` |
| 231 | `loan_charge_invoices` | `id` | `loan_charge_invoices` | `credit_note_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_lci_credit_note` | `Autofinex_account_schema.sql` |
| 232 | `loan_charge_invoices` | `id` | `loan_charge_invoices` | `original_invoice_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_lci_original_invoice` | `Autofinex_account_schema.sql` |
| 233 | `loan_charge_invoices` | `id` | `loans` | `fee_tax_invoice_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loans_fee_tax_invoice` | `Autofinex_account_schema.sql` |
| 234 | `loan_charge_invoices` | `id` | `payments` | `bill_of_supply_invoice_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_payments_bos_invoice` | `Autofinex_account_schema.sql` |
| 235 | `loans` | `id` | `acc_ledger_loan_config` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_allc_loan` | `Autofinex_account_schema.sql` |
| 236 | `loans` | `id` | `acc_vouchers` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_av_loan` | `Autofinex_account_schema.sql` |
| 237 | `loans` | `id` | `ai_call_queue_items` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `ai_call_queue_items_loan_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 238 | `loans` | `id` | `ai_telecalling_call_logs` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `ai_telecalling_call_logs_loan_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 239 | `loans` | `id` | `ai_telecalling_leads` | `loan_id` | `1:N` | `CASCADE` / `NO ACTION` | `ai_telecalling_leads_loan_id_fkey` | `AutoFinex_ai_voice_schema.sql` |
| 240 | `loans` | `id` | `auto_debit_execution_logs` | `loan_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_adel_loan` | `AutoFinex_final_schema.sql` |
| 241 | `loans` | `id` | `auto_debit_mandates` | `loan_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_mandate_loan` | `AutoFinex_final_schema.sql` |
| 242 | `loans` | `id` | `bad_debt_records` | `loan_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_bad_debt_loan` | `AutoFinex_final_schema.sql` |
| 243 | `loans` | `id` | `delivery_checklist` | `loan_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_checklist_loan` | `AutoFinex_final_schema.sql` |
| 244 | `loans` | `id` | `documents` | `loan_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_doc_loan` | `AutoFinex_final_schema.sql` |
| 245 | `loans` | `id` | `field_posting_items` | `loan_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_field_posting_items_loan` | `AutoFinex_final_schema.sql` |
| 246 | `loans` | `id` | `hl_charge_items` | `loan_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_hl_charge_items_loan` | `AutoFinex_final_schema.sql` |
| 247 | `loans` | `id` | `loan_applications` | `converted_loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loanapp_converted_loan` | `AutoFinex_final_schema.sql` |
| 248 | `loans` | `id` | `loan_cancellations` | `loan_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_cancel_loan` | `AutoFinex_final_schema.sql` |
| 249 | `loans` | `id` | `loan_charge_invoices` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_lci_loan` | `Autofinex_account_schema.sql` |
| 250 | `loans` | `id` | `loan_terms_agreements` | `loan_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_terms_loan` | `AutoFinex_final_schema.sql` |
| 251 | `loans` | `id` | `penalties` | `loan_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_penalty_loan` | `AutoFinex_final_schema.sql` |
| 252 | `loans` | `id` | `promise_to_pay` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_ptp_loan` | `AutoFinex_final_schema.sql` |
| 253 | `loans` | `id` | `provider_reviews` | `loan_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_review_loan` | `AutoFinex_final_schema.sql` |
| 254 | `loans` | `id` | `qr_payment_requests` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_qpr_loan` | `AutoFinex_final_schema.sql` |
| 255 | `loans` | `id` | `vehicle_custody_records` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vehicle_custody_loan` | `AutoFinex_final_schema.sql` |
| 256 | `loans` | `id` | `voice_call_summaries` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcs_loan` | `AutoFinex_ai_voice_schema.sql` |
| 257 | `loans` | `id` | `voice_callbacks` | `loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcbk_loan` | `AutoFinex_ai_voice_schema.sql` |
| 258 | `loans` | `id` | `voice_customer_memory` | `active_loan_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcm_loan` | `AutoFinex_ai_voice_schema.sql` |
| 259 | `mobile_app_payment` | `id` | `payments` | `mobile_app_payment_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_payments_mobile_app_payment` | `AutoFinex_final_schema.sql` |
| 260 | `mobile_app_payment` | `id` | `penalties` | `settled_payment_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_penalty_settled_payment` | `AutoFinex_final_schema.sql` |
| 261 | `mobile_app_payment` | `id` | `receipts` | `app_payment_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_receipt_app_payment` | `AutoFinex_final_schema.sql` |
| 262 | `mobile_app_payment` | `id` | `sub_due` | `mobile_app_payment_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_subdue_mobile_app_payment` | `AutoFinex_final_schema.sql` |
| 263 | `mobile_down_payment` | `id` | `receipts` | `down_payment_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_receipt_down_payment` | `AutoFinex_final_schema.sql` |
| 264 | `ocr_batches` | `id` | `ocr_jobs` | `batch_id` | `1:N` | `CASCADE` / `NO ACTION` | `ocr_jobs_batch_id_fkey` | `AutoFinex_final_schema.sql` |
| 265 | `owner` | `id` | `agent_invitation_redemptions` | `invited_by_owner_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_air_invited_by_owner` | `AutoFinex_final_schema.sql` |
| 266 | `owner` | `id` | `agent_invitations` | `invited_by_owner_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_ai_invited_by_owner` | `AutoFinex_final_schema.sql` |
| 267 | `owner` | `id` | `ai_voice_usage_monthly` | `owner_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_avum_owner` | `AutoFinex_ai_voice_schema.sql` |
| 268 | `owner` | `id` | `finance_detail` | `owner_id` | `1:N` | `NO ACTION` / `NO ACTION` | `fk_finance_owner` | `AutoFinex_final_schema.sql` |
| 269 | `owner` | `id` | `godowns` | `owner_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_godown_owner` | `AutoFinex_final_schema.sql` |
| 270 | `owner` | `id` | `owner` | `referred_by_owner_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_owner_referred_by` | `AutoFinex_final_schema.sql` |
| 271 | `owner` | `id` | `owner_addons` | `owner_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_oa_owner` | `AutoFinex_final_schema.sql` |
| 272 | `owner` | `id` | `owner_features` | `owner_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_of_owner` | `AutoFinex_final_schema.sql` |
| 273 | `owner` | `id` | `owner_referrals` | `referred_owner_id` | `1:1` | `SET NULL` / `NO ACTION` | `fk_oref_referred` | `AutoFinex_final_schema.sql` |
| 274 | `owner` | `id` | `owner_referrals` | `referrer_owner_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_oref_referrer` | `AutoFinex_final_schema.sql` |
| 275 | `owner` | `id` | `owner_rewards_ledger` | `owner_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_orl_owner` | `AutoFinex_final_schema.sql` |
| 276 | `owner` | `id` | `owner_subscriptions` | `owner_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_osub_owner` | `AutoFinex_final_schema.sql` |
| 277 | `owner` | `id` | `owner_whatsapp_settings` | `owner_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_ows_owner` | `AutoFinex_final_schema.sql` |
| 278 | `owner` | `id` | `roles` | `created_by_owner_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_roles_created_by_owner` | `AutoFinex_final_schema.sql` |
| 279 | `owner` | `id` | `roles` | `updated_by_owner_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_roles_updated_by_owner` | `AutoFinex_final_schema.sql` |
| 280 | `owner_addons` | `id` | `owner_rewards_ledger` | `owner_addon_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_orl_owner_addon` | `AutoFinex_final_schema.sql` |
| 281 | `owner_referrals` | `id` | `owner_rewards_ledger` | `referral_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_orl_referral` | `AutoFinex_final_schema.sql` |
| 282 | `owner_subscriptions` | `id` | `owner_addons` | `subscription_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_oa_subscription` | `AutoFinex_final_schema.sql` |
| 283 | `owner_subscriptions` | `id` | `owner_referrals` | `applied_subscription_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_oref_subscription` | `AutoFinex_final_schema.sql` |
| 284 | `payments` | `id` | `acc_vouchers` | `payment_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_av_payment` | `Autofinex_account_schema.sql` |
| 285 | `payments` | `id` | `auto_debit_execution_logs` | `payment_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_adel_payment` | `AutoFinex_final_schema.sql` |
| 286 | `payments` | `id` | `field_posting_items` | `payment_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_field_posting_items_payment` | `AutoFinex_final_schema.sql` |
| 287 | `payments` | `id` | `loan_charge_invoices` | `payment_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_lci_payment` | `Autofinex_account_schema.sql` |
| 288 | `payments` | `id` | `promise_to_pay` | `verified_payment_id` | `1:N` | `SET NULL` / `NO ACTION` | `promise_to_pay_verified_payment_id_fkey` | `AutoFinex_final_schema.sql` |
| 289 | `payments` | `id` | `qr_payment_requests` | `payment_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_qpr_payment` | `AutoFinex_final_schema.sql` |
| 290 | `permissions` | `code` | `role_permissions` | `permission_code` | `1:N` | `CASCADE` / `CASCADE` | `fk_rp_permission` | `AutoFinex_final_schema.sql` |
| 291 | `promise_to_pay` | `id` | `ai_telecalling_leads` | `ptp_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_atl_ptp` | `AutoFinex_ai_voice_schema.sql` |
| 292 | `promise_to_pay` | `id` | `field_posting_items` | `ptp_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_field_posting_items_ptp` | `AutoFinex_final_schema.sql` |
| 293 | `promise_to_pay` | `id` | `ptp_follow_ups` | `ptp_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_pfu_ptp` | `AutoFinex_final_schema.sql` |
| 294 | `promise_to_pay` | `id` | `voice_call_summaries` | `ptp_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcs_ptp` | `AutoFinex_ai_voice_schema.sql` |
| 295 | `referral_campaigns` | `id` | `owner_referrals` | `campaign_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_oref_campaign` | `AutoFinex_final_schema.sql` |
| 296 | `referral_campaigns` | `id` | `owner_rewards_ledger` | `campaign_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_orl_campaign` | `AutoFinex_final_schema.sql` |
| 297 | `roles` | `id` | `agent_invitations` | `assigned_role_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_ai_assigned_role` | `AutoFinex_final_schema.sql` |
| 298 | `roles` | `id` | `finance_settings` | `default_staff_role_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_fs_default_staff_role` | `AutoFinex_final_schema.sql` |
| 299 | `roles` | `id` | `role_permissions` | `role_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_rp_role` | `AutoFinex_final_schema.sql` |
| 300 | `roles` | `id` | `user_allowed_companies` | `role_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_uac_role` | `AutoFinex_final_schema.sql` |
| 301 | `seizing_vehicle` | `id` | `field_posting_items` | `seizing_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_field_posting_items_seizing` | `AutoFinex_final_schema.sql` |
| 302 | `subscription_plans` | `id` | `owner_subscriptions` | `plan_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_osub_plan` | `AutoFinex_final_schema.sql` |
| 303 | `subscription_plans` | `id` | `plan_features` | `plan_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_pf_plan` | `AutoFinex_final_schema.sql` |
| 304 | `system_features` | `code` | `owner_addons` | `addon_code` | `1:N` | `NO ACTION` / `CASCADE` | `fk_oa_addon_code` | `AutoFinex_final_schema.sql` |
| 305 | `system_features` | `code` | `owner_features` | `feature_code` | `1:N` | `RESTRICT` / `CASCADE` | `fk_of_feature` | `AutoFinex_final_schema.sql` |
| 306 | `system_features` | `code` | `plan_features` | `feature_code` | `1:N` | `RESTRICT` / `CASCADE` | `fk_pf_feature` | `AutoFinex_final_schema.sql` |
| 307 | `users` | `id` | `agent_area_allocations` | `allocated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_aaa_allocated_by` | `AutoFinex_final_schema.sql` |
| 308 | `users` | `id` | `agent_area_allocations` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_aaa_user` | `AutoFinex_final_schema.sql` |
| 309 | `users` | `id` | `agent_invitation_redemptions` | `invited_by_user_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_air_invited_by_user` | `AutoFinex_final_schema.sql` |
| 310 | `users` | `id` | `agent_invitation_redemptions` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_air_user` | `AutoFinex_final_schema.sql` |
| 311 | `users` | `id` | `agent_invitations` | `invited_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_ai_invited_by` | `AutoFinex_final_schema.sql` |
| 312 | `users` | `id` | `agent_invitations` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ai_user` | `AutoFinex_final_schema.sql` |
| 313 | `users` | `id` | `agent_locations` | `user_id` | `1:1` | `CASCADE` / `NO ACTION` | `fk_al_user` | `AutoFinex_final_schema.sql` |
| 314 | `users` | `id` | `agent_login_sessions` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_als_user` | `AutoFinex_final_schema.sql` |
| 315 | `users` | `id` | `ai_conversations` | `user_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_aic_user` | `AutoFinex_ai_voice_schema.sql` |
| 316 | `users` | `id` | `ai_settings` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_ais_updated_by` | `AutoFinex_ai_voice_schema.sql` |
| 317 | `users` | `id` | `ai_telecalling_call_logs` | `called_by_user_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_atcl_user` | `AutoFinex_ai_voice_schema.sql` |
| 318 | `users` | `id` | `ai_telecalling_leads` | `assigned_agent_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_atl_agent` | `AutoFinex_ai_voice_schema.sql` |
| 319 | `users` | `id` | `assignment_history` | `changed_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_ah_changed_by` | `AutoFinex_final_schema.sql` |
| 320 | `users` | `id` | `assignment_history` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ah_agent` | `AutoFinex_final_schema.sql` |
| 321 | `users` | `id` | `bad_debt_records` | `approved_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_bad_debt_approved_by` | `AutoFinex_final_schema.sql` |
| 322 | `users` | `id` | `bad_debt_records` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_bad_debt_created_by` | `AutoFinex_final_schema.sql` |
| 323 | `users` | `id` | `bad_debt_records` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_bad_debt_updated_by` | `AutoFinex_final_schema.sql` |
| 324 | `users` | `id` | `bank_accounts` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_bank_accounts_created_by` | `AutoFinex_final_schema.sql` |
| 325 | `users` | `id` | `binding_loan_ledgers` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_loans_created_by` | `AutoFinex_final_schema.sql` |
| 326 | `users` | `id` | `binding_loan_ledgers` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_loans_updated_by` | `AutoFinex_final_schema.sql` |
| 327 | `users` | `id` | `binding_loan_receipts` | `collected_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_receipts_collected_by` | `AutoFinex_final_schema.sql` |
| 328 | `users` | `id` | `binding_loan_receipts` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_binding_receipts_updated_by` | `AutoFinex_final_schema.sql` |
| 329 | `users` | `id` | `cash_variance_records` | `agent_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_cvr_agent` | `AutoFinex_final_schema.sql` |
| 330 | `users` | `id` | `cash_variance_records` | `verified_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_cvr_verified_by` | `AutoFinex_final_schema.sql` |
| 331 | `users` | `id` | `customer_agent_assignments` | `agent_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_caa_agent` | `AutoFinex_final_schema.sql` |
| 332 | `users` | `id` | `customer_agent_assignments` | `assigned_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_caa_assigned_by` | `AutoFinex_final_schema.sql` |
| 333 | `users` | `id` | `deposit_ledgers` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_ledgers_created_by` | `AutoFinex_final_schema.sql` |
| 334 | `users` | `id` | `deposit_ledgers` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_ledgers_updated_by` | `AutoFinex_final_schema.sql` |
| 335 | `users` | `id` | `deposit_receipts` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_receipts_created_by` | `AutoFinex_final_schema.sql` |
| 336 | `users` | `id` | `deposit_receipts` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_deposit_receipts_updated_by` | `AutoFinex_final_schema.sql` |
| 337 | `users` | `id` | `field_posting_batches` | `agent_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_field_posting_batches_agent` | `AutoFinex_final_schema.sql` |
| 338 | `users` | `id` | `field_posting_batches` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_field_posting_batches_created_by` | `AutoFinex_final_schema.sql` |
| 339 | `users` | `id` | `field_posting_batches` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_field_posting_batches_updated_by` | `AutoFinex_final_schema.sql` |
| 340 | `users` | `id` | `finance_detail` | `disclaimer_accepted_by_user_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_fd_disclaimer_accepted_by_user` | `AutoFinex_final_schema.sql` |
| 341 | `users` | `id` | `finance_settings` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_fs_updated_by` | `AutoFinex_final_schema.sql` |
| 342 | `users` | `id` | `hl_charge_batches` | `agent_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_hl_charge_batches_agent` | `AutoFinex_final_schema.sql` |
| 343 | `users` | `id` | `hl_charge_batches` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_hl_charge_batches_created_by` | `AutoFinex_final_schema.sql` |
| 344 | `users` | `id` | `hl_charge_batches` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_hl_charge_batches_updated_by` | `AutoFinex_final_schema.sql` |
| 345 | `users` | `id` | `loan_application_stage_history` | `changed_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_lash_changed_by` | `AutoFinex_final_schema.sql` |
| 346 | `users` | `id` | `loan_applications` | `approved_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loanapp_approved_by` | `AutoFinex_final_schema.sql` |
| 347 | `users` | `id` | `loan_applications` | `assigned_to_user_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loanapp_assigned_user` | `AutoFinex_final_schema.sql` |
| 348 | `users` | `id` | `loan_applications` | `entered_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loanapp_entered_by` | `AutoFinex_final_schema.sql` |
| 349 | `users` | `id` | `loan_charge_invoices` | `cancelled_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_lci_cancelled_by` | `Autofinex_account_schema.sql` |
| 350 | `users` | `id` | `loan_charge_invoices` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_lci_created_by` | `Autofinex_account_schema.sql` |
| 351 | `users` | `id` | `ocr_batches` | `created_by_user_id` | `1:N` | `SET NULL` / `NO ACTION` | `ocr_batches_created_by_user_id_fkey` | `AutoFinex_final_schema.sql` |
| 352 | `users` | `id` | `payments` | `approved_by_id` | `1:N` | `SET NULL` / `NO ACTION` | `payments_approved_by_id_fkey` | `AutoFinex_final_schema.sql` |
| 353 | `users` | `id` | `payments` | `collected_by_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_payments_collected_by_user` | `AutoFinex_final_schema.sql` |
| 354 | `users` | `id` | `promise_to_pay` | `user_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_ptp_agent` | `AutoFinex_final_schema.sql` |
| 355 | `users` | `id` | `ptp_follow_ups` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_pfu_user` | `AutoFinex_final_schema.sql` |
| 356 | `users` | `id` | `qr_login_sessions` | `authenticated_user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_qls_user` | `AutoFinex_final_schema.sql` |
| 357 | `users` | `id` | `qr_payment_requests` | `agent_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_qpr_agent` | `AutoFinex_final_schema.sql` |
| 358 | `users` | `id` | `refresh_tokens` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_refresh_tokens_user` | `AutoFinex_final_schema.sql` |
| 359 | `users` | `id` | `roles` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_roles_created_by` | `AutoFinex_final_schema.sql` |
| 360 | `users` | `id` | `roles` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_roles_updated_by` | `AutoFinex_final_schema.sql` |
| 361 | `users` | `id` | `staff_customer_visits` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_scv_user` | `AutoFinex_final_schema.sql` |
| 362 | `users` | `id` | `staff_payroll_records` | `processed_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_spr_processed_by` | `AutoFinex_final_schema.sql` |
| 363 | `users` | `id` | `staff_payroll_records` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_spr_user` | `AutoFinex_final_schema.sql` |
| 364 | `users` | `id` | `staff_salary_advances` | `approved_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_ssa_approved_by` | `AutoFinex_final_schema.sql` |
| 365 | `users` | `id` | `staff_salary_advances` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_ssa_user` | `AutoFinex_final_schema.sql` |
| 366 | `users` | `id` | `staff_salary_structures` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_sss_user` | `AutoFinex_final_schema.sql` |
| 367 | `users` | `id` | `sub_due` | `approved_by_id` | `1:N` | `SET NULL` / `NO ACTION` | `sub_due_approved_by_id_fkey` | `AutoFinex_final_schema.sql` |
| 368 | `users` | `id` | `support_tickets` | `assigned_to` | `1:N` | `SET NULL` / `NO ACTION` | `fk_ticket_staff` | `AutoFinex_final_schema.sql` |
| 369 | `users` | `id` | `support_tickets` | `resolved_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_ticket_resolved_by` | `AutoFinex_final_schema.sql` |
| 370 | `users` | `id` | `user_allowed_companies` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_uac_user` | `AutoFinex_final_schema.sql` |
| 371 | `users` | `id` | `users_details` | `user_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_users_details_user` | `AutoFinex_final_schema.sql` |
| 372 | `users` | `id` | `vehicle_assured` | `created_by` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_vehicle_assured_created_by` | `AutoFinex_final_schema.sql` |
| 373 | `users` | `id` | `vehicle_custody_records` | `created_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vehicle_custody_created_by` | `AutoFinex_final_schema.sql` |
| 374 | `users` | `id` | `vehicle_custody_records` | `updated_by` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vehicle_custody_updated_by` | `AutoFinex_final_schema.sql` |
| 375 | `users` | `id` | `voice_contact_suppressions` | `lifted_by_user_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcsup_lifted_by` | `AutoFinex_ai_voice_schema.sql` |
| 376 | `vehicle_detail` | `id` | `acc_cost_centres` | `vehicle_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_acc_vehicle` | `Autofinex_account_schema.sql` |
| 377 | `vehicle_detail` | `id` | `acc_ledgers` | `vehicle_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_al_vehicle` | `Autofinex_account_schema.sql` |
| 378 | `vehicle_detail` | `id` | `acc_vouchers` | `vehicle_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_av_vehicle` | `Autofinex_account_schema.sql` |
| 379 | `vehicle_detail` | `id` | `customers` | `vehicle_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_customers_vehicle` | `AutoFinex_final_schema.sql` |
| 380 | `vehicle_detail` | `id` | `loan_applications` | `vehicle_detail_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_loanapp_vehicle` | `AutoFinex_final_schema.sql` |
| 381 | `vehicle_detail` | `id` | `loans` | `vehicle_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_loans_vehicle` | `AutoFinex_final_schema.sql` |
| 382 | `vehicle_detail` | `id` | `seizing_vehicle` | `vehicle_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_seizing_vehicle` | `AutoFinex_final_schema.sql` |
| 383 | `vehicle_detail` | `id` | `vehicle_assured` | `vehicle_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_vehicle_assured_vehicle` | `AutoFinex_final_schema.sql` |
| 384 | `vehicle_detail` | `id` | `vehicle_custody_records` | `vehicle_id` | `1:N` | `RESTRICT` / `NO ACTION` | `fk_vehicle_custody_vehicle` | `AutoFinex_final_schema.sql` |
| 385 | `vehicle_detail` | `id` | `vehicle_expenses` | `vehicle_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_expenses_vehicle` | `AutoFinex_final_schema.sql` |
| 386 | `vehicle_detail` | `id` | `vehicle_media` | `vehicle_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_media_vehicle` | `AutoFinex_final_schema.sql` |
| 387 | `vehicle_detail` | `id` | `wishlist` | `vehicle_detail_id` | `1:N` | `CASCADE` / `NO ACTION` | `fk_wishlist_vehicle` | `AutoFinex_final_schema.sql` |
| 388 | `vehicle_expenses` | `id` | `acc_vouchers` | `vehicle_expense_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_av_vehicle_expense` | `Autofinex_account_schema.sql` |
| 389 | `vehicle_info` | `id` | `vehicle_detail` | `vehicle_info_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vehicle_info` | `AutoFinex_final_schema.sql` |
| 390 | `voice_callbacks` | `finance_id, id` | `voice_callbacks` | `finance_id, superseded_by_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcbk_superseded` | `AutoFinex_ai_voice_schema.sql` |
| 391 | `voice_speaker_profiles` | `finance_id, id` | `voice_call_biometrics` | `finance_id, matched_profile_id` | `1:N` | `SET NULL` / `NO ACTION` | `fk_vcb_profile` | `AutoFinex_ai_voice_schema.sql` |

---

## 7. Logical / Polymorphic Relationships Without Explicit DB Foreign Keys (`[Inferred]` — 18 Entries)

> **Strict Warning:** None of the relationships below are enforced by PostgreSQL `FOREIGN KEY` constraints. Application code and database functions/triggers MUST enforce referential integrity and tenant ownership.

| Child Table | Column | Logical Parent Table | Logical Parent Column | Rel Type | Notes |
|---|---|---|---|---|---|
| `payments` | `customer_id` (`uuid NOT NULL`) | `customers` | `id` | `1:N` | `[Inferred]` Critical: No DB-level FK exists on `payments.customer_id`; enforced by `fn_process_customer_payment()`, RLS, and application queries. |
| `payments` | `finance_id` (`uuid`) | `finance_detail` | `id` | `1:N` | `[Inferred]` No DB-level FK exists; tenant scoping enforced in functions, RLS, and backend routes. |
| `payments` | `voucher_id` (`uuid`) | `acc_vouchers` | `id` | `1:1 / 1:N` | `[Inferred]` Links posted EMI payment to double-entry receipt voucher (no DB-level FK). |
| `payments` | `collection_id` (`uuid`) | *External / Legacy* | — | `—` | `[Inferred]` Unconstrained UUID column; no target table defined in the 3 schema files. |
| `sub_due` | `payment_id` (`uuid NOT NULL`) | `payments` | `id` | `1:N` | `[Inferred]` Critical: Parent EMI row referenced by `trg_sub_due_pi_sync` and `trg_sub_due_parent_status_sync`, but lacks an explicit DB FK constraint. |
| `loans` | `disbursement_voucher_id` (`uuid`) | `acc_vouchers` | `id` | `1:1` | `[Inferred]` Links loan origination to double-entry disbursement voucher (no DB-level FK). |
| `loan_applications` | `payment_id` (`uuid`) | `mobile_down_payment` | `id` | `1:1` | `[Inferred]` Reverse link exists via `mobile_down_payment.loan_application_id`; `loan_applications.payment_id` itself has no DB FK. |
| `owner` | `active_subscription_id` (`uuid`) | `owner_subscriptions` | `id` | `1:1` | `[Inferred]` Circular pointer updated by `activate_owner_subscription()` and joined in `v_owner_subscription_status` (no DB FK to avoid cycle). |
| `owner_subscriptions` | `referral_id` (`uuid`) | `owner_referrals` | `id` | `1:1` | `[Inferred]` Reverse FK `fk_oref_subscription` exists on `owner_referrals`; `owner_subscriptions.referral_id` has no DB FK. |
| `address_history` | `entity_id` (`varchar(50)`) | Polymorphic (`customers`, `guardians`, `users`, `finance_detail`, `loan_applications`) | `id` | `1:N` | `[Inferred]` Polymorphic reference discriminated by `entity_type` (`address_entity_type_enum`). |
| `kyc_documents` | `entity_id` (`varchar(50)`) | Polymorphic (`customers`, `guardians`, `loan_applications`, `finance_detail`, `users`) | `id` | `1:N` | `[Inferred]` Polymorphic reference discriminated by `entity_type` (`kyc_entity_type_enum`). |
| `staff_payroll_records` | `voucher_id` (`uuid`) | `acc_vouchers` | `id` | `1:1` | `[Inferred]` Set by `fn_disburse_staff_salary()`; no DB-level FK. |
| `staff_salary_advances` | `voucher_id` (`uuid`) | `acc_vouchers` | `id` | `1:1` | `[Inferred]` Links salary advance disbursement to accounting voucher; no DB-level FK. |
| `ai_call_queue_batches` | `created_by_user_id` (`uuid`) | `users` | `id` | `1:N` | `[Inferred]` Creator user UUID without explicit DB FK. |
| `ai_telecalling_call_logs` | `callback_id` (`uuid`) | `voice_callbacks` | `id` | `1:1` | `[Inferred]` Reverse FK `fk_vcbk_call` exists on `voice_callbacks`; `callback_id` has no DB FK. |
| `ocr_batches` | `context_id` (`uuid`) | Polymorphic (`loan_applications` / `customers`) | `id` | `1:N` | `[Inferred]` Context entity discriminated by `context_type`. |
| `voice_outbox_events` | `aggregate_id` (`uuid`) | Polymorphic (`ai_telecalling_call_logs`, `customers`, etc.) | `id` | `1:N` | `[Inferred]` Outbox aggregate root discriminated by `aggregate_type`. |
| `rewards_ledger` | `reference_id` (`integer`) | Polymorphic (`referrals`, etc.) | — | `—` | `[Inferred]` **Type Mismatch Alert:** `reference_id` is `INTEGER` while all platform PKs are `UUID`. |