# AutoFinex PostgreSQL ENUMs Documentation

Complete reference of all **99 PostgreSQL custom ENUM types** defined across the three AutoFinex schema files. Every ENUM name and value preserves **exact database spelling and capitalization** (PostgreSQL ENUM comparisons are case-sensitive).

## Summary by Source File

| Source SQL File | Schema | ENUM Count |
|---|---|---:|
| `AutoFinex_final_schema.sql` | `public` | 57 |
| `Autofinex_account_schema.sql` | `public` | 37 |
| `AutoFinex_ai_voice_schema.sql` | `public` | 5 |
| **Total** | **`public`** | **99** |

> **Audit Notice:** `public.office_pay_mode_enum` is declared in `AutoFinex_final_schema.sql` but is **not referenced by any table column** across all three schemas. It is retained here for complete parity with PostgreSQL.

---

## Quick Index of All 99 ENUMs

| # | ENUM Name | Source File | Values Count | Used By Columns |
|---:|---|---|---:|---|
| 1 | [`active_cancelled_enum`](#active-cancelled-enum) | `AutoFinex_final_schema.sql` | 2 | `payments.payment_status`, `sub_due.status` |
| 2 | [`addon_status_enum`](#addon-status-enum) | `AutoFinex_final_schema.sql` | 5 | `owner_addons.status` |
| 3 | [`address_entity_type_enum`](#address-entity-type-enum) | `AutoFinex_final_schema.sql` | 5 | `address_history.entity_type` |
| 4 | [`assignment_priority_enum`](#assignment-priority-enum) | `AutoFinex_final_schema.sql` | 4 | `customer_agent_assignments.priority` |
| 5 | [`assignment_status_enum`](#assignment-status-enum) | `AutoFinex_final_schema.sql` | 5 | `customer_agent_assignments.status`, `assignment_history.status` |
| 6 | [`billing_cycle_enum`](#billing-cycle-enum) | `AutoFinex_final_schema.sql` | 5 | `owner_subscriptions.billing_cycle` |
| 7 | [`body_type_enum`](#body-type-enum) | `AutoFinex_final_schema.sql` | 8 | `vehicle_info.body_type` |
| 8 | [`cancellation_reason_enum`](#cancellation-reason-enum) | `AutoFinex_final_schema.sql` | 7 | `loan_cancellations.reason` |
| 9 | [`cancellation_status_enum`](#cancellation-status-enum) | `AutoFinex_final_schema.sql` | 5 | `loan_cancellations.status` |
| 10 | [`checklist_item_enum`](#checklist-item-enum) | `AutoFinex_final_schema.sql` | 5 | `delivery_checklist.item` |
| 11 | [`contact_entity_type_enum`](#contact-entity-type-enum) | `AutoFinex_final_schema.sql` | 2 | `contacts.contact_type` |
| 12 | [`contact_number_type_enum`](#contact-number-type-enum) | `AutoFinex_final_schema.sql` | 3 | `contacts.type` |
| 13 | [`deal_type_enum`](#deal-type-enum) | `AutoFinex_final_schema.sql` | 2 | `vehicle_detail.deal_type` |
| 14 | [`doc_status_enum`](#doc-status-enum) | `AutoFinex_final_schema.sql` | 3 | `documents.status` |
| 15 | [`finance_brand_asset_enum`](#finance-brand-asset-enum) | `AutoFinex_final_schema.sql` | 7 | `finance_branding_assets.asset_type` |
| 16 | [`fuel_type_enum`](#fuel-type-enum) | `AutoFinex_final_schema.sql` | 5 | `vehicle_info.fuel_type` |
| 17 | [`govt_id_type_enum`](#govt-id-type-enum) | `AutoFinex_final_schema.sql` | 4 | `customers.other_govt_id_type`, `guardians.other_govt_id_type`, `loan_applications.other_govt_id_type`, `loan_applications.guardian_other_govt_id_type` |
| 18 | [`history_entry_type_enum`](#history-entry-type-enum) | `AutoFinex_final_schema.sql` | 2 | `history_entries.entry_type` |
| 19 | [`invitation_status_enum`](#invitation-status-enum) | `AutoFinex_final_schema.sql` | 6 | `agent_invitations.status` |
| 20 | [`kyc_document_side_enum`](#kyc-document-side-enum) | `AutoFinex_final_schema.sql` | 3 | `kyc_documents.side` |
| 21 | [`kyc_document_type_enum`](#kyc-document-type-enum) | `AutoFinex_final_schema.sql` | 22 | `kyc_documents.document_type` |
| 22 | [`kyc_entity_type_enum`](#kyc-entity-type-enum) | `AutoFinex_final_schema.sql` | 6 | `kyc_documents.entity_type` |
| 23 | [`kyc_uploader_type_enum`](#kyc-uploader-type-enum) | `AutoFinex_final_schema.sql` | 2 | `kyc_documents.uploaded_by_type` |
| 24 | [`kyc_verification_status_enum`](#kyc-verification-status-enum) | `AutoFinex_final_schema.sql` | 3 | `kyc_documents.verification_status` |
| 25 | [`loan_application_status_enum`](#loan-application-status-enum) | `AutoFinex_final_schema.sql` | 6 | `loan_applications.status`, `loan_application_stage_history.from_status`, `loan_application_stage_history.to_status` |
| 26 | [`loan_status_enum`](#loan-status-enum) | `AutoFinex_final_schema.sql` | 3 | `customers.loan_status` |
| 27 | [`mandate_status_enum`](#mandate-status-enum) | `AutoFinex_final_schema.sql` | 4 | `auto_debit_mandates.status` |
| 28 | [`notification_type_enum`](#notification-type-enum) | `AutoFinex_final_schema.sql` | 7 | `notifications.type` |
| 29 | [`occupation_type_enum`](#occupation-type-enum) | `AutoFinex_final_schema.sql` | 6 | `loan_applications.occupation_type` |
| 30 | [`office_pay_mode_enum`](#office-pay-mode-enum) | `AutoFinex_final_schema.sql` | 5 | *Unused in table columns* |
| 31 | [`office_txn_type_enum`](#office-txn-type-enum) | `AutoFinex_final_schema.sql` | 2 | `office_expenses.transaction_type` |
| 32 | [`online_pay_method_enum`](#online-pay-method-enum) | `AutoFinex_final_schema.sql` | 7 | `app_payment_methods.method_type`, `mobile_app_payment.method`, `mobile_down_payment.method` |
| 33 | [`owner_referral_status_enum`](#owner-referral-status-enum) | `AutoFinex_final_schema.sql` | 4 | `owner_referrals.status` |
| 34 | [`pay_mode_enum`](#pay-mode-enum) | `AutoFinex_final_schema.sql` | 7 | `deposit_ledgers.payment_mode`, `deposit_receipts.payment_mode`, `hl_charge_batches.payment_mode`, `staff_payroll_records.payment_mode`, `binding_loan_ledgers.payment_mode`, `binding_loan_receipts.payment_mode`, `payments.payment_mode`, `payments.payment_mode_1`, `sub_due.payment_mode`, `sub_due.payment_mode_1` |
| 35 | [`payment_status_enum`](#payment-status-enum) | `AutoFinex_final_schema.sql` | 3 | `payments.status` |
| 36 | [`payment_transaction_status_enum`](#payment-transaction-status-enum) | `AutoFinex_final_schema.sql` | 6 | `mobile_app_payment.status`, `mobile_down_payment.status`, `auto_debit_execution_logs.status` |
| 37 | [`payroll_payment_status_enum`](#payroll-payment-status-enum) | `AutoFinex_final_schema.sql` | 4 | `staff_payroll_records.payment_status` |
| 38 | [`ptp_call_status_enum`](#ptp-call-status-enum) | `AutoFinex_final_schema.sql` | 4 | `ptp_follow_ups.call_status` |
| 39 | [`ptp_status_enum`](#ptp-status-enum) | `AutoFinex_final_schema.sql` | 4 | `promise_to_pay.ptp_status` |
| 40 | [`qr_login_status_enum`](#qr-login-status-enum) | `AutoFinex_final_schema.sql` | 5 | `qr_login_sessions.status` |
| 41 | [`qr_payment_status_enum`](#qr-payment-status-enum) | `AutoFinex_final_schema.sql` | 5 | `qr_payment_requests.status` |
| 42 | [`rc_holder_enum`](#rc-holder-enum) | `AutoFinex_final_schema.sql` | 4 | `vehicle_detail.rc_holder` |
| 43 | [`rc_status_enum`](#rc-status-enum) | `AutoFinex_final_schema.sql` | 3 | `vehicle_detail.rc_status` |
| 44 | [`referral_status_enum`](#referral-status-enum) | `AutoFinex_final_schema.sql` | 3 | `referrals.status` |
| 45 | [`relation_type_enum`](#relation-type-enum) | `AutoFinex_final_schema.sql` | 5 | `loan_applications.relation_type` |
| 46 | [`rewards_txn_type_enum`](#rewards-txn-type-enum) | `AutoFinex_final_schema.sql` | 4 | `rewards_ledger.txn_type` |
| 47 | [`salary_advance_status_enum`](#salary-advance-status-enum) | `AutoFinex_final_schema.sql` | 5 | `staff_salary_advances.status` |
| 48 | [`seizing_status_enum`](#seizing-status-enum) | `AutoFinex_final_schema.sql` | 3 | `seizing_vehicle.status` |
| 49 | [`subscription_status_enum`](#subscription-status-enum) | `AutoFinex_final_schema.sql` | 5 | `owner_subscriptions.status` |
| 50 | [`support_priority_enum`](#support-priority-enum) | `AutoFinex_final_schema.sql` | 4 | `support_tickets.priority` |
| 51 | [`support_ticket_status_enum`](#support-ticket-status-enum) | `AutoFinex_final_schema.sql` | 4 | `support_tickets.status` |
| 52 | [`terms_type_enum`](#terms-type-enum) | `AutoFinex_final_schema.sql` | 2 | `loan_terms_agreements.terms_type` |
| 53 | [`transmission_enum`](#transmission-enum) | `AutoFinex_final_schema.sql` | 4 | `vehicle_info.transmission` |
| 54 | [`user_role_enum`](#user-role-enum) | `AutoFinex_final_schema.sql` | 4 | `agent_invitations.assigned_role`, `user_allowed_companies.role` |
| 55 | [`variance_status_enum`](#variance-status-enum) | `AutoFinex_final_schema.sql` | 3 | `cash_variance_records.status` |
| 56 | [`vehicle_media_type_enum`](#vehicle-media-type-enum) | `AutoFinex_final_schema.sql` | 6 | `vehicle_media.media_type` |
| 57 | [`vehicle_status_enum`](#vehicle-status-enum) | `AutoFinex_final_schema.sql` | 5 | `vehicle_detail.status` |
| 58 | [`acc_allocation_method_enum`](#acc-allocation-method-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledger_groups.allocation_method` |
| 59 | [`acc_appropriation_method_enum`](#acc-appropriation-method-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledgers.appropriation_method` |
| 60 | [`acc_audit_action_enum`](#acc-audit-action-enum) | `Autofinex_account_schema.sql` | 3 | `acc_audit_log.action` |
| 61 | [`acc_bank_acc_type_enum`](#acc-bank-acc-type-enum) | `Autofinex_account_schema.sql` | 5 | `acc_ledger_banking.acc_type` |
| 62 | [`acc_bank_txn_type_enum`](#acc-bank-txn-type-enum) | `Autofinex_account_schema.sql` | 8 | `acc_ledger_banking_txn_types.txn_type`, `acc_ledger_txn_type_config.txn_type` |
| 63 | [`acc_bill_ref_type_enum`](#acc-bill-ref-type-enum) | `Autofinex_account_schema.sql` | 4 | `acc_bill_references.ref_type` |
| 64 | [`acc_buyer_type_enum`](#acc-buyer-type-enum) | `Autofinex_account_schema.sql` | 5 | `acc_ledger_tax.buyer_type` |
| 65 | [`acc_cess_type_enum`](#acc-cess-type-enum) | `Autofinex_account_schema.sql` | 2 | `acc_ledger_tax_config.cess_type` |
| 66 | [`acc_deductee_type_enum`](#acc-deductee-type-enum) | `Autofinex_account_schema.sql` | 7 | `acc_ledger_tax.deductee_type` |
| 67 | [`acc_default_supply_type_enum`](#acc-default-supply-type-enum) | `Autofinex_account_schema.sql` | 4 | `acc_ledger_statutory.default_supply_type` |
| 68 | [`acc_default_transport_mode_enum`](#acc-default-transport-mode-enum) | `Autofinex_account_schema.sql` | 4 | `acc_ledger_statutory.default_transport_mode` |
| 69 | [`acc_duty_calc_based_enum`](#acc-duty-calc-based-enum) | `Autofinex_account_schema.sql` | 4 | `acc_ledger_tax_config.calc_based_on` |
| 70 | [`acc_duty_tax_type_enum`](#acc-duty-tax-type-enum) | `Autofinex_account_schema.sql` | 4 | `acc_ledger_tax_config.duty_tax_type` |
| 71 | [`acc_emi_type_enum`](#acc-emi-type-enum) | `Autofinex_account_schema.sql` | 5 | `acc_ledger_loan_config.emi_type` |
| 72 | [`acc_entry_type_enum`](#acc-entry-type-enum) | `Autofinex_account_schema.sql` | 2 | `acc_ledgers.ob_type`, `acc_voucher_entries.entry_type` |
| 73 | [`acc_flushing_method_enum`](#acc-flushing-method-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledgers.ledger_flushing_method` |
| 74 | [`acc_group_nature_enum`](#acc-group-nature-enum) | `Autofinex_account_schema.sql` | 4 | `acc_group_master.nature`, `acc_ledger_groups.nature` |
| 75 | [`acc_gst_applicability_enum`](#acc-gst-applicability-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledger_tax_config.gst_applicable` |
| 76 | [`acc_gst_reg_type_enum`](#acc-gst-reg-type-enum) | `Autofinex_account_schema.sql` | 12 | `acc_ledger_tax.reg_type` |
| 77 | [`acc_gst_status_enum`](#acc-gst-status-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledger_tax_config.gst_status` |
| 78 | [`acc_gst_type_enum`](#acc-gst-type-enum) | `Autofinex_account_schema.sql` | 5 | `acc_ledger_tax_config.gst_type` |
| 79 | [`acc_hsn_details_mode_enum`](#acc-hsn-details-mode-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledger_tax_config.hsn_sac_details` |
| 80 | [`acc_hsn_source_mode_enum`](#acc-hsn-source-mode-enum) | `Autofinex_account_schema.sql` | 4 | `acc_ledger_tax_config.source_of_details` |
| 81 | [`acc_ledger_type_enum`](#acc-ledger-type-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledgers.type_of_ledger` |
| 82 | [`acc_method_calc_duty_enum`](#acc-method-calc-duty-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledger_tax_config.method_of_calculation_duty` |
| 83 | [`acc_nett_balance_report_enum`](#acc-nett-balance-report-enum) | `Autofinex_account_schema.sql` | 3 | `acc_group_master.nett_balance_report`, `acc_ledger_groups.nett_balance_report` |
| 84 | [`acc_numbering_mode_enum`](#acc-numbering-mode-enum) | `Autofinex_account_schema.sql` | 2 | `acc_voucher_types.numbering_mode` |
| 85 | [`acc_party_tax_type_enum`](#acc-party-tax-type-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledger_tax.tax_type` |
| 86 | [`acc_payment_mode_enum`](#acc-payment-mode-enum) | `Autofinex_account_schema.sql` | 8 | `acc_vouchers.payment_mode` |
| 87 | [`acc_rounding_method_enum`](#acc-rounding-method-enum) | `Autofinex_account_schema.sql` | 4 | `acc_ledgers.rounding_method` |
| 88 | [`acc_system_group_type_enum`](#acc-system-group-type-enum) | `Autofinex_account_schema.sql` | 13 | `acc_ledger_groups.system_group_type` |
| 89 | [`acc_tax_type_enum`](#acc-tax-type-enum) | `Autofinex_account_schema.sql` | 6 | `acc_voucher_entries.tax_type` |
| 90 | [`acc_taxability_enum`](#acc-taxability-enum) | `Autofinex_account_schema.sql` | 3 | `acc_ledger_tax_config.taxability` |
| 91 | [`acc_type_of_supply_enum`](#acc-type-of-supply-enum) | `Autofinex_account_schema.sql` | 2 | `acc_ledger_tax_config.type_of_supply` |
| 92 | [`acc_voucher_class_enum`](#acc-voucher-class-enum) | `Autofinex_account_schema.sql` | 11 | `acc_voucher_types.class` |
| 93 | [`acc_voucher_group_status_enum`](#acc-voucher-group-status-enum) | `Autofinex_account_schema.sql` | 3 | `acc_voucher_groups.status` |
| 94 | [`acc_voucher_status_enum`](#acc-voucher-status-enum) | `Autofinex_account_schema.sql` | 3 | `acc_vouchers.status` |
| 95 | [`ai_conversation_status_enum`](#ai-conversation-status-enum) | `AutoFinex_ai_voice_schema.sql` | 4 | `ai_conversations.status` |
| 96 | [`ai_memory_category_enum`](#ai-memory-category-enum) | `AutoFinex_ai_voice_schema.sql` | 5 | `ai_customer_memory.memory_category` |
| 97 | [`ai_sender_type_enum`](#ai-sender-type-enum) | `AutoFinex_ai_voice_schema.sql` | 4 | `ai_messages.sender_type` |
| 98 | [`ai_sentiment_enum`](#ai-sentiment-enum) | `AutoFinex_ai_voice_schema.sql` | 3 | `ai_conversations.sentiment`, `ai_messages.sentiment`, `ai_telecalling_call_logs.sentiment` |
| 99 | [`lead_call_status_enum`](#lead-call-status-enum) | `AutoFinex_ai_voice_schema.sql` | 8 | `ai_telecalling_leads.call_status`, `ai_telecalling_call_logs.call_status` |

---

## Core Application ENUMs (57)

*Source File:* `AutoFinex_final_schema.sql`

### `active_cancelled_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `ActiveCancelledEnum`
- **Purpose:** Record validity state for EMI payments and sub-due rows.
- **Used By Table Columns:** `public.payments.payment_status`, `public.sub_due.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `active` | Valid posted payment/sub-due record included in balance calculations. |
| `cancelled` | Voided/cancelled record excluded from active EMI totals. |

### `addon_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AddonStatusEnum`
- **Purpose:** Lifecycle status of an owner subscription add-on.
- **Used By Table Columns:** `public.owner_addons.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `active` | Add-on is currently active and granting entitlement. |
| `expired` | Validity window has elapsed. |
| `cancelled` | Cancelled before expiry. |
| `payment_pending` | Awaiting payment settlement before activation. |
| `suspended` | Suspended automatically upon downgrade to an offline-only plan (`A1`). |

### `address_entity_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AddressEntityTypeEnum`
- **Purpose:** Entity discriminator for polymorphic rows in `address_history`.
- **Used By Table Columns:** `public.address_history.entity_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `customer` | Links `address_history.entity_id` to `customers.id`. |
| `guardian` | Links `address_history.entity_id` to `guardians.id`. |
| `user` | Links `address_history.entity_id` to `users.id`. |
| `finance` | Links `address_history.entity_id` to `finance_detail.id`. |
| `new_customer` | Links `address_history.entity_id` to a pre-conversion `loan_applications.id`. |

### `assignment_priority_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AssignmentPriorityEnum`
- **Purpose:** Collection follow-up priority for field agent assignments.
- **Used By Table Columns:** `public.customer_agent_assignments.priority`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `low` | Low collection priority. |
| `medium` | Default standard priority. |
| `high` | High priority overdue account. |
| `urgent` | Immediate escalatory field visit required. |

### `assignment_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AssignmentStatusEnum`
- **Purpose:** Lifecycle status of customer-to-agent field assignments.
- **Used By Table Columns:** `public.customer_agent_assignments.status`, `public.assignment_history.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pending` | Assigned to agent; awaiting visit. |
| `visited` | Field agent visited the customer. |
| `collected` | Payment collected during visit. |
| `failed` | Visit/assignment failed or unassigned via `fn_unassign_customer()`. |
| `reassigned` | Superseded when reassigned to another agent via `fn_assign_customer_to_agent()`. |

### `billing_cycle_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `BillingCycleEnum`
- **Purpose:** Subscription renewal cadence stored on `owner_subscriptions`.
- **Used By Table Columns:** `public.owner_subscriptions.billing_cycle`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `monthly` | 1-month subscription term. |
| `quarterly` | 3-month subscription term. |
| `half_yearly` | 6-month subscription term. |
| `yearly` | 12-month subscription term. |
| `one_time` | Perpetual/lifetime offline license (expiry set to `2099-12-31 23:59:59`). |

### `body_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `BodyTypeEnum`
- **Purpose:** Vehicle body category on `vehicle_info.body_type` used for marketplace category browsing.
- **Used By Table Columns:** `public.vehicle_info.body_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `sedan` | Four-wheeler sedan. |
| `hatchback` | Four-wheeler hatchback. |
| `suv` | Sport utility vehicle. |
| `muv` | Multi-utility vehicle. |
| `coupe` | Two-door coupe. |
| `convertible` | Convertible car. |
| `scooter` | Two-wheeler scooter. |
| `bike` | Two-wheeler motorcycle/bike. |

### `cancellation_reason_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `CancellationReasonEnum`
- **Purpose:** Customer/staff reason codes for `loan_cancellations`.
- **Used By Table Columns:** `public.loan_cancellations.reason`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `vehicle_not_available` | Not explicitly documented in source SQL. |
| `loan_terms_unacceptable` | Not explicitly documented in source SQL. |
| `changed_mind` | Not explicitly documented in source SQL. |
| `better_offer` | Not explicitly documented in source SQL. |
| `financial_issues` | Not explicitly documented in source SQL. |
| `found_another_vehicle` | Not explicitly documented in source SQL. |
| `other` | Not explicitly documented in source SQL. |

### `cancellation_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `CancellationStatusEnum`
- **Purpose:** Processing workflow status for `loan_cancellations`.
- **Used By Table Columns:** `public.loan_cancellations.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `requested` | Cancellation submitted and pending review. |
| `approved` | Cancellation approved. |
| `rejected` | Cancellation request denied. |
| `refund_processing` | Booking/reservation fee refund initiated. |
| `refund_completed` | Refund settled to customer. |

### `checklist_item_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `ChecklistItemEnum`
- **Purpose:** Post-approval vehicle handover milestones in `delivery_checklist`.
- **Used By Table Columns:** `public.delivery_checklist.item`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `documents_signed` | Loan agreement and physical/digital documents signed. |
| `vehicle_delivered` | Vehicle physically handed over to customer. |
| `payment_received` | Down payment / initial charges verified as received. |
| `rc_transfer` | RTO Registration Certificate transfer / hypothecation completed. |
| `insurance_transfer` | Vehicle insurance policy transferred/issued. |

### `contact_entity_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `ContactEntityTypeEnum`
- **Purpose:** Owner entity type for phone records in `contacts`.
- **Used By Table Columns:** `public.contacts.contact_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `customer` | Primary borrower contact number. |
| `guardian` | Guarantor/guardian contact number. |

### `contact_number_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `ContactNumberTypeEnum`
- **Purpose:** Phone line classification in `contacts`.
- **Used By Table Columns:** `public.contacts.type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `mobile` | Mobile number (prioritized for OTP, WhatsApp, and Voice AI). |
| `landline` | Landline telephone number. |
| `work` | Office/workplace phone number (projected in `v_customers_extended` and `v_guardians_extended`). |

### `deal_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `DealTypeEnum`
- **Purpose:** Vehicle origination/business model on `vehicle_detail`.
- **Used By Table Columns:** `public.vehicle_detail.deal_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `finance` | Vehicle directly financed/owned by the finance company. |
| `consulting` | Consulting/brokered vehicle finance deal. |

### `doc_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `DocStatusEnum`
- **Purpose:** Issuance lifecycle for customer loan documents in `documents`.
- **Used By Table Columns:** `public.documents.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `not_issued` | Document not yet generated or issued. |
| `issued` | Document issued and available digitally. |
| `delivered` | Document physically/digitally delivered to customer. |

### `finance_brand_asset_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `FinanceBrandAssetEnum`
- **Purpose:** Visual branding asset slot in `finance_branding_assets`.
- **Used By Table Columns:** `public.finance_branding_assets.asset_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `web_logo` | Not explicitly documented in source SQL. |
| `print_logo` | Not explicitly documented in source SQL. |
| `app_logo` | Not explicitly documented in source SQL. |
| `digital_seal` | Not explicitly documented in source SQL. |
| `authorized_sign` | Not explicitly documented in source SQL. |
| `letterhead_banner` | Not explicitly documented in source SQL. |
| `watermark_logo` | Not explicitly documented in source SQL. |

### `fuel_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `FuelTypeEnum`
- **Purpose:** Vehicle propulsion fuel type in `vehicle_info`.
- **Used By Table Columns:** `public.vehicle_info.fuel_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `petrol` | Not explicitly documented in source SQL. |
| `diesel` | Not explicitly documented in source SQL. |
| `electric` | Not explicitly documented in source SQL. |
| `cng` | Not explicitly documented in source SQL. |
| `hybrid` | Not explicitly documented in source SQL. |

### `govt_id_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `GovtIdTypeEnum`
- **Purpose:** Secondary government ID types (supplementing Aadhaar) on `customers`, `guardians`, and `loan_applications`.
- **Used By Table Columns:** `public.customers.other_govt_id_type`, `public.guardians.other_govt_id_type`, `public.loan_applications.other_govt_id_type`, `public.loan_applications.guardian_other_govt_id_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pan_card` | Not explicitly documented in source SQL. |
| `voter_id` | Not explicitly documented in source SQL. |
| `driving_license` | Not explicitly documented in source SQL. |
| `other` | Not explicitly documented in source SQL. |

### `history_entry_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `HistoryEntryTypeEnum`
- **Purpose:** Category of manual follow-up log entry in `history_entries`.
- **Used By Table Columns:** `public.history_entries.entry_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `call` | Staff follow-up phone call note. |
| `rc_book` | Registration Certificate book tracking note. |

### `invitation_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `InvitationStatusEnum`
- **Purpose:** Lifecycle state of staff/agent invitations in `agent_invitations`.
- **Used By Table Columns:** `public.agent_invitations.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pending` | Not explicitly documented in source SQL. |
| `accepted` | Not explicitly documented in source SQL. |
| `expired` | Not explicitly documented in source SQL. |
| `cancelled` | Not explicitly documented in source SQL. |
| `declined` | Not explicitly documented in source SQL. |
| `exhausted` | Not explicitly documented in source SQL. |

### `kyc_document_side_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `KycDocumentSideEnum`
- **Purpose:** Document image side enforced by `chk_kycdocs_side_valid` on `kyc_documents`.
- **Used By Table Columns:** `public.kyc_documents.side`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `front` | Front side (required for `aadhar_card`, `driving_license`, `voter_id`). |
| `back` | Back side (required for `aadhar_card`, `driving_license`, `voter_id`). |
| `single` | Single-file upload (required for all other `kyc_document_type_enum` values, including `signature` and photos). |

### `kyc_document_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `KycDocumentTypeEnum`
- **Purpose:** Supported photo, KYC ID, financial proof, and digital signature document categories in `kyc_documents`.
- **Used By Table Columns:** `public.kyc_documents.document_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `customer_photo` | Not explicitly documented in source SQL. |
| `guardian_photo` | Not explicitly documented in source SQL. |
| `co_applicant_photo` | Not explicitly documented in source SQL. |
| `user_profile_photo` | Not explicitly documented in source SQL. |
| `user_signature` | Not explicitly documented in source SQL. |
| `signature` | Not explicitly documented in source SQL. |
| `aadhar_card` | Not explicitly documented in source SQL. |
| `pan_card` | Not explicitly documented in source SQL. |
| `driving_license` | Not explicitly documented in source SQL. |
| `voter_id` | Not explicitly documented in source SQL. |
| `passport` | Not explicitly documented in source SQL. |
| `address_proof` | Not explicitly documented in source SQL. |
| `income_proof` | Not explicitly documented in source SQL. |
| `bank_passbook` | Not explicitly documented in source SQL. |
| `cancelled_cheque` | Not explicitly documented in source SQL. |
| `ration_card` | Not explicitly documented in source SQL. |
| `electricity_bill` | Not explicitly documented in source SQL. |
| `gas_bill` | Not explicitly documented in source SQL. |
| `property_document` | Not explicitly documented in source SQL. |
| `property_photo` | Not explicitly documented in source SQL. |
| `vehicle_photo` | Not explicitly documented in source SQL. |
| `other` | Not explicitly documented in source SQL. |

### `kyc_entity_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `KycEntityTypeEnum`
- **Purpose:** Polymorphic entity owner type in `kyc_documents`.
- **Used By Table Columns:** `public.kyc_documents.entity_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `customer` | Not explicitly documented in source SQL. |
| `guardian` | Not explicitly documented in source SQL. |
| `co_applicant` | Not explicitly documented in source SQL. |
| `new_customer` | Not explicitly documented in source SQL. |
| `finance` | Not explicitly documented in source SQL. |
| `user` | Not explicitly documented in source SQL. |

### `kyc_uploader_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `KycUploaderTypeEnum`
- **Purpose:** Origin channel that uploaded a `kyc_documents` file.
- **Used By Table Columns:** `public.kyc_documents.uploaded_by_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `staff` | Uploaded by finance company staff/agent via Desktop/Collection App. |
| `customer_app` | Uploaded directly by borrower via Customer Mobile App. |

### `kyc_verification_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `KycVerificationStatusEnum`
- **Purpose:** Staff review outcome on `kyc_documents`.
- **Used By Table Columns:** `public.kyc_documents.verification_status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pending` | Not explicitly documented in source SQL. |
| `verified` | Not explicitly documented in source SQL. |
| `rejected` | Not explicitly documented in source SQL. |

### `loan_application_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `LoanApplicationStatusEnum`
- **Purpose:** Workflow status of `loan_applications` (terminal states immutable via `trg_loan_applications_preloan_guard`).
- **Used By Table Columns:** `public.loan_applications.status`, `public.loan_application_stage_history.from_status`, `public.loan_application_stage_history.to_status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `draft` | In-progress multi-step application not yet submitted. |
| `submitted` | Submitted by customer (Pending review in Desktop Loan Entry -> Requests). |
| `under_review` | Under active credit/document/vehicle review by finance staff. |
| `approved` | Approved by finance company; eligible for HPL allocation and conversion to `customers` + `loans`. |
| `rejected` | Declined by finance company (terminal state). |
| `cancelled` | Cancelled before conversion (terminal state). |

### `loan_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `LoanStatusEnum`
- **Purpose:** Borrower loan account status on `customers.loan_status`.
- **Used By Table Columns:** `public.customers.loan_status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `active` | Active ongoing loan with EMI obligations. |
| `close` | Closed/settled loan (triggers automatic suppression of Voice AI collection leads). |
| `seized` | Collateral vehicle repossessed/seized (blocks automated Voice AI calling). |

### `mandate_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `MandateStatusEnum`
- **Purpose:** Recurring auto-debit mandate status in `auto_debit_mandates`.
- **Used By Table Columns:** `public.auto_debit_mandates.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `active` | Not explicitly documented in source SQL. |
| `paused` | Not explicitly documented in source SQL. |
| `cancelled` | Not explicitly documented in source SQL. |
| `expired` | Not explicitly documented in source SQL. |

### `notification_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `NotificationTypeEnum`
- **Purpose:** Customer App notification category in `notifications`.
- **Used By Table Columns:** `public.notifications.type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `system` | Not explicitly documented in source SQL. |
| `payment_success` | Not explicitly documented in source SQL. |
| `loan` | Not explicitly documented in source SQL. |
| `promotion` | Not explicitly documented in source SQL. |
| `emi_reminder` | Not explicitly documented in source SQL. |
| `document_ready` | Not explicitly documented in source SQL. |
| `referral` | Not explicitly documented in source SQL. |

### `occupation_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `OccupationTypeEnum`
- **Purpose:** Applicant employment classification in `loan_applications` (Step 1).
- **Used By Table Columns:** `public.loan_applications.occupation_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `salaried` | Not explicitly documented in source SQL. |
| `self-employed` | Not explicitly documented in source SQL. |
| `retired` | Not explicitly documented in source SQL. |
| `unemployed` | Not explicitly documented in source SQL. |
| `student` | Not explicitly documented in source SQL. |
| `other` | Not explicitly documented in source SQL. |

### `office_pay_mode_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `OfficePayModeEnum`
- **Purpose:** Defined in `AutoFinex_final_schema.sql` but currently **unused by any table column** (legacy/reserved ENUM).
- **Used By Table Columns:** *None (defined in SQL schema but unreferenced by any table column).*

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Cash` | Not explicitly documented in source SQL. |
| `UPI` | Not explicitly documented in source SQL. |
| `Bank` | Not explicitly documented in source SQL. |
| `Online` | Not explicitly documented in source SQL. |
| `Mobile_App` | Not explicitly documented in source SQL. |

### `office_txn_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `OfficeTxnTypeEnum`
- **Purpose:** Cashflow direction in `office_expenses`.
- **Used By Table Columns:** `public.office_expenses.transaction_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Income` | Office inflow/income entry. |
| `Expense` | Office outflow/expense entry. |

### `online_pay_method_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `OnlinePayMethodEnum`
- **Purpose:** Digital payment rail for `app_payment_methods`, `mobile_app_payment`, and `mobile_down_payment`.
- **Used By Table Columns:** `public.app_payment_methods.method_type`, `public.mobile_app_payment.method`, `public.mobile_down_payment.method`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `upi` | Not explicitly documented in source SQL. |
| `credit_card` | Not explicitly documented in source SQL. |
| `debit_card` | Not explicitly documented in source SQL. |
| `net_banking` | Not explicitly documented in source SQL. |
| `wallet` | Not explicitly documented in source SQL. |
| `bank_transfer` | Not explicitly documented in source SQL. |
| `auto_pay` | Not explicitly documented in source SQL. |

### `owner_referral_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `OwnerReferralStatusEnum`
- **Purpose:** Status of B2B owner referral records in `owner_referrals`.
- **Used By Table Columns:** `public.owner_referrals.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pending` | Not explicitly documented in source SQL. |
| `applied` | Not explicitly documented in source SQL. |
| `expired` | Not explicitly documented in source SQL. |
| `revoked` | Not explicitly documented in source SQL. |

### `pay_mode_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `PayModeEnum`
- **Purpose:** Payment tender mode across `payments`, `sub_due`, `deposit_*`, `binding_loan_*`, `hl_charge_batches`, and `staff_payroll_records`.
- **Used By Table Columns:** `public.deposit_ledgers.payment_mode`, `public.deposit_receipts.payment_mode`, `public.hl_charge_batches.payment_mode`, `public.staff_payroll_records.payment_mode`, `public.binding_loan_ledgers.payment_mode`, `public.binding_loan_receipts.payment_mode`, `public.payments.payment_mode`, `public.payments.payment_mode_1`, `public.sub_due.payment_mode`, `public.sub_due.payment_mode_1`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `cash` | Not explicitly documented in source SQL. |
| `online` | Not explicitly documented in source SQL. |
| `bank` | Not explicitly documented in source SQL. |
| `upi` | Not explicitly documented in source SQL. |
| `cheque` | Not explicitly documented in source SQL. |
| `mobile_app` | Not explicitly documented in source SQL. |
| `other` | Not explicitly documented in source SQL. |

### `payment_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `PaymentStatusEnum`
- **Purpose:** Installment completion state on `payments.status`.
- **Used By Table Columns:** `public.payments.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pending` | Zero paid or penalty-only placeholder row. |
| `partial` | Partially paid installment (`amount + sub_due sum < contractual due_amount`). |
| `paid` | Fully satisfied installment (`amount + sub_due sum >= contractual due_amount`). |

### `payment_transaction_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `PaymentTransactionStatusEnum`
- **Purpose:** Payment gateway transaction lifecycle on `mobile_app_payment`, `mobile_down_payment`, and `auto_debit_execution_logs`.
- **Used By Table Columns:** `public.mobile_app_payment.status`, `public.mobile_down_payment.status`, `public.auto_debit_execution_logs.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `initiated` | Not explicitly documented in source SQL. |
| `pending` | Not explicitly documented in source SQL. |
| `success` | Not explicitly documented in source SQL. |
| `failed` | Not explicitly documented in source SQL. |
| `cancelled` | Not explicitly documented in source SQL. |
| `refunded` | Not explicitly documented in source SQL. |

### `payroll_payment_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `PayrollPaymentStatusEnum`
- **Purpose:** Monthly staff payroll processing/disbursement status in `staff_payroll_records`.
- **Used By Table Columns:** `public.staff_payroll_records.payment_status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `draft` | Not explicitly documented in source SQL. |
| `processed` | Not explicitly documented in source SQL. |
| `paid` | Not explicitly documented in source SQL. |
| `on_hold` | Not explicitly documented in source SQL. |

### `ptp_call_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `PtpCallStatusEnum`
- **Purpose:** Call connectivity outcome logged in `ptp_follow_ups`.
- **Used By Table Columns:** `public.ptp_follow_ups.call_status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `connected` | Not explicitly documented in source SQL. |
| `not_answered` | Not explicitly documented in source SQL. |
| `switched_off` | Not explicitly documented in source SQL. |
| `busy` | Not explicitly documented in source SQL. |

### `ptp_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `PtpStatusEnum`
- **Purpose:** Borrower Promise-to-Pay outcome in `promise_to_pay`.
- **Used By Table Columns:** `public.promise_to_pay.ptp_status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pending` | Active promise awaiting payment verification before `promised_date`. |
| `paid` | Verified as fulfilled by incoming payment via `fn_reconcile_customer_voice_state()`. |
| `broken` | Unfulfilled past `promised_date` (`fn_expire_broken_ptps()`); increments `broken_count` and re-queues Voice AI follow-up. |
| `cancelled` | Promise withdrawn/cancelled. |

### `qr_login_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `QrLoginStatusEnum`
- **Purpose:** QR login handshake state in `qr_login_sessions`.
- **Used By Table Columns:** `public.qr_login_sessions.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pending` | Not explicitly documented in source SQL. |
| `scanned` | Not explicitly documented in source SQL. |
| `authenticated` | Not explicitly documented in source SQL. |
| `expired` | Not explicitly documented in source SQL. |
| `revoked` | Not explicitly documented in source SQL. |

### `qr_payment_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `QrPaymentStatusEnum`
- **Purpose:** Dynamic UPI QR payment lifecycle in `qr_payment_requests` (`paid` triggers Voice AI reconciliation).
- **Used By Table Columns:** `public.qr_payment_requests.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `generated` | Not explicitly documented in source SQL. |
| `scanned` | Not explicitly documented in source SQL. |
| `paid` | Not explicitly documented in source SQL. |
| `expired` | Not explicitly documented in source SQL. |
| `failed` | Not explicitly documented in source SQL. |

### `rc_holder_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `RcHolderEnum`
- **Purpose:** Current holder of the vehicle Registration Certificate in `vehicle_detail`.
- **Used By Table Columns:** `public.vehicle_detail.rc_holder`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Company` | Not explicitly documented in source SQL. |
| `customer` | Not explicitly documented in source SQL. |
| `third_party` | Not explicitly documented in source SQL. |
| `pending` | Not explicitly documented in source SQL. |

### `rc_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `RcStatusEnum`
- **Purpose:** Availability/copy status of the vehicle Registration Certificate in `vehicle_detail`.
- **Used By Table Columns:** `public.vehicle_detail.rc_status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `original` | Not explicitly documented in source SQL. |
| `duplicate` | Not explicitly documented in source SQL. |
| `not_available` | Not explicitly documented in source SQL. |

### `referral_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `ReferralStatusEnum`
- **Purpose:** Customer-to-customer app referral conversion status in `referrals`.
- **Used By Table Columns:** `public.referrals.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pending` | Not explicitly documented in source SQL. |
| `converted` | Not explicitly documented in source SQL. |
| `expired` | Not explicitly documented in source SQL. |

### `relation_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `RelationTypeEnum`
- **Purpose:** Indian familial relation prefix on `loan_applications.relation_type`.
- **Used By Table Columns:** `public.loan_applications.relation_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `S/O` | Son of |
| `D/O` | Daughter of |
| `F/O` | Father of |
| `W/O` | Wife of |
| `M/O` | Mother of |

### `rewards_txn_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `RewardsTxnTypeEnum`
- **Purpose:** Reward points transaction direction in `rewards_ledger`.
- **Used By Table Columns:** `public.rewards_ledger.txn_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `earned` | Not explicitly documented in source SQL. |
| `redeemed` | Not explicitly documented in source SQL. |
| `expired` | Not explicitly documented in source SQL. |
| `adjusted` | Not explicitly documented in source SQL. |

### `salary_advance_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `SalaryAdvanceStatusEnum`
- **Purpose:** Staff salary advance workflow status in `staff_salary_advances`.
- **Used By Table Columns:** `public.staff_salary_advances.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `requested` | Not explicitly documented in source SQL. |
| `approved` | Not explicitly documented in source SQL. |
| `disbursed` | Not explicitly documented in source SQL. |
| `deducted` | Not explicitly documented in source SQL. |
| `rejected` | Not explicitly documented in source SQL. |

### `seizing_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `SeizingStatusEnum`
- **Purpose:** Seizing charge settlement status in `seizing_vehicle`.
- **Used By Table Columns:** `public.seizing_vehicle.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Pending` | Not explicitly documented in source SQL. |
| `Paid` | Not explicitly documented in source SQL. |
| `Cancelled` | Not explicitly documented in source SQL. |

### `subscription_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `SubscriptionStatusEnum`
- **Purpose:** Contract lifecycle state on `owner_subscriptions`.
- **Used By Table Columns:** `public.owner_subscriptions.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `active` | Not explicitly documented in source SQL. |
| `expired` | Not explicitly documented in source SQL. |
| `cancelled` | Not explicitly documented in source SQL. |
| `trial` | Not explicitly documented in source SQL. |
| `payment_pending` | Not explicitly documented in source SQL. |

### `support_priority_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `SupportPriorityEnum`
- **Purpose:** Customer support ticket severity in `support_tickets`.
- **Used By Table Columns:** `public.support_tickets.priority`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `low` | Not explicitly documented in source SQL. |
| `medium` | Not explicitly documented in source SQL. |
| `high` | Not explicitly documented in source SQL. |
| `urgent` | Not explicitly documented in source SQL. |

### `support_ticket_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `SupportTicketStatusEnum`
- **Purpose:** Customer support ticket workflow state in `support_tickets`.
- **Used By Table Columns:** `public.support_tickets.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `open` | Not explicitly documented in source SQL. |
| `in_progress` | Not explicitly documented in source SQL. |
| `resolved` | Not explicitly documented in source SQL. |
| `closed` | Not explicitly documented in source SQL. |

### `terms_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `TermsTypeEnum`
- **Purpose:** Terms & Conditions acceptance milestone in `loan_terms_agreements`.
- **Used By Table Columns:** `public.loan_terms_agreements.terms_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `pre_booking` | Terms accepted when booking/applying for a hosted vehicle. |
| `loan_agreement` | Final loan contract terms accepted alongside OTP verification prior to loan conversion. |

### `transmission_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `TransmissionEnum`
- **Purpose:** Vehicle gearbox/transmission type on `vehicle_info`.
- **Used By Table Columns:** `public.vehicle_info.transmission`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `manual` | Not explicitly documented in source SQL. |
| `automatic` | Not explicitly documented in source SQL. |
| `cvt` | Not explicitly documented in source SQL. |
| `amt` | Not explicitly documented in source SQL. |

### `user_role_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `UserRoleEnum`
- **Purpose:** Legacy system role enum on `user_allowed_companies` and `agent_invitations` (kept in sync with Hybrid RBAC `roles.id` via DB triggers).
- **Used By Table Columns:** `public.agent_invitations.assigned_role`, `public.user_allowed_companies.role`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `owner` | Not explicitly documented in source SQL. |
| `admin` | Not explicitly documented in source SQL. |
| `agent` | Not explicitly documented in source SQL. |
| `staff` | Not explicitly documented in source SQL. |

### `variance_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `VarianceStatusEnum`
- **Purpose:** Daily agent cash reconciliation outcome on `cash_variance_records`.
- **Used By Table Columns:** `public.cash_variance_records.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `matched` | Not explicitly documented in source SQL. |
| `variance` | Not explicitly documented in source SQL. |
| `pending` | Not explicitly documented in source SQL. |

### `vehicle_media_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `VehicleMediaTypeEnum`
- **Purpose:** Photo/video slot classification in `vehicle_media`.
- **Used By Table Columns:** `public.vehicle_media.media_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `front` | Not explicitly documented in source SQL. |
| `side` | Not explicitly documented in source SQL. |
| `back` | Not explicitly documented in source SQL. |
| `interior` | Not explicitly documented in source SQL. |
| `additional` | Not explicitly documented in source SQL. |
| `video` | Not explicitly documented in source SQL. |

### `vehicle_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_final_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `VehicleStatusEnum`
- **Purpose:** Lifecycle status of `vehicle_detail.status`.
- **Used By Table Columns:** `public.vehicle_detail.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `available` | In finance inventory, NOT published to Customer App marketplace. |
| `hosted` | **LIVE on Customer App Marketplace** — the ONLY status permitted for public customer discovery. |
| `sales` | Reserved / in active sales conversion. |
| `seized` | Repossessed vehicle held in godown/custody. |
| `sold` | Sold/closed inventory item. |

## Accounting & GST ENUMs (37)

*Source File:* `Autofinex_account_schema.sql`

### `acc_allocation_method_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccAllocationMethodEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_groups.allocation_method`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `By Quantity` | Not explicitly documented in source SQL. |
| `By Value` | Not explicitly documented in source SQL. |
| `Not Applicable` | Not explicitly documented in source SQL. |

### `acc_appropriation_method_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccAppropriationMethodEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledgers.appropriation_method`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Not Applicable` | Not explicitly documented in source SQL. |
| `Appropriate by Value` | Not explicitly documented in source SQL. |
| `Appropriate by Quantity` | Not explicitly documented in source SQL. |

### `acc_audit_action_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccAuditActionEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_audit_log.action`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `INSERT` | Not explicitly documented in source SQL. |
| `UPDATE` | Not explicitly documented in source SQL. |
| `DELETE` | Not explicitly documented in source SQL. |

### `acc_bank_acc_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccBankAccTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_banking.acc_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Savings` | Not explicitly documented in source SQL. |
| `Current` | Not explicitly documented in source SQL. |
| `Cash Credit` | Not explicitly documented in source SQL. |
| `Overdraft` | Not explicitly documented in source SQL. |
| `Loan A/c` | Not explicitly documented in source SQL. |

### `acc_bank_txn_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccBankTxnTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_banking_txn_types.txn_type`, `public.acc_ledger_txn_type_config.txn_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `ATM` | Not explicitly documented in source SQL. |
| `Card` | Not explicitly documented in source SQL. |
| `Cheque` | Not explicitly documented in source SQL. |
| `ECS` | Not explicitly documented in source SQL. |
| `e-Fund Transfer` | Not explicitly documented in source SQL. |
| `Electronic Cheque` | Not explicitly documented in source SQL. |
| `Electronic DD/PO` | Not explicitly documented in source SQL. |
| `Others` | Not explicitly documented in source SQL. |

### `acc_bill_ref_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccBillRefTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_bill_references.ref_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `New Ref` | Not explicitly documented in source SQL. |
| `Agst Ref` | Not explicitly documented in source SQL. |
| `On Account` | Not explicitly documented in source SQL. |
| `Advance` | Not explicitly documented in source SQL. |

### `acc_buyer_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccBuyerTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax.buyer_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Individual` | Not explicitly documented in source SQL. |
| `Company` | Not explicitly documented in source SQL. |
| `Government` | Not explicitly documented in source SQL. |
| `Exporter` | Not explicitly documented in source SQL. |
| `SEZ` | Not explicitly documented in source SQL. |

### `acc_cess_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccCessTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.cess_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Valorem` | Not explicitly documented in source SQL. |
| `Quantum` | Not explicitly documented in source SQL. |

### `acc_deductee_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccDeducteeTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax.deductee_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Individual` | Not explicitly documented in source SQL. |
| `HUF` | Not explicitly documented in source SQL. |
| `Firm` | Not explicitly documented in source SQL. |
| `Company` | Not explicitly documented in source SQL. |
| `Trust` | Not explicitly documented in source SQL. |
| `Government` | Not explicitly documented in source SQL. |
| `AOP` | Not explicitly documented in source SQL. |

### `acc_default_supply_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccDefaultSupplyTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_statutory.default_supply_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `B2B` | Not explicitly documented in source SQL. |
| `SEZ` | Not explicitly documented in source SQL. |
| `Export` | Not explicitly documented in source SQL. |
| `Deemed Export` | Not explicitly documented in source SQL. |

### `acc_default_transport_mode_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccDefaultTransportModeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_statutory.default_transport_mode`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Road` | Not explicitly documented in source SQL. |
| `Rail` | Not explicitly documented in source SQL. |
| `Air` | Not explicitly documented in source SQL. |
| `Ship` | Not explicitly documented in source SQL. |

### `acc_duty_calc_based_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccDutyCalcBasedEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.calc_based_on`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `On Total Sales` | Not explicitly documented in source SQL. |
| `On Current Subtotal` | Not explicitly documented in source SQL. |
| `On Item Rate` | Not explicitly documented in source SQL. |
| `On TDS/TCS Assessable Value` | Not explicitly documented in source SQL. |

### `acc_duty_tax_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccDutyTaxTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.duty_tax_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `GST` | Not explicitly documented in source SQL. |
| `TCS` | Not explicitly documented in source SQL. |
| `TDS` | Not explicitly documented in source SQL. |
| `Others` | Not explicitly documented in source SQL. |

### `acc_emi_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccEmiTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_loan_config.emi_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `EMI` | Not explicitly documented in source SQL. |
| `Bullet` | Not explicitly documented in source SQL. |
| `Daily` | Not explicitly documented in source SQL. |
| `Weekly` | Not explicitly documented in source SQL. |
| `Custom` | Not explicitly documented in source SQL. |

### `acc_entry_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccEntryTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledgers.ob_type`, `public.acc_voucher_entries.entry_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Dr` | Not explicitly documented in source SQL. |
| `Cr` | Not explicitly documented in source SQL. |

### `acc_flushing_method_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccFlushingMethodEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledgers.ledger_flushing_method`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Default` | Not explicitly documented in source SQL. |
| `Cash Basis` | Not explicitly documented in source SQL. |
| `Accrual Basis` | Not explicitly documented in source SQL. |

### `acc_group_nature_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccGroupNatureEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_group_master.nature`, `public.acc_ledger_groups.nature`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Assets` | Not explicitly documented in source SQL. |
| `Liabilities` | Not explicitly documented in source SQL. |
| `Income` | Not explicitly documented in source SQL. |
| `Expenses` | Not explicitly documented in source SQL. |

### `acc_gst_applicability_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccGstApplicabilityEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.gst_applicable`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Applicable` | Not explicitly documented in source SQL. |
| `Not Applicable` | Not explicitly documented in source SQL. |
| `Undefined` | Not explicitly documented in source SQL. |

### `acc_gst_reg_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccGstRegTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax.reg_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Regular` | Not explicitly documented in source SQL. |
| `Composition` | Not explicitly documented in source SQL. |
| `Unregistered` | Not explicitly documented in source SQL. |
| `Consumer` | Not explicitly documented in source SQL. |
| `Overseas` | Not explicitly documented in source SQL. |
| `SEZ Unit` | Not explicitly documented in source SQL. |
| `SEZ Developer` | Not explicitly documented in source SQL. |
| `Deemed Export` | Not explicitly documented in source SQL. |
| `Tax Deductor` | Not explicitly documented in source SQL. |
| `Tax Collector (E-Commerce)` | Not explicitly documented in source SQL. |
| `Input Service Distributor` | Not explicitly documented in source SQL. |
| `UIN Holder` | Not explicitly documented in source SQL. |

### `acc_gst_status_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccGstStatusEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.gst_status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Active` | Not explicitly documented in source SQL. |
| `Cancelled` | Not explicitly documented in source SQL. |
| `Suspended` | Not explicitly documented in source SQL. |

### `acc_gst_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccGstTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.gst_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `CGST` | Not explicitly documented in source SQL. |
| `SGST` | Not explicitly documented in source SQL. |
| `IGST` | Not explicitly documented in source SQL. |
| `UTGST` | Not explicitly documented in source SQL. |
| `Cess` | Not explicitly documented in source SQL. |

### `acc_hsn_details_mode_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccHsnDetailsModeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.hsn_sac_details`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `As per Company` | Not explicitly documented in source SQL. |
| `As per Stock Group` | Not explicitly documented in source SQL. |
| `Specify Details Here` | Not explicitly documented in source SQL. |

### `acc_hsn_source_mode_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccHsnSourceModeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.source_of_details`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `As per Company` | Not explicitly documented in source SQL. |
| `As per Stock Group` | Not explicitly documented in source SQL. |
| `As per Stock Item` | Not explicitly documented in source SQL. |
| `Specify Details Here` | Not explicitly documented in source SQL. |

### `acc_ledger_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccLedgerTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledgers.type_of_ledger`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Not Applicable` | Not explicitly documented in source SQL. |
| `Invoice Rounding` | Not explicitly documented in source SQL. |
| `Discount` | Not explicitly documented in source SQL. |

### `acc_method_calc_duty_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccMethodCalcDutyEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.method_of_calculation_duty`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `On Total Sales` | Not explicitly documented in source SQL. |
| `On Net Sales` | Not explicitly documented in source SQL. |
| `On Assessable Value` | Not explicitly documented in source SQL. |

### `acc_nett_balance_report_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccNettBalanceReportEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_group_master.nett_balance_report`, `public.acc_ledger_groups.nett_balance_report`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Debit` | Not explicitly documented in source SQL. |
| `Credit` | Not explicitly documented in source SQL. |
| `Both` | Not explicitly documented in source SQL. |

### `acc_numbering_mode_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccNumberingModeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_voucher_types.numbering_mode`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Auto` | Not explicitly documented in source SQL. |
| `Manual` | Not explicitly documented in source SQL. |

### `acc_party_tax_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccPartyTaxTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax.tax_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `None` | Not explicitly documented in source SQL. |
| `TDS` | Not explicitly documented in source SQL. |
| `TCS` | Not explicitly documented in source SQL. |

### `acc_payment_mode_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccPaymentModeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_vouchers.payment_mode`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Cash` | Not explicitly documented in source SQL. |
| `Bank` | Not explicitly documented in source SQL. |
| `UPI` | Not explicitly documented in source SQL. |
| `Cheque` | Not explicitly documented in source SQL. |
| `Online` | Not explicitly documented in source SQL. |
| `NEFT` | Not explicitly documented in source SQL. |
| `RTGS` | Not explicitly documented in source SQL. |
| `Other` | Not explicitly documented in source SQL. |

### `acc_rounding_method_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccRoundingMethodEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledgers.rounding_method`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Not Applicable` | Not explicitly documented in source SQL. |
| `Normal Rounding` | Not explicitly documented in source SQL. |
| `Downward Rounding` | Not explicitly documented in source SQL. |
| `Upward Rounding` | Not explicitly documented in source SQL. |

### `acc_system_group_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccSystemGroupTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_groups.system_group_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Primary` | Not explicitly documented in source SQL. |
| `Sundry Debtors` | Not explicitly documented in source SQL. |
| `Sundry Creditors` | Not explicitly documented in source SQL. |
| `Bank Accounts` | Not explicitly documented in source SQL. |
| `Cash in Hand` | Not explicitly documented in source SQL. |
| `Stock in Hand` | Not explicitly documented in source SQL. |
| `Sales Accounts` | Not explicitly documented in source SQL. |
| `Purchase Accounts` | Not explicitly documented in source SQL. |
| `Direct Income` | Not explicitly documented in source SQL. |
| `Direct Expenses` | Not explicitly documented in source SQL. |
| `Indirect Income` | Not explicitly documented in source SQL. |
| `Indirect Expenses` | Not explicitly documented in source SQL. |
| `Custom` | Not explicitly documented in source SQL. |

### `acc_tax_type_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccTaxTypeEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_voucher_entries.tax_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `None` | Not explicitly documented in source SQL. |
| `CGST` | Not explicitly documented in source SQL. |
| `SGST` | Not explicitly documented in source SQL. |
| `IGST` | Not explicitly documented in source SQL. |
| `TDS` | Not explicitly documented in source SQL. |
| `TCS` | Not explicitly documented in source SQL. |

### `acc_taxability_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccTaxabilityEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.taxability`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Taxable` | Not explicitly documented in source SQL. |
| `Exempt` | Not explicitly documented in source SQL. |
| `Nil Rated` | Not explicitly documented in source SQL. |

### `acc_type_of_supply_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccTypeOfSupplyEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_ledger_tax_config.type_of_supply`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Goods` | Not explicitly documented in source SQL. |
| `Services` | Not explicitly documented in source SQL. |

### `acc_voucher_class_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccVoucherClassEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_voucher_types.class`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Receipt` | Not explicitly documented in source SQL. |
| `Payment` | Not explicitly documented in source SQL. |
| `Contra` | Not explicitly documented in source SQL. |
| `Journal` | Not explicitly documented in source SQL. |
| `Sales` | Not explicitly documented in source SQL. |
| `Purchase` | Not explicitly documented in source SQL. |
| `Debit Note` | Not explicitly documented in source SQL. |
| `Credit Note` | Not explicitly documented in source SQL. |
| `LoanDisbursement` | Not explicitly documented in source SQL. |
| `LoanRepayment` | Not explicitly documented in source SQL. |
| `VehicleExpense` | Not explicitly documented in source SQL. |

### `acc_voucher_group_status_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccVoucherGroupStatusEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_voucher_groups.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Open` | Not explicitly documented in source SQL. |
| `Closed` | Not explicitly documented in source SQL. |
| `Cancelled` | Not explicitly documented in source SQL. |

### `acc_voucher_status_enum`

- **Schema:** `public`
- **Source SQL File:** `Autofinex_account_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AccVoucherStatusEnum`
- **Purpose:** PostgreSQL custom ENUM type used for domain value enforcement.
- **Used By Table Columns:** `public.acc_vouchers.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `Draft` | Not explicitly documented in source SQL. |
| `Posted` | Not explicitly documented in source SQL. |
| `Cancelled` | Not explicitly documented in source SQL. |

## AI Assistant & Voice AI ENUMs (5)

*Source File:* `AutoFinex_ai_voice_schema.sql`

### `ai_conversation_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AiConversationStatusEnum`
- **Purpose:** Resolution status of an AI conversation in `ai_conversations`.
- **Used By Table Columns:** `public.ai_conversations.status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `active` | Not explicitly documented in source SQL. |
| `resolved` | Not explicitly documented in source SQL. |
| `pending` | Not explicitly documented in source SQL. |
| `escalated` | Not explicitly documented in source SQL. |

### `ai_memory_category_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AiMemoryCategoryEnum`
- **Purpose:** Semantic classification of extracted customer facts in `ai_customer_memory`.
- **Used By Table Columns:** `public.ai_customer_memory.memory_category`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `preference` | Not explicitly documented in source SQL. |
| `complaint` | Not explicitly documented in source SQL. |
| `financial_fact` | Not explicitly documented in source SQL. |
| `interaction_summary` | Not explicitly documented in source SQL. |
| `risk_indicator` | Not explicitly documented in source SQL. |

### `ai_sender_type_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AiSenderTypeEnum`
- **Purpose:** Message sender role in `ai_messages`.
- **Used By Table Columns:** `public.ai_messages.sender_type`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `ai` | Not explicitly documented in source SQL. |
| `customer` | Not explicitly documented in source SQL. |
| `staff` | Not explicitly documented in source SQL. |
| `system` | Not explicitly documented in source SQL. |

### `ai_sentiment_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `AiSentimentEnum`
- **Purpose:** Sentiment polarity across `ai_conversations`, `ai_messages`, and `ai_telecalling_call_logs`.
- **Used By Table Columns:** `public.ai_conversations.sentiment`, `public.ai_messages.sentiment`, `public.ai_telecalling_call_logs.sentiment`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `positive` | Not explicitly documented in source SQL. |
| `neutral` | Not explicitly documented in source SQL. |
| `negative` | Not explicitly documented in source SQL. |

### `lead_call_status_enum`

- **Schema:** `public`
- **Source SQL File:** `AutoFinex_ai_voice_schema.sql`
- **Python Reference Enum:** `03_PYTHON_MODELS/enums.py` -> `LeadCallStatusEnum`
- **Purpose:** Dialing lifecycle status across `ai_telecalling_leads` and `ai_telecalling_call_logs`.
- **Used By Table Columns:** `public.ai_telecalling_leads.call_status`, `public.ai_telecalling_call_logs.call_status`

| Exact PostgreSQL Value | Meaning / Usage |
|---|---|
| `uncalled` | Not explicitly documented in source SQL. |
| `connecting` | Not explicitly documented in source SQL. |
| `speaking` | Not explicitly documented in source SQL. |
| `not_responded` | Not explicitly documented in source SQL. |
| `completed` | Not explicitly documented in source SQL. |
| `failed` | Not explicitly documented in source SQL. |
| `scheduled` | Not explicitly documented in source SQL. |
| `suppressed` | Not explicitly documented in source SQL. |
