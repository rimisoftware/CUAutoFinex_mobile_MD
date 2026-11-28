"""AutoFinex PostgreSQL ENUM Definitions (Python Reference Models).

Contains all 99 PostgreSQL custom ENUM types across:
  - AutoFinex_final_schema.sql (57 ENUMs)
  - Autofinex_account_schema.sql (37 ENUMs)
  - AutoFinex_ai_voice_schema.sql (5 ENUMs)

RULES:
  - Every enum value preserves exact PostgreSQL spelling and capitalization.
  - When binding to SQLAlchemy 2.x columns, use:
      sa.Enum(MyEnum, name='<pg_enum_name>', values_callable=lambda obj: [e.value for e in obj], create_type=False)
"""

from __future__ import annotations

from enum import Enum

# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.active_cancelled_enum
class ActiveCancelledEnum(str, Enum):
    ACTIVE = 'active'
    CANCELLED = 'cancelled'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.addon_status_enum
class AddonStatusEnum(str, Enum):
    ACTIVE = 'active'
    EXPIRED = 'expired'
    CANCELLED = 'cancelled'
    PAYMENT_PENDING = 'payment_pending'
    SUSPENDED = 'suspended'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.address_entity_type_enum
class AddressEntityTypeEnum(str, Enum):
    CUSTOMER = 'customer'
    GUARDIAN = 'guardian'
    USER = 'user'
    FINANCE = 'finance'
    NEW_CUSTOMER = 'new_customer'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.assignment_priority_enum
class AssignmentPriorityEnum(str, Enum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'
    URGENT = 'urgent'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.assignment_status_enum
class AssignmentStatusEnum(str, Enum):
    PENDING = 'pending'
    VISITED = 'visited'
    COLLECTED = 'collected'
    FAILED = 'failed'
    REASSIGNED = 'reassigned'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.billing_cycle_enum
class BillingCycleEnum(str, Enum):
    MONTHLY = 'monthly'
    QUARTERLY = 'quarterly'
    HALF_YEARLY = 'half_yearly'
    YEARLY = 'yearly'
    ONE_TIME = 'one_time'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.body_type_enum
class BodyTypeEnum(str, Enum):
    SEDAN = 'sedan'
    HATCHBACK = 'hatchback'
    SUV = 'suv'
    MUV = 'muv'
    COUPE = 'coupe'
    CONVERTIBLE = 'convertible'
    SCOOTER = 'scooter'
    BIKE = 'bike'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.cancellation_reason_enum
class CancellationReasonEnum(str, Enum):
    VEHICLE_NOT_AVAILABLE = 'vehicle_not_available'
    LOAN_TERMS_UNACCEPTABLE = 'loan_terms_unacceptable'
    CHANGED_MIND = 'changed_mind'
    BETTER_OFFER = 'better_offer'
    FINANCIAL_ISSUES = 'financial_issues'
    FOUND_ANOTHER_VEHICLE = 'found_another_vehicle'
    OTHER = 'other'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.cancellation_status_enum
class CancellationStatusEnum(str, Enum):
    REQUESTED = 'requested'
    APPROVED = 'approved'
    REJECTED = 'rejected'
    REFUND_PROCESSING = 'refund_processing'
    REFUND_COMPLETED = 'refund_completed'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.checklist_item_enum
class ChecklistItemEnum(str, Enum):
    DOCUMENTS_SIGNED = 'documents_signed'
    VEHICLE_DELIVERED = 'vehicle_delivered'
    PAYMENT_RECEIVED = 'payment_received'
    RC_TRANSFER = 'rc_transfer'
    INSURANCE_TRANSFER = 'insurance_transfer'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.contact_entity_type_enum
class ContactEntityTypeEnum(str, Enum):
    CUSTOMER = 'customer'
    GUARDIAN = 'guardian'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.contact_number_type_enum
class ContactNumberTypeEnum(str, Enum):
    MOBILE = 'mobile'
    LANDLINE = 'landline'
    WORK = 'work'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.deal_type_enum
class DealTypeEnum(str, Enum):
    FINANCE = 'finance'
    CONSULTING = 'consulting'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.doc_status_enum
class DocStatusEnum(str, Enum):
    NOT_ISSUED = 'not_issued'
    ISSUED = 'issued'
    DELIVERED = 'delivered'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.finance_brand_asset_enum
class FinanceBrandAssetEnum(str, Enum):
    WEB_LOGO = 'web_logo'
    PRINT_LOGO = 'print_logo'
    APP_LOGO = 'app_logo'
    DIGITAL_SEAL = 'digital_seal'
    AUTHORIZED_SIGN = 'authorized_sign'
    LETTERHEAD_BANNER = 'letterhead_banner'
    WATERMARK_LOGO = 'watermark_logo'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.fuel_type_enum
class FuelTypeEnum(str, Enum):
    PETROL = 'petrol'
    DIESEL = 'diesel'
    ELECTRIC = 'electric'
    CNG = 'cng'
    HYBRID = 'hybrid'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.govt_id_type_enum
class GovtIdTypeEnum(str, Enum):
    PAN_CARD = 'pan_card'
    VOTER_ID = 'voter_id'
    DRIVING_LICENSE = 'driving_license'
    OTHER = 'other'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.history_entry_type_enum
class HistoryEntryTypeEnum(str, Enum):
    CALL = 'call'
    RC_BOOK = 'rc_book'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.invitation_status_enum
class InvitationStatusEnum(str, Enum):
    PENDING = 'pending'
    ACCEPTED = 'accepted'
    EXPIRED = 'expired'
    CANCELLED = 'cancelled'
    DECLINED = 'declined'
    EXHAUSTED = 'exhausted'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.kyc_document_side_enum
class KycDocumentSideEnum(str, Enum):
    FRONT = 'front'
    BACK = 'back'
    SINGLE = 'single'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.kyc_document_type_enum
class KycDocumentTypeEnum(str, Enum):
    CUSTOMER_PHOTO = 'customer_photo'
    GUARDIAN_PHOTO = 'guardian_photo'
    CO_APPLICANT_PHOTO = 'co_applicant_photo'
    USER_PROFILE_PHOTO = 'user_profile_photo'
    USER_SIGNATURE = 'user_signature'
    SIGNATURE = 'signature'
    AADHAR_CARD = 'aadhar_card'
    PAN_CARD = 'pan_card'
    DRIVING_LICENSE = 'driving_license'
    VOTER_ID = 'voter_id'
    PASSPORT = 'passport'
    ADDRESS_PROOF = 'address_proof'
    INCOME_PROOF = 'income_proof'
    BANK_PASSBOOK = 'bank_passbook'
    CANCELLED_CHEQUE = 'cancelled_cheque'
    RATION_CARD = 'ration_card'
    ELECTRICITY_BILL = 'electricity_bill'
    GAS_BILL = 'gas_bill'
    PROPERTY_DOCUMENT = 'property_document'
    PROPERTY_PHOTO = 'property_photo'
    VEHICLE_PHOTO = 'vehicle_photo'
    OTHER = 'other'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.kyc_entity_type_enum
class KycEntityTypeEnum(str, Enum):
    CUSTOMER = 'customer'
    GUARDIAN = 'guardian'
    CO_APPLICANT = 'co_applicant'
    NEW_CUSTOMER = 'new_customer'
    FINANCE = 'finance'
    USER = 'user'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.kyc_uploader_type_enum
class KycUploaderTypeEnum(str, Enum):
    STAFF = 'staff'
    CUSTOMER_APP = 'customer_app'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.kyc_verification_status_enum
class KycVerificationStatusEnum(str, Enum):
    PENDING = 'pending'
    VERIFIED = 'verified'
    REJECTED = 'rejected'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.loan_application_status_enum
class LoanApplicationStatusEnum(str, Enum):
    DRAFT = 'draft'
    SUBMITTED = 'submitted'
    UNDER_REVIEW = 'under_review'
    APPROVED = 'approved'
    REJECTED = 'rejected'
    CANCELLED = 'cancelled'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.loan_status_enum
class LoanStatusEnum(str, Enum):
    ACTIVE = 'active'
    CLOSE = 'close'
    SEIZED = 'seized'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.mandate_status_enum
class MandateStatusEnum(str, Enum):
    ACTIVE = 'active'
    PAUSED = 'paused'
    CANCELLED = 'cancelled'
    EXPIRED = 'expired'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.notification_type_enum
class NotificationTypeEnum(str, Enum):
    SYSTEM = 'system'
    PAYMENT_SUCCESS = 'payment_success'
    LOAN = 'loan'
    PROMOTION = 'promotion'
    EMI_REMINDER = 'emi_reminder'
    DOCUMENT_READY = 'document_ready'
    REFERRAL = 'referral'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.occupation_type_enum
class OccupationTypeEnum(str, Enum):
    SALARIED = 'salaried'
    SELF_EMPLOYED = 'self-employed'
    RETIRED = 'retired'
    UNEMPLOYED = 'unemployed'
    STUDENT = 'student'
    OTHER = 'other'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.office_pay_mode_enum
class OfficePayModeEnum(str, Enum):
    CASH = 'Cash'
    UPI = 'UPI'
    BANK = 'Bank'
    ONLINE = 'Online'
    MOBILE_APP = 'Mobile_App'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.office_txn_type_enum
class OfficeTxnTypeEnum(str, Enum):
    INCOME = 'Income'
    EXPENSE = 'Expense'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.online_pay_method_enum
class OnlinePayMethodEnum(str, Enum):
    UPI = 'upi'
    CREDIT_CARD = 'credit_card'
    DEBIT_CARD = 'debit_card'
    NET_BANKING = 'net_banking'
    WALLET = 'wallet'
    BANK_TRANSFER = 'bank_transfer'
    AUTO_PAY = 'auto_pay'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.owner_referral_status_enum
class OwnerReferralStatusEnum(str, Enum):
    PENDING = 'pending'
    APPLIED = 'applied'
    EXPIRED = 'expired'
    REVOKED = 'revoked'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.pay_mode_enum
class PayModeEnum(str, Enum):
    CASH = 'cash'
    ONLINE = 'online'
    BANK = 'bank'
    UPI = 'upi'
    CHEQUE = 'cheque'
    MOBILE_APP = 'mobile_app'
    OTHER = 'other'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.payment_status_enum
class PaymentStatusEnum(str, Enum):
    PENDING = 'pending'
    PARTIAL = 'partial'
    PAID = 'paid'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.payment_transaction_status_enum
class PaymentTransactionStatusEnum(str, Enum):
    INITIATED = 'initiated'
    PENDING = 'pending'
    SUCCESS = 'success'
    FAILED = 'failed'
    CANCELLED = 'cancelled'
    REFUNDED = 'refunded'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.payroll_payment_status_enum
class PayrollPaymentStatusEnum(str, Enum):
    DRAFT = 'draft'
    PROCESSED = 'processed'
    PAID = 'paid'
    ON_HOLD = 'on_hold'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.ptp_call_status_enum
class PtpCallStatusEnum(str, Enum):
    CONNECTED = 'connected'
    NOT_ANSWERED = 'not_answered'
    SWITCHED_OFF = 'switched_off'
    BUSY = 'busy'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.ptp_status_enum
class PtpStatusEnum(str, Enum):
    PENDING = 'pending'
    PAID = 'paid'
    BROKEN = 'broken'
    CANCELLED = 'cancelled'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.qr_login_status_enum
class QrLoginStatusEnum(str, Enum):
    PENDING = 'pending'
    SCANNED = 'scanned'
    AUTHENTICATED = 'authenticated'
    EXPIRED = 'expired'
    REVOKED = 'revoked'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.qr_payment_status_enum
class QrPaymentStatusEnum(str, Enum):
    GENERATED = 'generated'
    SCANNED = 'scanned'
    PAID = 'paid'
    EXPIRED = 'expired'
    FAILED = 'failed'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.rc_holder_enum
class RcHolderEnum(str, Enum):
    COMPANY = 'Company'
    CUSTOMER = 'customer'
    THIRD_PARTY = 'third_party'
    PENDING = 'pending'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.rc_status_enum
class RcStatusEnum(str, Enum):
    ORIGINAL = 'original'
    DUPLICATE = 'duplicate'
    NOT_AVAILABLE = 'not_available'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.referral_status_enum
class ReferralStatusEnum(str, Enum):
    PENDING = 'pending'
    CONVERTED = 'converted'
    EXPIRED = 'expired'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.relation_type_enum
class RelationTypeEnum(str, Enum):
    SON_OF = 'S/O'
    DAUGHTER_OF = 'D/O'
    FATHER_OF = 'F/O'
    WIFE_OF = 'W/O'
    MOTHER_OF = 'M/O'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.rewards_txn_type_enum
class RewardsTxnTypeEnum(str, Enum):
    EARNED = 'earned'
    REDEEMED = 'redeemed'
    EXPIRED = 'expired'
    ADJUSTED = 'adjusted'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.salary_advance_status_enum
class SalaryAdvanceStatusEnum(str, Enum):
    REQUESTED = 'requested'
    APPROVED = 'approved'
    DISBURSED = 'disbursed'
    DEDUCTED = 'deducted'
    REJECTED = 'rejected'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.seizing_status_enum
class SeizingStatusEnum(str, Enum):
    PENDING = 'Pending'
    PAID = 'Paid'
    CANCELLED = 'Cancelled'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.subscription_status_enum
class SubscriptionStatusEnum(str, Enum):
    ACTIVE = 'active'
    EXPIRED = 'expired'
    CANCELLED = 'cancelled'
    TRIAL = 'trial'
    PAYMENT_PENDING = 'payment_pending'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.support_priority_enum
class SupportPriorityEnum(str, Enum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'
    URGENT = 'urgent'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.support_ticket_status_enum
class SupportTicketStatusEnum(str, Enum):
    OPEN = 'open'
    IN_PROGRESS = 'in_progress'
    RESOLVED = 'resolved'
    CLOSED = 'closed'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.terms_type_enum
class TermsTypeEnum(str, Enum):
    PRE_BOOKING = 'pre_booking'
    LOAN_AGREEMENT = 'loan_agreement'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.transmission_enum
class TransmissionEnum(str, Enum):
    MANUAL = 'manual'
    AUTOMATIC = 'automatic'
    CVT = 'cvt'
    AMT = 'amt'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.user_role_enum
class UserRoleEnum(str, Enum):
    OWNER = 'owner'
    ADMIN = 'admin'
    AGENT = 'agent'
    STAFF = 'staff'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.variance_status_enum
class VarianceStatusEnum(str, Enum):
    MATCHED = 'matched'
    VARIANCE = 'variance'
    PENDING = 'pending'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.vehicle_media_type_enum
class VehicleMediaTypeEnum(str, Enum):
    FRONT = 'front'
    SIDE = 'side'
    BACK = 'back'
    INTERIOR = 'interior'
    ADDITIONAL = 'additional'
    VIDEO = 'video'


# Source: AutoFinex_final_schema.sql | Schema: public | PostgreSQL ENUM: public.vehicle_status_enum
class VehicleStatusEnum(str, Enum):
    AVAILABLE = 'available'
    HOSTED = 'hosted'
    SALES = 'sales'
    SEIZED = 'seized'
    SOLD = 'sold'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_allocation_method_enum
class AccAllocationMethodEnum(str, Enum):
    BY_QUANTITY = 'By Quantity'
    BY_VALUE = 'By Value'
    NOT_APPLICABLE = 'Not Applicable'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_appropriation_method_enum
class AccAppropriationMethodEnum(str, Enum):
    NOT_APPLICABLE = 'Not Applicable'
    APPROPRIATE_BY_VALUE = 'Appropriate by Value'
    APPROPRIATE_BY_QUANTITY = 'Appropriate by Quantity'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_audit_action_enum
class AccAuditActionEnum(str, Enum):
    INSERT = 'INSERT'
    UPDATE = 'UPDATE'
    DELETE = 'DELETE'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_bank_acc_type_enum
class AccBankAccTypeEnum(str, Enum):
    SAVINGS = 'Savings'
    CURRENT = 'Current'
    CASH_CREDIT = 'Cash Credit'
    OVERDRAFT = 'Overdraft'
    LOAN_AC = 'Loan A/c'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_bank_txn_type_enum
class AccBankTxnTypeEnum(str, Enum):
    ATM = 'ATM'
    CARD = 'Card'
    CHEQUE = 'Cheque'
    ECS = 'ECS'
    E_FUND_TRANSFER = 'e-Fund Transfer'
    ELECTRONIC_CHEQUE = 'Electronic Cheque'
    ELECTRONIC_DD_PO = 'Electronic DD/PO'
    OTHERS = 'Others'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_bill_ref_type_enum
class AccBillRefTypeEnum(str, Enum):
    NEW_REF = 'New Ref'
    AGST_REF = 'Agst Ref'
    ON_ACCOUNT = 'On Account'
    ADVANCE = 'Advance'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_buyer_type_enum
class AccBuyerTypeEnum(str, Enum):
    INDIVIDUAL = 'Individual'
    COMPANY = 'Company'
    GOVERNMENT = 'Government'
    EXPORTER = 'Exporter'
    SEZ = 'SEZ'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_cess_type_enum
class AccCessTypeEnum(str, Enum):
    VALOREM = 'Valorem'
    QUANTUM = 'Quantum'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_deductee_type_enum
class AccDeducteeTypeEnum(str, Enum):
    INDIVIDUAL = 'Individual'
    HUF = 'HUF'
    FIRM = 'Firm'
    COMPANY = 'Company'
    TRUST = 'Trust'
    GOVERNMENT = 'Government'
    AOP = 'AOP'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_default_supply_type_enum
class AccDefaultSupplyTypeEnum(str, Enum):
    B2B = 'B2B'
    SEZ = 'SEZ'
    EXPORT = 'Export'
    DEEMED_EXPORT = 'Deemed Export'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_default_transport_mode_enum
class AccDefaultTransportModeEnum(str, Enum):
    ROAD = 'Road'
    RAIL = 'Rail'
    AIR = 'Air'
    SHIP = 'Ship'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_duty_calc_based_enum
class AccDutyCalcBasedEnum(str, Enum):
    ON_TOTAL_SALES = 'On Total Sales'
    ON_CURRENT_SUBTOTAL = 'On Current Subtotal'
    ON_ITEM_RATE = 'On Item Rate'
    ON_TDS_TCS_ASSESSABLE_VALUE = 'On TDS/TCS Assessable Value'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_duty_tax_type_enum
class AccDutyTaxTypeEnum(str, Enum):
    GST = 'GST'
    TCS = 'TCS'
    TDS = 'TDS'
    OTHERS = 'Others'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_emi_type_enum
class AccEmiTypeEnum(str, Enum):
    EMI = 'EMI'
    BULLET = 'Bullet'
    DAILY = 'Daily'
    WEEKLY = 'Weekly'
    CUSTOM = 'Custom'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_entry_type_enum
class AccEntryTypeEnum(str, Enum):
    DR = 'Dr'
    CR = 'Cr'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_flushing_method_enum
class AccFlushingMethodEnum(str, Enum):
    DEFAULT = 'Default'
    CASH_BASIS = 'Cash Basis'
    ACCRUAL_BASIS = 'Accrual Basis'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_group_nature_enum
class AccGroupNatureEnum(str, Enum):
    ASSETS = 'Assets'
    LIABILITIES = 'Liabilities'
    INCOME = 'Income'
    EXPENSES = 'Expenses'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_gst_applicability_enum
class AccGstApplicabilityEnum(str, Enum):
    APPLICABLE = 'Applicable'
    NOT_APPLICABLE = 'Not Applicable'
    UNDEFINED = 'Undefined'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_gst_reg_type_enum
class AccGstRegTypeEnum(str, Enum):
    REGULAR = 'Regular'
    COMPOSITION = 'Composition'
    UNREGISTERED = 'Unregistered'
    CONSUMER = 'Consumer'
    OVERSEAS = 'Overseas'
    SEZ_UNIT = 'SEZ Unit'
    SEZ_DEVELOPER = 'SEZ Developer'
    DEEMED_EXPORT = 'Deemed Export'
    TAX_DEDUCTOR = 'Tax Deductor'
    TAX_COLLECTOR_ECOMMERCE = 'Tax Collector (E-Commerce)'
    INPUT_SERVICE_DISTRIBUTOR = 'Input Service Distributor'
    UIN_HOLDER = 'UIN Holder'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_gst_status_enum
class AccGstStatusEnum(str, Enum):
    ACTIVE = 'Active'
    CANCELLED = 'Cancelled'
    SUSPENDED = 'Suspended'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_gst_type_enum
class AccGstTypeEnum(str, Enum):
    CGST = 'CGST'
    SGST = 'SGST'
    IGST = 'IGST'
    UTGST = 'UTGST'
    CESS = 'Cess'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_hsn_details_mode_enum
class AccHsnDetailsModeEnum(str, Enum):
    AS_PER_COMPANY = 'As per Company'
    AS_PER_STOCK_GROUP = 'As per Stock Group'
    SPECIFY_DETAILS_HERE = 'Specify Details Here'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_hsn_source_mode_enum
class AccHsnSourceModeEnum(str, Enum):
    AS_PER_COMPANY = 'As per Company'
    AS_PER_STOCK_GROUP = 'As per Stock Group'
    AS_PER_STOCK_ITEM = 'As per Stock Item'
    SPECIFY_DETAILS_HERE = 'Specify Details Here'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_ledger_type_enum
class AccLedgerTypeEnum(str, Enum):
    NOT_APPLICABLE = 'Not Applicable'
    INVOICE_ROUNDING = 'Invoice Rounding'
    DISCOUNT = 'Discount'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_method_calc_duty_enum
class AccMethodCalcDutyEnum(str, Enum):
    ON_TOTAL_SALES = 'On Total Sales'
    ON_NET_SALES = 'On Net Sales'
    ON_ASSESSABLE_VALUE = 'On Assessable Value'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_nett_balance_report_enum
class AccNettBalanceReportEnum(str, Enum):
    DEBIT = 'Debit'
    CREDIT = 'Credit'
    BOTH = 'Both'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_numbering_mode_enum
class AccNumberingModeEnum(str, Enum):
    AUTO = 'Auto'
    MANUAL = 'Manual'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_party_tax_type_enum
class AccPartyTaxTypeEnum(str, Enum):
    NONE = 'None'
    TDS = 'TDS'
    TCS = 'TCS'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_payment_mode_enum
class AccPaymentModeEnum(str, Enum):
    CASH = 'Cash'
    BANK = 'Bank'
    UPI = 'UPI'
    CHEQUE = 'Cheque'
    ONLINE = 'Online'
    NEFT = 'NEFT'
    RTGS = 'RTGS'
    OTHER = 'Other'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_rounding_method_enum
class AccRoundingMethodEnum(str, Enum):
    NOT_APPLICABLE = 'Not Applicable'
    NORMAL_ROUNDING = 'Normal Rounding'
    DOWNWARD_ROUNDING = 'Downward Rounding'
    UPWARD_ROUNDING = 'Upward Rounding'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_system_group_type_enum
class AccSystemGroupTypeEnum(str, Enum):
    PRIMARY = 'Primary'
    SUNDRY_DEBTORS = 'Sundry Debtors'
    SUNDRY_CREDITORS = 'Sundry Creditors'
    BANK_ACCOUNTS = 'Bank Accounts'
    CASH_IN_HAND = 'Cash in Hand'
    STOCK_IN_HAND = 'Stock in Hand'
    SALES_ACCOUNTS = 'Sales Accounts'
    PURCHASE_ACCOUNTS = 'Purchase Accounts'
    DIRECT_INCOME = 'Direct Income'
    DIRECT_EXPENSES = 'Direct Expenses'
    INDIRECT_INCOME = 'Indirect Income'
    INDIRECT_EXPENSES = 'Indirect Expenses'
    CUSTOM = 'Custom'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_tax_type_enum
class AccTaxTypeEnum(str, Enum):
    NONE = 'None'
    CGST = 'CGST'
    SGST = 'SGST'
    IGST = 'IGST'
    TDS = 'TDS'
    TCS = 'TCS'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_taxability_enum
class AccTaxabilityEnum(str, Enum):
    TAXABLE = 'Taxable'
    EXEMPT = 'Exempt'
    NIL_RATED = 'Nil Rated'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_type_of_supply_enum
class AccTypeOfSupplyEnum(str, Enum):
    GOODS = 'Goods'
    SERVICES = 'Services'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_voucher_class_enum
class AccVoucherClassEnum(str, Enum):
    RECEIPT = 'Receipt'
    PAYMENT = 'Payment'
    CONTRA = 'Contra'
    JOURNAL = 'Journal'
    SALES = 'Sales'
    PURCHASE = 'Purchase'
    DEBIT_NOTE = 'Debit Note'
    CREDIT_NOTE = 'Credit Note'
    LOANDISBURSEMENT = 'LoanDisbursement'
    LOANREPAYMENT = 'LoanRepayment'
    VEHICLEEXPENSE = 'VehicleExpense'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_voucher_group_status_enum
class AccVoucherGroupStatusEnum(str, Enum):
    OPEN = 'Open'
    CLOSED = 'Closed'
    CANCELLED = 'Cancelled'


# Source: Autofinex_account_schema.sql | Schema: public | PostgreSQL ENUM: public.acc_voucher_status_enum
class AccVoucherStatusEnum(str, Enum):
    DRAFT = 'Draft'
    POSTED = 'Posted'
    CANCELLED = 'Cancelled'


# Source: AutoFinex_ai_voice_schema.sql | Schema: public | PostgreSQL ENUM: public.ai_conversation_status_enum
class AiConversationStatusEnum(str, Enum):
    ACTIVE = 'active'
    RESOLVED = 'resolved'
    PENDING = 'pending'
    ESCALATED = 'escalated'


# Source: AutoFinex_ai_voice_schema.sql | Schema: public | PostgreSQL ENUM: public.ai_memory_category_enum
class AiMemoryCategoryEnum(str, Enum):
    PREFERENCE = 'preference'
    COMPLAINT = 'complaint'
    FINANCIAL_FACT = 'financial_fact'
    INTERACTION_SUMMARY = 'interaction_summary'
    RISK_INDICATOR = 'risk_indicator'


# Source: AutoFinex_ai_voice_schema.sql | Schema: public | PostgreSQL ENUM: public.ai_sender_type_enum
class AiSenderTypeEnum(str, Enum):
    AI = 'ai'
    CUSTOMER = 'customer'
    STAFF = 'staff'
    SYSTEM = 'system'


# Source: AutoFinex_ai_voice_schema.sql | Schema: public | PostgreSQL ENUM: public.ai_sentiment_enum
class AiSentimentEnum(str, Enum):
    POSITIVE = 'positive'
    NEUTRAL = 'neutral'
    NEGATIVE = 'negative'


# Source: AutoFinex_ai_voice_schema.sql | Schema: public | PostgreSQL ENUM: public.lead_call_status_enum
class LeadCallStatusEnum(str, Enum):
    UNCALLED = 'uncalled'
    CONNECTING = 'connecting'
    SPEAKING = 'speaking'
    NOT_RESPONDED = 'not_responded'
    COMPLETED = 'completed'
    FAILED = 'failed'
    SCHEDULED = 'scheduled'
    SUPPRESSED = 'suppressed'


# Mapping from Python Enum class to exact PostgreSQL ENUM type name
PG_ENUM_TYPE_NAMES: dict[type[Enum], str] = {
    ActiveCancelledEnum: 'active_cancelled_enum',
    AddonStatusEnum: 'addon_status_enum',
    AddressEntityTypeEnum: 'address_entity_type_enum',
    AssignmentPriorityEnum: 'assignment_priority_enum',
    AssignmentStatusEnum: 'assignment_status_enum',
    BillingCycleEnum: 'billing_cycle_enum',
    BodyTypeEnum: 'body_type_enum',
    CancellationReasonEnum: 'cancellation_reason_enum',
    CancellationStatusEnum: 'cancellation_status_enum',
    ChecklistItemEnum: 'checklist_item_enum',
    ContactEntityTypeEnum: 'contact_entity_type_enum',
    ContactNumberTypeEnum: 'contact_number_type_enum',
    DealTypeEnum: 'deal_type_enum',
    DocStatusEnum: 'doc_status_enum',
    FinanceBrandAssetEnum: 'finance_brand_asset_enum',
    FuelTypeEnum: 'fuel_type_enum',
    GovtIdTypeEnum: 'govt_id_type_enum',
    HistoryEntryTypeEnum: 'history_entry_type_enum',
    InvitationStatusEnum: 'invitation_status_enum',
    KycDocumentSideEnum: 'kyc_document_side_enum',
    KycDocumentTypeEnum: 'kyc_document_type_enum',
    KycEntityTypeEnum: 'kyc_entity_type_enum',
    KycUploaderTypeEnum: 'kyc_uploader_type_enum',
    KycVerificationStatusEnum: 'kyc_verification_status_enum',
    LoanApplicationStatusEnum: 'loan_application_status_enum',
    LoanStatusEnum: 'loan_status_enum',
    MandateStatusEnum: 'mandate_status_enum',
    NotificationTypeEnum: 'notification_type_enum',
    OccupationTypeEnum: 'occupation_type_enum',
    OfficePayModeEnum: 'office_pay_mode_enum',
    OfficeTxnTypeEnum: 'office_txn_type_enum',
    OnlinePayMethodEnum: 'online_pay_method_enum',
    OwnerReferralStatusEnum: 'owner_referral_status_enum',
    PayModeEnum: 'pay_mode_enum',
    PaymentStatusEnum: 'payment_status_enum',
    PaymentTransactionStatusEnum: 'payment_transaction_status_enum',
    PayrollPaymentStatusEnum: 'payroll_payment_status_enum',
    PtpCallStatusEnum: 'ptp_call_status_enum',
    PtpStatusEnum: 'ptp_status_enum',
    QrLoginStatusEnum: 'qr_login_status_enum',
    QrPaymentStatusEnum: 'qr_payment_status_enum',
    RcHolderEnum: 'rc_holder_enum',
    RcStatusEnum: 'rc_status_enum',
    ReferralStatusEnum: 'referral_status_enum',
    RelationTypeEnum: 'relation_type_enum',
    RewardsTxnTypeEnum: 'rewards_txn_type_enum',
    SalaryAdvanceStatusEnum: 'salary_advance_status_enum',
    SeizingStatusEnum: 'seizing_status_enum',
    SubscriptionStatusEnum: 'subscription_status_enum',
    SupportPriorityEnum: 'support_priority_enum',
    SupportTicketStatusEnum: 'support_ticket_status_enum',
    TermsTypeEnum: 'terms_type_enum',
    TransmissionEnum: 'transmission_enum',
    UserRoleEnum: 'user_role_enum',
    VarianceStatusEnum: 'variance_status_enum',
    VehicleMediaTypeEnum: 'vehicle_media_type_enum',
    VehicleStatusEnum: 'vehicle_status_enum',
    AccAllocationMethodEnum: 'acc_allocation_method_enum',
    AccAppropriationMethodEnum: 'acc_appropriation_method_enum',
    AccAuditActionEnum: 'acc_audit_action_enum',
    AccBankAccTypeEnum: 'acc_bank_acc_type_enum',
    AccBankTxnTypeEnum: 'acc_bank_txn_type_enum',
    AccBillRefTypeEnum: 'acc_bill_ref_type_enum',
    AccBuyerTypeEnum: 'acc_buyer_type_enum',
    AccCessTypeEnum: 'acc_cess_type_enum',
    AccDeducteeTypeEnum: 'acc_deductee_type_enum',
    AccDefaultSupplyTypeEnum: 'acc_default_supply_type_enum',
    AccDefaultTransportModeEnum: 'acc_default_transport_mode_enum',
    AccDutyCalcBasedEnum: 'acc_duty_calc_based_enum',
    AccDutyTaxTypeEnum: 'acc_duty_tax_type_enum',
    AccEmiTypeEnum: 'acc_emi_type_enum',
    AccEntryTypeEnum: 'acc_entry_type_enum',
    AccFlushingMethodEnum: 'acc_flushing_method_enum',
    AccGroupNatureEnum: 'acc_group_nature_enum',
    AccGstApplicabilityEnum: 'acc_gst_applicability_enum',
    AccGstRegTypeEnum: 'acc_gst_reg_type_enum',
    AccGstStatusEnum: 'acc_gst_status_enum',
    AccGstTypeEnum: 'acc_gst_type_enum',
    AccHsnDetailsModeEnum: 'acc_hsn_details_mode_enum',
    AccHsnSourceModeEnum: 'acc_hsn_source_mode_enum',
    AccLedgerTypeEnum: 'acc_ledger_type_enum',
    AccMethodCalcDutyEnum: 'acc_method_calc_duty_enum',
    AccNettBalanceReportEnum: 'acc_nett_balance_report_enum',
    AccNumberingModeEnum: 'acc_numbering_mode_enum',
    AccPartyTaxTypeEnum: 'acc_party_tax_type_enum',
    AccPaymentModeEnum: 'acc_payment_mode_enum',
    AccRoundingMethodEnum: 'acc_rounding_method_enum',
    AccSystemGroupTypeEnum: 'acc_system_group_type_enum',
    AccTaxTypeEnum: 'acc_tax_type_enum',
    AccTaxabilityEnum: 'acc_taxability_enum',
    AccTypeOfSupplyEnum: 'acc_type_of_supply_enum',
    AccVoucherClassEnum: 'acc_voucher_class_enum',
    AccVoucherGroupStatusEnum: 'acc_voucher_group_status_enum',
    AccVoucherStatusEnum: 'acc_voucher_status_enum',
    AiConversationStatusEnum: 'ai_conversation_status_enum',
    AiMemoryCategoryEnum: 'ai_memory_category_enum',
    AiSenderTypeEnum: 'ai_sender_type_enum',
    AiSentimentEnum: 'ai_sentiment_enum',
    LeadCallStatusEnum: 'lead_call_status_enum',
}

__all__ = [
    'ActiveCancelledEnum',
    'AddonStatusEnum',
    'AddressEntityTypeEnum',
    'AssignmentPriorityEnum',
    'AssignmentStatusEnum',
    'BillingCycleEnum',
    'BodyTypeEnum',
    'CancellationReasonEnum',
    'CancellationStatusEnum',
    'ChecklistItemEnum',
    'ContactEntityTypeEnum',
    'ContactNumberTypeEnum',
    'DealTypeEnum',
    'DocStatusEnum',
    'FinanceBrandAssetEnum',
    'FuelTypeEnum',
    'GovtIdTypeEnum',
    'HistoryEntryTypeEnum',
    'InvitationStatusEnum',
    'KycDocumentSideEnum',
    'KycDocumentTypeEnum',
    'KycEntityTypeEnum',
    'KycUploaderTypeEnum',
    'KycVerificationStatusEnum',
    'LoanApplicationStatusEnum',
    'LoanStatusEnum',
    'MandateStatusEnum',
    'NotificationTypeEnum',
    'OccupationTypeEnum',
    'OfficePayModeEnum',
    'OfficeTxnTypeEnum',
    'OnlinePayMethodEnum',
    'OwnerReferralStatusEnum',
    'PayModeEnum',
    'PaymentStatusEnum',
    'PaymentTransactionStatusEnum',
    'PayrollPaymentStatusEnum',
    'PtpCallStatusEnum',
    'PtpStatusEnum',
    'QrLoginStatusEnum',
    'QrPaymentStatusEnum',
    'RcHolderEnum',
    'RcStatusEnum',
    'ReferralStatusEnum',
    'RelationTypeEnum',
    'RewardsTxnTypeEnum',
    'SalaryAdvanceStatusEnum',
    'SeizingStatusEnum',
    'SubscriptionStatusEnum',
    'SupportPriorityEnum',
    'SupportTicketStatusEnum',
    'TermsTypeEnum',
    'TransmissionEnum',
    'UserRoleEnum',
    'VarianceStatusEnum',
    'VehicleMediaTypeEnum',
    'VehicleStatusEnum',
    'AccAllocationMethodEnum',
    'AccAppropriationMethodEnum',
    'AccAuditActionEnum',
    'AccBankAccTypeEnum',
    'AccBankTxnTypeEnum',
    'AccBillRefTypeEnum',
    'AccBuyerTypeEnum',
    'AccCessTypeEnum',
    'AccDeducteeTypeEnum',
    'AccDefaultSupplyTypeEnum',
    'AccDefaultTransportModeEnum',
    'AccDutyCalcBasedEnum',
    'AccDutyTaxTypeEnum',
    'AccEmiTypeEnum',
    'AccEntryTypeEnum',
    'AccFlushingMethodEnum',
    'AccGroupNatureEnum',
    'AccGstApplicabilityEnum',
    'AccGstRegTypeEnum',
    'AccGstStatusEnum',
    'AccGstTypeEnum',
    'AccHsnDetailsModeEnum',
    'AccHsnSourceModeEnum',
    'AccLedgerTypeEnum',
    'AccMethodCalcDutyEnum',
    'AccNettBalanceReportEnum',
    'AccNumberingModeEnum',
    'AccPartyTaxTypeEnum',
    'AccPaymentModeEnum',
    'AccRoundingMethodEnum',
    'AccSystemGroupTypeEnum',
    'AccTaxTypeEnum',
    'AccTaxabilityEnum',
    'AccTypeOfSupplyEnum',
    'AccVoucherClassEnum',
    'AccVoucherGroupStatusEnum',
    'AccVoucherStatusEnum',
    'AiConversationStatusEnum',
    'AiMemoryCategoryEnum',
    'AiSenderTypeEnum',
    'AiSentimentEnum',
    'LeadCallStatusEnum',
    "PG_ENUM_TYPE_NAMES",
]
