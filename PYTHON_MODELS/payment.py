"""AutoFinex Direct EMI Settlement, Finance Bank Accounts, Payments, Sub-Dues, Auto-Debit & Receipts Models.

13 PostgreSQL tables covering finance company settlement bank accounts, mobile app EMI & down-payment gateway transactions, core EMI payments & partial sub-dues, penalties, dynamic QR payments, eNACH/UPI AutoPay mandates, receipts, and GST loan charge invoices.

Tech Stack: Python 3.12+ | FastAPI | SQLAlchemy 2.x (Async) | Pydantic v2 | PostgreSQL 18+

IMPORTANT:
  - These models mirror the EXISTING PostgreSQL database verbatim.
  - Do NOT alter or redesign database columns directly; submit schema change requests to the DB owner.
  - ForeignKeys referencing unassigned platform/accounting/voice tables (e.g., `public.finance_detail`,
    `public.users`, `public.acc_vouchers`) preserve exact DB constraints. Register stub/full Table
    declarations for those parent tables on `Base.metadata` in your application before metadata reflection.
"""

from __future__ import annotations

from datetime import date, datetime
from decimal import Decimal
from typing import Any, Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import (
    Boolean,
    CHAR,
    CheckConstraint,
    Date,
    DateTime,
    Enum as SAEnum,
    ForeignKey,
    Integer,
    Numeric,
    SmallInteger,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import JSONB, UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .customer import Base
from .enums import (
    ActiveCancelledEnum,
    LoanStatusEnum,
    MandateStatusEnum,
    OnlinePayMethodEnum,
    PayModeEnum,
    PaymentStatusEnum,
    PaymentTransactionStatusEnum,
    QrPaymentStatusEnum,
)


# ==============================================================================
# TABLE: public.finance_bank_accounts (Source: AutoFinex_final_schema.sql:840)
# ==============================================================================

class FinanceBankAccount(Base):
    """Finance company settlement bank/UPI accounts (single is_primary=true enforced by trigger).

    DIRECT SETTLEMENT ROUTING: `trg_enforce_single_primary_bank` ensures at most one `is_primary = true` account per `finance_id`. Mask `account_number` (last 4 digits) before sending to mobile clients; expose full details only to server-side settlement/gateway code.
    """

    __tablename__ = "finance_bank_accounts"
    __table_args__ = (
        UniqueConstraint('finance_id', 'account_number', name='finance_bank_accounts_finance_account_key'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_fba_finance'),
        nullable=False,
    )
    bank_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )
    branch: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    ifsc_code: Mapped[str] = mapped_column(
        String(11),
        nullable=False,
    )
    account_name: Mapped[str] = mapped_column(
        String(200),
        nullable=False,
    )
    account_number: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    upi_id: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    is_primary: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    is_active: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('true'),
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

class FinanceBankAccountBase(BaseModel):
    """Shared user-editable domain schema for `public.finance_bank_accounts`."""

    finance_id: UUID
    bank_name: str = Field(..., max_length=150)
    ifsc_code: str = Field(..., max_length=11)
    account_name: str = Field(..., max_length=200)
    account_number: str = Field(..., max_length=50)
    branch: Optional[str] = Field(default=None, max_length=150)
    upi_id: Optional[str] = Field(default=None, max_length=100)
    is_primary: bool = Field(default=False)
    is_active: bool = Field(default=True)

class FinanceBankAccountCreate(FinanceBankAccountBase):
    """Create request payload for `public.finance_bank_accounts` (excludes DB-generated/server-owned fields)."""

    pass

class FinanceBankAccountUpdate(BaseModel):
    """Partial PATCH request payload for `public.finance_bank_accounts`."""

    finance_id: Optional[UUID] = None
    bank_name: Optional[str] = Field(default=None, max_length=150)
    branch: Optional[str] = Field(default=None, max_length=150)
    ifsc_code: Optional[str] = Field(default=None, max_length=11)
    account_name: Optional[str] = Field(default=None, max_length=200)
    account_number: Optional[str] = Field(default=None, max_length=50)
    upi_id: Optional[str] = Field(default=None, max_length=100)
    is_primary: Optional[bool] = None
    is_active: Optional[bool] = None

class FinanceBankAccountResponse(BaseModel):
    """API response DTO for `public.finance_bank_accounts`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    bank_name: str
    ifsc_code: str
    account_name: str
    account_number: str
    is_primary: bool
    is_active: bool
    created_at: datetime
    updated_at: datetime
    branch: Optional[str] = None
    upi_id: Optional[str] = None

# ==============================================================================
# TABLE: public.mobile_app_payment (Source: AutoFinex_final_schema.sql:2007)
# ==============================================================================

class MobileAppPayment(Base):
    """Customer App online EMI/overdue payment gateway ledger settling directly to finance bank.
    """

    __tablename__ = "mobile_app_payment"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', name='mobile_app_payment_customer_id_fkey'),
        nullable=False,
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', name='mobile_app_payment_finance_id_fkey'),
        nullable=False,
    )
    amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
    )
    payment_for: Mapped[Optional[str]] = mapped_column(
        String(30),
        nullable=True,
        server_default=text("'due_payment'::character varying"),
    )
    method: Mapped[OnlinePayMethodEnum] = mapped_column(
        SAEnum(OnlinePayMethodEnum, name='online_pay_method_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    gateway_name: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    gateway_order_id: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    gateway_payment_id: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    gateway_signature: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    gateway_response: Mapped[Optional[dict[str, Any] | list[Any]]] = mapped_column(
        JSONB,
        nullable=True,
    )
    status: Mapped[Optional[PaymentTransactionStatusEnum]] = mapped_column(
        SAEnum(PaymentTransactionStatusEnum, name='payment_transaction_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'initiated'::payment_transaction_status_enum"),
    )
    failure_reason: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    paid_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    created_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    receipt: Mapped[Optional["Receipt"]] = relationship(back_populates="app_payment", uselist=False)

class MobileAppPaymentBase(BaseModel):
    """Shared user-editable domain schema for `public.mobile_app_payment`."""

    customer_id: UUID
    finance_id: UUID
    amount: Decimal
    method: OnlinePayMethodEnum
    payment_for: Optional[str] = Field(default='due_payment', max_length=30)
    gateway_name: Optional[str] = Field(default=None, max_length=50)
    gateway_order_id: Optional[str] = Field(default=None, max_length=150)
    gateway_payment_id: Optional[str] = Field(default=None, max_length=150)
    gateway_signature: Optional[str] = Field(default=None, max_length=255)
    gateway_response: Optional[dict[str, Any] | list[Any]] = None
    status: Optional[PaymentTransactionStatusEnum] = Field(default=PaymentTransactionStatusEnum('initiated'))
    failure_reason: Optional[str] = None

class MobileAppPaymentCreate(MobileAppPaymentBase):
    """Create request payload for `public.mobile_app_payment` (excludes DB-generated/server-owned fields)."""

    pass

class MobileAppPaymentUpdate(BaseModel):
    """Partial PATCH request payload for `public.mobile_app_payment`."""

    customer_id: Optional[UUID] = None
    finance_id: Optional[UUID] = None
    amount: Optional[Decimal] = None
    payment_for: Optional[str] = Field(default=None, max_length=30)
    method: Optional[OnlinePayMethodEnum] = None
    gateway_name: Optional[str] = Field(default=None, max_length=50)
    gateway_order_id: Optional[str] = Field(default=None, max_length=150)
    gateway_payment_id: Optional[str] = Field(default=None, max_length=150)
    gateway_signature: Optional[str] = Field(default=None, max_length=255)
    gateway_response: Optional[dict[str, Any] | list[Any]] = None
    status: Optional[PaymentTransactionStatusEnum] = None
    failure_reason: Optional[str] = None

class MobileAppPaymentResponse(BaseModel):
    """API response DTO for `public.mobile_app_payment`. Redacts: gateway_response, gateway_signature."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_id: UUID
    finance_id: UUID
    amount: Decimal
    method: OnlinePayMethodEnum
    payment_for: Optional[str] = None
    gateway_name: Optional[str] = None
    gateway_order_id: Optional[str] = None
    gateway_payment_id: Optional[str] = None
    status: Optional[PaymentTransactionStatusEnum] = None
    failure_reason: Optional[str] = None
    paid_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.mobile_down_payment (Source: AutoFinex_final_schema.sql:2029)
# ==============================================================================

class MobileDownPayment(Base):
    """Customer App Step-4 initial/pre-booking/down payment gateway transactions.
    """

    __tablename__ = "mobile_down_payment"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    customer_account_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_mdp_account'),
        nullable=False,
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', name='fk_mdp_finance'),
        nullable=False,
    )
    loan_application_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loan_applications.id', ondelete='SET NULL', name='fk_mdp_loanapp'),
        nullable=True,
    )
    amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
    )
    method: Mapped[OnlinePayMethodEnum] = mapped_column(
        SAEnum(OnlinePayMethodEnum, name='online_pay_method_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    gateway_name: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    gateway_order_id: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    gateway_payment_id: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    gateway_signature: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    gateway_response: Mapped[Optional[dict[str, Any] | list[Any]]] = mapped_column(
        JSONB,
        nullable=True,
    )
    status: Mapped[Optional[PaymentTransactionStatusEnum]] = mapped_column(
        SAEnum(PaymentTransactionStatusEnum, name='payment_transaction_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'initiated'::payment_transaction_status_enum"),
    )
    failure_reason: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    paid_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    created_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    receipt: Mapped[Optional["Receipt"]] = relationship(back_populates="down_payment", uselist=False)

class MobileDownPaymentBase(BaseModel):
    """Shared user-editable domain schema for `public.mobile_down_payment`."""

    customer_account_id: UUID
    finance_id: UUID
    amount: Decimal
    method: OnlinePayMethodEnum
    loan_application_id: Optional[UUID] = None
    gateway_name: Optional[str] = Field(default=None, max_length=50)
    gateway_order_id: Optional[str] = Field(default=None, max_length=150)
    gateway_payment_id: Optional[str] = Field(default=None, max_length=150)
    gateway_signature: Optional[str] = Field(default=None, max_length=255)
    gateway_response: Optional[dict[str, Any] | list[Any]] = None
    status: Optional[PaymentTransactionStatusEnum] = Field(default=PaymentTransactionStatusEnum('initiated'))
    failure_reason: Optional[str] = None

class MobileDownPaymentCreate(MobileDownPaymentBase):
    """Create request payload for `public.mobile_down_payment` (excludes DB-generated/server-owned fields)."""

    pass

class MobileDownPaymentUpdate(BaseModel):
    """Partial PATCH request payload for `public.mobile_down_payment`."""

    customer_account_id: Optional[UUID] = None
    finance_id: Optional[UUID] = None
    loan_application_id: Optional[UUID] = None
    amount: Optional[Decimal] = None
    method: Optional[OnlinePayMethodEnum] = None
    gateway_name: Optional[str] = Field(default=None, max_length=50)
    gateway_order_id: Optional[str] = Field(default=None, max_length=150)
    gateway_payment_id: Optional[str] = Field(default=None, max_length=150)
    gateway_signature: Optional[str] = Field(default=None, max_length=255)
    gateway_response: Optional[dict[str, Any] | list[Any]] = None
    status: Optional[PaymentTransactionStatusEnum] = None
    failure_reason: Optional[str] = None

class MobileDownPaymentResponse(BaseModel):
    """API response DTO for `public.mobile_down_payment`. Redacts: gateway_response, gateway_signature."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    finance_id: UUID
    amount: Decimal
    method: OnlinePayMethodEnum
    loan_application_id: Optional[UUID] = None
    gateway_name: Optional[str] = None
    gateway_order_id: Optional[str] = None
    gateway_payment_id: Optional[str] = None
    status: Optional[PaymentTransactionStatusEnum] = None
    failure_reason: Optional[str] = None
    paid_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.payments (Source: AutoFinex_final_schema.sql:2052)
# ==============================================================================

class Payment(Base):
    """Authoritative tenant EMI installment ledger (managed atomically via fn_process_customer_payment).

    ATOMIC PAYMENT RULE: Prefer calling `public.fn_process_customer_payment(...)` rather than raw inserts. `trg_payments_pi_sync` enforces `principal_amount + interest_amount == amount` (`SQLSTATE 23514`). After calling `fn_process_customer_payment` for Customer App EMIs, stamp `mobile_app_payment_id` on returned IDs in the SAME transaction.
    """

    __tablename__ = "payments"
    __table_args__ = (
        CheckConstraint('((principal_amount >= (0)::numeric) AND (interest_amount >= (0)::numeric) AND ((COALESCE(amount, (0)::numeric) < (0)::numeric) OR (round((principal_amount + interest_amount), 2) = GREATEST(0.00, round(COALESCE(amount, (0)::numeric), 2)))))', name='chk_payments_pi_sum'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    finance_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        nullable=True,
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        nullable=False,
    )
    due_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    payment_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    bill_number: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    principal_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    interest_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    status: Mapped[Optional[PaymentStatusEnum]] = mapped_column(
        SAEnum(PaymentStatusEnum, name='payment_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'pending'::payment_status_enum"),
    )
    payment_status: Mapped[Optional[ActiveCancelledEnum]] = mapped_column(
        SAEnum(ActiveCancelledEnum, name='active_cancelled_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'active'::active_cancelled_enum"),
    )
    cancelled_by: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    penalty: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    collected_by: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    is_approved: Mapped[Optional[bool]] = mapped_column(
        Boolean,
        nullable=True,
        server_default=text('true'),
    )
    approved_by_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='payments_approved_by_id_fkey'),
        nullable=True,
    )
    approved_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    hand_loan: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    hand_loan_remark: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    payment_mode: Mapped[Optional[PayModeEnum]] = mapped_column(
        SAEnum(PayModeEnum, name='pay_mode_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'cash'::pay_mode_enum"),
    )
    payment_mode_1: Mapped[Optional[PayModeEnum]] = mapped_column(
        SAEnum(PayModeEnum, name='pay_mode_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
    )
    payment_mode_1_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    remarks: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    edited_by: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    edited_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    created_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    mobile_app_payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.mobile_app_payment.id', ondelete='SET NULL', name='fk_payments_mobile_app_payment'),
        nullable=True,
    )
    collected_by_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_payments_collected_by_user'),
        nullable=True,
    )
    collection_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        nullable=True,
    )
    voucher_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        nullable=True,
    )
    bill_of_supply_number: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    bill_of_supply_invoice_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loan_charge_invoices.id', ondelete='SET NULL', name='fk_payments_bos_invoice'),
        nullable=True,
    )

class PaymentBase(BaseModel):
    """Shared user-editable domain schema for `public.payments`."""

    customer_id: UUID
    payment_date: date
    finance_id: Optional[UUID] = None
    due_date: Optional[date] = None
    bill_number: Optional[str] = Field(default=None, max_length=50)
    amount: Optional[Decimal] = None
    principal_amount: Decimal = Field(default=Decimal('0.00'))
    interest_amount: Decimal = Field(default=Decimal('0.00'))
    status: Optional[PaymentStatusEnum] = Field(default=PaymentStatusEnum('pending'))
    payment_status: Optional[ActiveCancelledEnum] = Field(default=ActiveCancelledEnum('active'))
    cancelled_by: Optional[str] = Field(default=None, max_length=100)
    penalty: Optional[Decimal] = None
    collected_by: Optional[str] = Field(default=None, max_length=100)
    is_approved: Optional[bool] = Field(default=True)
    approved_by_id: Optional[UUID] = None
    approved_at: Optional[datetime] = None
    hand_loan: Optional[Decimal] = None
    hand_loan_remark: Optional[str] = None
    payment_mode: Optional[PayModeEnum] = Field(default=PayModeEnum('cash'))
    payment_mode_1: Optional[PayModeEnum] = None
    payment_mode_1_amount: Optional[Decimal] = None
    remarks: Optional[str] = None
    edited_by: Optional[str] = Field(default=None, max_length=100)
    edited_at: Optional[datetime] = None
    mobile_app_payment_id: Optional[UUID] = None
    collected_by_id: Optional[UUID] = None
    collection_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    bill_of_supply_number: Optional[str] = Field(default=None, max_length=50)
    bill_of_supply_invoice_id: Optional[UUID] = None

class PaymentCreate(PaymentBase):
    """Create request payload for `public.payments` (excludes DB-generated/server-owned fields)."""

    pass

class PaymentUpdate(BaseModel):
    """Partial PATCH request payload for `public.payments`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    due_date: Optional[date] = None
    payment_date: Optional[date] = None
    bill_number: Optional[str] = Field(default=None, max_length=50)
    amount: Optional[Decimal] = None
    principal_amount: Optional[Decimal] = None
    interest_amount: Optional[Decimal] = None
    status: Optional[PaymentStatusEnum] = None
    payment_status: Optional[ActiveCancelledEnum] = None
    cancelled_by: Optional[str] = Field(default=None, max_length=100)
    penalty: Optional[Decimal] = None
    collected_by: Optional[str] = Field(default=None, max_length=100)
    is_approved: Optional[bool] = None
    approved_by_id: Optional[UUID] = None
    approved_at: Optional[datetime] = None
    hand_loan: Optional[Decimal] = None
    hand_loan_remark: Optional[str] = None
    payment_mode: Optional[PayModeEnum] = None
    payment_mode_1: Optional[PayModeEnum] = None
    payment_mode_1_amount: Optional[Decimal] = None
    remarks: Optional[str] = None
    edited_by: Optional[str] = Field(default=None, max_length=100)
    edited_at: Optional[datetime] = None
    mobile_app_payment_id: Optional[UUID] = None
    collected_by_id: Optional[UUID] = None
    collection_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    bill_of_supply_number: Optional[str] = Field(default=None, max_length=50)
    bill_of_supply_invoice_id: Optional[UUID] = None

class PaymentResponse(BaseModel):
    """API response DTO for `public.payments`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_id: UUID
    payment_date: date
    principal_amount: Decimal
    interest_amount: Decimal
    finance_id: Optional[UUID] = None
    due_date: Optional[date] = None
    bill_number: Optional[str] = None
    amount: Optional[Decimal] = None
    status: Optional[PaymentStatusEnum] = None
    payment_status: Optional[ActiveCancelledEnum] = None
    cancelled_by: Optional[str] = None
    penalty: Optional[Decimal] = None
    collected_by: Optional[str] = None
    is_approved: Optional[bool] = None
    approved_by_id: Optional[UUID] = None
    approved_at: Optional[datetime] = None
    hand_loan: Optional[Decimal] = None
    hand_loan_remark: Optional[str] = None
    payment_mode: Optional[PayModeEnum] = None
    payment_mode_1: Optional[PayModeEnum] = None
    payment_mode_1_amount: Optional[Decimal] = None
    remarks: Optional[str] = None
    edited_by: Optional[str] = None
    edited_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    mobile_app_payment_id: Optional[UUID] = None
    collected_by_id: Optional[UUID] = None
    collection_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    bill_of_supply_number: Optional[str] = None
    bill_of_supply_invoice_id: Optional[UUID] = None

# ==============================================================================
# TABLE: public.sub_due (Source: AutoFinex_final_schema.sql:2340)
# ==============================================================================

class SubDue(Base):
    """Partial EMI top-up records linked to parent payments rows (auto-syncs P&I and parent status).

    TRIGGER-MANAGED INVARIANTS: `trg_sub_due_pi_sync` enforces interest-first P&I split across parent+sibling sub-dues, and `trg_sub_due_parent_status_sync` automatically updates parent `payments.status`.
    """

    __tablename__ = "sub_due"
    __table_args__ = (
        CheckConstraint('((principal_amount >= (0)::numeric) AND (interest_amount >= (0)::numeric) AND ((COALESCE(paid_amount, (0)::numeric) < (0)::numeric) OR (round((principal_amount + interest_amount), 2) = GREATEST(0.00, round(COALESCE(paid_amount, (0)::numeric), 2)))))', name='chk_sub_due_pi_sum'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_subdue_finance'),
        nullable=False,
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='CASCADE', name='fk_subdue_customer'),
        nullable=False,
    )
    payment_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        nullable=False,
    )
    bill_number: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    payment_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    paid_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
    )
    principal_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    interest_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    payment_mode: Mapped[Optional[PayModeEnum]] = mapped_column(
        SAEnum(PayModeEnum, name='pay_mode_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'cash'::pay_mode_enum"),
    )
    payment_mode_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    payment_mode_1: Mapped[Optional[PayModeEnum]] = mapped_column(
        SAEnum(PayModeEnum, name='pay_mode_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
    )
    payment_mode_1_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    status: Mapped[Optional[ActiveCancelledEnum]] = mapped_column(
        SAEnum(ActiveCancelledEnum, name='active_cancelled_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'active'::active_cancelled_enum"),
    )
    collected_by: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    cancelled_by: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    is_approved: Mapped[Optional[bool]] = mapped_column(
        Boolean,
        nullable=True,
        server_default=text('true'),
    )
    approved_by_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='sub_due_approved_by_id_fkey'),
        nullable=True,
    )
    approved_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    edited_by: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    edited_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    created_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    mobile_app_payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.mobile_app_payment.id', ondelete='SET NULL', name='fk_subdue_mobile_app_payment'),
        nullable=True,
    )

class SubDueBase(BaseModel):
    """Shared user-editable domain schema for `public.sub_due`."""

    finance_id: UUID
    customer_id: UUID
    payment_id: UUID
    bill_number: str = Field(..., max_length=50)
    payment_date: date
    paid_amount: Decimal
    principal_amount: Decimal = Field(default=Decimal('0.00'))
    interest_amount: Decimal = Field(default=Decimal('0.00'))
    payment_mode: Optional[PayModeEnum] = Field(default=PayModeEnum('cash'))
    payment_mode_amount: Optional[Decimal] = None
    payment_mode_1: Optional[PayModeEnum] = None
    payment_mode_1_amount: Optional[Decimal] = None
    status: Optional[ActiveCancelledEnum] = Field(default=ActiveCancelledEnum('active'))
    collected_by: Optional[str] = Field(default=None, max_length=100)
    cancelled_by: Optional[str] = Field(default=None, max_length=100)
    is_approved: Optional[bool] = Field(default=True)
    approved_by_id: Optional[UUID] = None
    approved_at: Optional[datetime] = None
    edited_by: Optional[str] = Field(default=None, max_length=100)
    edited_at: Optional[datetime] = None
    mobile_app_payment_id: Optional[UUID] = None

class SubDueCreate(SubDueBase):
    """Create request payload for `public.sub_due` (excludes DB-generated/server-owned fields)."""

    pass

class SubDueUpdate(BaseModel):
    """Partial PATCH request payload for `public.sub_due`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    payment_id: Optional[UUID] = None
    bill_number: Optional[str] = Field(default=None, max_length=50)
    payment_date: Optional[date] = None
    paid_amount: Optional[Decimal] = None
    principal_amount: Optional[Decimal] = None
    interest_amount: Optional[Decimal] = None
    payment_mode: Optional[PayModeEnum] = None
    payment_mode_amount: Optional[Decimal] = None
    payment_mode_1: Optional[PayModeEnum] = None
    payment_mode_1_amount: Optional[Decimal] = None
    status: Optional[ActiveCancelledEnum] = None
    collected_by: Optional[str] = Field(default=None, max_length=100)
    cancelled_by: Optional[str] = Field(default=None, max_length=100)
    is_approved: Optional[bool] = None
    approved_by_id: Optional[UUID] = None
    approved_at: Optional[datetime] = None
    edited_by: Optional[str] = Field(default=None, max_length=100)
    edited_at: Optional[datetime] = None
    mobile_app_payment_id: Optional[UUID] = None

class SubDueResponse(BaseModel):
    """API response DTO for `public.sub_due`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    customer_id: UUID
    payment_id: UUID
    bill_number: str
    payment_date: date
    paid_amount: Decimal
    principal_amount: Decimal
    interest_amount: Decimal
    payment_mode: Optional[PayModeEnum] = None
    payment_mode_amount: Optional[Decimal] = None
    payment_mode_1: Optional[PayModeEnum] = None
    payment_mode_1_amount: Optional[Decimal] = None
    status: Optional[ActiveCancelledEnum] = None
    collected_by: Optional[str] = None
    cancelled_by: Optional[str] = None
    is_approved: Optional[bool] = None
    approved_by_id: Optional[UUID] = None
    approved_at: Optional[datetime] = None
    edited_by: Optional[str] = None
    edited_at: Optional[datetime] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    mobile_app_payment_id: Optional[UUID] = None

# ==============================================================================
# TABLE: public.penalties (Source: AutoFinex_final_schema.sql:2116)
# ==============================================================================

class Penalty(Base):
    """Late-payment penalty accruals and settlement links per loan.
    """

    __tablename__ = "penalties"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    loan_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='CASCADE', name='fk_penalty_loan'),
        nullable=False,
    )
    overdue_days: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    per_day_rate: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 2),
        nullable=True,
    )
    base_penalty: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
    )
    other_charges: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
        server_default=text('0'),
    )
    total_penalty: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
    )
    calculated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    settled_payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.mobile_app_payment.id', ondelete='SET NULL', name='fk_penalty_settled_payment'),
        nullable=True,
    )

class PenaltyBase(BaseModel):
    """Shared user-editable domain schema for `public.penalties`."""

    loan_id: UUID
    overdue_days: int
    base_penalty: Decimal
    other_charges: Decimal
    total_penalty: Decimal
    per_day_rate: Optional[Decimal] = None
    calculated_at: Optional[datetime] = None
    settled_payment_id: Optional[UUID] = None

class PenaltyCreate(PenaltyBase):
    """Create request payload for `public.penalties` (excludes DB-generated/server-owned fields)."""

    pass

class PenaltyUpdate(BaseModel):
    """Partial PATCH request payload for `public.penalties`."""

    loan_id: Optional[UUID] = None
    overdue_days: Optional[int] = None
    per_day_rate: Optional[Decimal] = None
    base_penalty: Optional[Decimal] = None
    other_charges: Optional[Decimal] = None
    total_penalty: Optional[Decimal] = None
    calculated_at: Optional[datetime] = None
    settled_payment_id: Optional[UUID] = None

class PenaltyResponse(BaseModel):
    """API response DTO for `public.penalties`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    loan_id: UUID
    overdue_days: int
    base_penalty: Decimal
    other_charges: Decimal
    total_penalty: Decimal
    calculated_at: datetime
    per_day_rate: Optional[Decimal] = None
    settled_payment_id: Optional[UUID] = None

# ==============================================================================
# TABLE: public.qr_payment_requests (Source: AutoFinex_final_schema.sql:2196)
# ==============================================================================

class QrPaymentRequest(Base):
    """Dynamic UPI QR payment requests (triggers immediate Voice AI reconciliation when paid).
    """

    __tablename__ = "qr_payment_requests"
    __table_args__ = (
        UniqueConstraint('qr_ref', name='qr_payment_requests_qr_ref_key'),
        CheckConstraint('(amount > (0)::numeric)', name='qr_payment_requests_amount_check'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_qpr_finance'),
        nullable=False,
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='CASCADE', name='fk_qpr_customer'),
        nullable=False,
    )
    loan_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='SET NULL', name='fk_qpr_loan'),
        nullable=True,
    )
    agent_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_qpr_agent'),
        nullable=True,
    )
    amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
    )
    qr_string: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    qr_ref: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    status: Mapped[QrPaymentStatusEnum] = mapped_column(
        SAEnum(QrPaymentStatusEnum, name='qr_payment_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'generated'::qr_payment_status_enum"),
    )
    payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.payments.id', ondelete='SET NULL', name='fk_qpr_payment'),
        nullable=True,
    )
    gateway_order_id: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    gateway_payment_id: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
    )
    paid_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    call_log_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.ai_telecalling_call_logs.id', ondelete='SET NULL', name='qr_payment_requests_call_log_id_fkey'),
        nullable=True,
    )
    whatsapp_phone: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )
    whatsapp_wamid: Mapped[Optional[str]] = mapped_column(
        String(160),
        nullable=True,
    )
    whatsapp_status: Mapped[Optional[str]] = mapped_column(
        String(30),
        nullable=True,
    )
    idempotency_key: Mapped[Optional[str]] = mapped_column(
        String(120),
        nullable=True,
    )

class QrPaymentRequestBase(BaseModel):
    """Shared user-editable domain schema for `public.qr_payment_requests`."""

    finance_id: UUID
    customer_id: UUID
    amount: Decimal
    qr_string: str
    qr_ref: str = Field(..., max_length=100)
    expires_at: datetime
    loan_id: Optional[UUID] = None
    agent_id: Optional[UUID] = None
    status: QrPaymentStatusEnum = Field(default=QrPaymentStatusEnum('generated'))
    payment_id: Optional[UUID] = None
    gateway_order_id: Optional[str] = Field(default=None, max_length=150)
    gateway_payment_id: Optional[str] = Field(default=None, max_length=150)
    paid_at: Optional[datetime] = None
    call_log_id: Optional[UUID] = None
    whatsapp_phone: Optional[str] = Field(default=None, max_length=20)
    whatsapp_wamid: Optional[str] = Field(default=None, max_length=160)
    whatsapp_status: Optional[str] = Field(default=None, max_length=30)
    idempotency_key: Optional[str] = Field(default=None, max_length=120)

class QrPaymentRequestCreate(QrPaymentRequestBase):
    """Create request payload for `public.qr_payment_requests` (excludes DB-generated/server-owned fields)."""

    pass

class QrPaymentRequestUpdate(BaseModel):
    """Partial PATCH request payload for `public.qr_payment_requests`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    agent_id: Optional[UUID] = None
    amount: Optional[Decimal] = None
    qr_string: Optional[str] = None
    qr_ref: Optional[str] = Field(default=None, max_length=100)
    status: Optional[QrPaymentStatusEnum] = None
    payment_id: Optional[UUID] = None
    gateway_order_id: Optional[str] = Field(default=None, max_length=150)
    gateway_payment_id: Optional[str] = Field(default=None, max_length=150)
    expires_at: Optional[datetime] = None
    paid_at: Optional[datetime] = None
    call_log_id: Optional[UUID] = None
    whatsapp_phone: Optional[str] = Field(default=None, max_length=20)
    whatsapp_wamid: Optional[str] = Field(default=None, max_length=160)
    whatsapp_status: Optional[str] = Field(default=None, max_length=30)
    idempotency_key: Optional[str] = Field(default=None, max_length=120)

class QrPaymentRequestResponse(BaseModel):
    """API response DTO for `public.qr_payment_requests`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    customer_id: UUID
    amount: Decimal
    qr_string: str
    qr_ref: str
    status: QrPaymentStatusEnum
    expires_at: datetime
    created_at: datetime
    loan_id: Optional[UUID] = None
    agent_id: Optional[UUID] = None
    payment_id: Optional[UUID] = None
    gateway_order_id: Optional[str] = None
    gateway_payment_id: Optional[str] = None
    paid_at: Optional[datetime] = None
    call_log_id: Optional[UUID] = None
    whatsapp_phone: Optional[str] = None
    whatsapp_wamid: Optional[str] = None
    whatsapp_status: Optional[str] = None
    idempotency_key: Optional[str] = None

# ==============================================================================
# TABLE: public.auto_debit_mandates (Source: AutoFinex_final_schema.sql:1774)
# ==============================================================================

class AutoDebitMandate(Base):
    """Customer eNACH / UPI AutoPay recurring EMI debit mandates.
    """

    __tablename__ = "auto_debit_mandates"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    customer_account_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_mandate_account'),
        nullable=False,
    )
    loan_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='CASCADE', name='fk_mandate_loan'),
        nullable=False,
    )
    payment_method_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.app_payment_methods.id', ondelete='SET NULL', name='fk_mandate_method'),
        nullable=True,
    )
    mandate_ref: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    max_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(12, 2),
        nullable=True,
    )
    status: Mapped[MandateStatusEnum] = mapped_column(
        SAEnum(MandateStatusEnum, name='mandate_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'active'::mandate_status_enum"),
    )
    start_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    next_debit_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    execution_logs: Mapped[list["AutoDebitExecutionLog"]] = relationship(back_populates="mandate", cascade="all, delete-orphan")

class AutoDebitMandateBase(BaseModel):
    """Shared user-editable domain schema for `public.auto_debit_mandates`."""

    customer_account_id: UUID
    loan_id: UUID
    payment_method_id: Optional[UUID] = None
    mandate_ref: Optional[str] = Field(default=None, max_length=100)
    max_amount: Optional[Decimal] = None
    status: MandateStatusEnum = Field(default=MandateStatusEnum('active'))
    start_date: Optional[date] = None
    next_debit_date: Optional[date] = None

class AutoDebitMandateCreate(AutoDebitMandateBase):
    """Create request payload for `public.auto_debit_mandates` (excludes DB-generated/server-owned fields)."""

    pass

class AutoDebitMandateUpdate(BaseModel):
    """Partial PATCH request payload for `public.auto_debit_mandates`."""

    customer_account_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    payment_method_id: Optional[UUID] = None
    mandate_ref: Optional[str] = Field(default=None, max_length=100)
    max_amount: Optional[Decimal] = None
    status: Optional[MandateStatusEnum] = None
    start_date: Optional[date] = None
    next_debit_date: Optional[date] = None

class AutoDebitMandateResponse(BaseModel):
    """API response DTO for `public.auto_debit_mandates`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    loan_id: UUID
    status: MandateStatusEnum
    created_at: datetime
    updated_at: datetime
    payment_method_id: Optional[UUID] = None
    mandate_ref: Optional[str] = None
    max_amount: Optional[Decimal] = None
    start_date: Optional[date] = None
    next_debit_date: Optional[date] = None

# ==============================================================================
# TABLE: public.auto_debit_execution_logs (Source: AutoFinex_final_schema.sql:2092)
# ==============================================================================

class AutoDebitExecutionLog(Base):
    """Scheduled & retried debit execution audit log per auto-debit mandate.
    """

    __tablename__ = "auto_debit_execution_logs"
    __table_args__ = (
        UniqueConstraint('mandate_id', 'scheduled_date', 'retry_count', name='auto_debit_exec_unique_trigger'),
        CheckConstraint('(debit_amount > (0)::numeric)', name='auto_debit_execution_logs_debit_amount_check'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    mandate_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.auto_debit_mandates.id', ondelete='CASCADE', name='fk_adel_mandate'),
        nullable=False,
    )
    loan_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='CASCADE', name='fk_adel_loan'),
        nullable=False,
    )
    scheduled_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    execution_date: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    debit_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
    )
    provider_txn_id: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    utr_number: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    status: Mapped[PaymentTransactionStatusEnum] = mapped_column(
        SAEnum(PaymentTransactionStatusEnum, name='payment_transaction_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'initiated'::payment_transaction_status_enum"),
    )
    retry_count: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
        server_default=text('0'),
    )
    failure_reason: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.payments.id', ondelete='SET NULL', name='fk_adel_payment'),
        nullable=True,
    )
    webhook_response: Mapped[Optional[dict[str, Any] | list[Any]]] = mapped_column(
        JSONB,
        nullable=True,
    )
    reconciled_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    mandate: Mapped["AutoDebitMandate"] = relationship(back_populates="execution_logs")

class AutoDebitExecutionLogBase(BaseModel):
    """Shared user-editable domain schema for `public.auto_debit_execution_logs`."""

    mandate_id: UUID
    loan_id: UUID
    scheduled_date: date
    debit_amount: Decimal
    execution_date: Optional[datetime] = None
    provider_txn_id: Optional[str] = Field(default=None, max_length=150)
    utr_number: Optional[str] = Field(default=None, max_length=100)
    status: PaymentTransactionStatusEnum = Field(default=PaymentTransactionStatusEnum('initiated'))
    retry_count: int = Field(default=0)
    failure_reason: Optional[str] = None
    payment_id: Optional[UUID] = None
    webhook_response: Optional[dict[str, Any] | list[Any]] = None
    reconciled_at: Optional[datetime] = None

class AutoDebitExecutionLogCreate(AutoDebitExecutionLogBase):
    """Create request payload for `public.auto_debit_execution_logs` (excludes DB-generated/server-owned fields)."""

    pass

class AutoDebitExecutionLogUpdate(BaseModel):
    """Partial PATCH request payload for `public.auto_debit_execution_logs`."""

    mandate_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    scheduled_date: Optional[date] = None
    execution_date: Optional[datetime] = None
    debit_amount: Optional[Decimal] = None
    provider_txn_id: Optional[str] = Field(default=None, max_length=150)
    utr_number: Optional[str] = Field(default=None, max_length=100)
    status: Optional[PaymentTransactionStatusEnum] = None
    retry_count: Optional[int] = None
    failure_reason: Optional[str] = None
    payment_id: Optional[UUID] = None
    webhook_response: Optional[dict[str, Any] | list[Any]] = None
    reconciled_at: Optional[datetime] = None

class AutoDebitExecutionLogResponse(BaseModel):
    """API response DTO for `public.auto_debit_execution_logs`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    mandate_id: UUID
    loan_id: UUID
    scheduled_date: date
    debit_amount: Decimal
    status: PaymentTransactionStatusEnum
    retry_count: int
    created_at: datetime
    execution_date: Optional[datetime] = None
    provider_txn_id: Optional[str] = None
    utr_number: Optional[str] = None
    failure_reason: Optional[str] = None
    payment_id: Optional[UUID] = None
    webhook_response: Optional[dict[str, Any] | list[Any]] = None
    reconciled_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.receipts (Source: AutoFinex_final_schema.sql:2227)
# ==============================================================================

class Receipt(Base):
    """Official digital PDF payment receipts linked 1:1 to app_payment_id or down_payment_id.
    """

    __tablename__ = "receipts"
    __table_args__ = (
        UniqueConstraint('app_payment_id', name='receipts_app_payment_id_key'),
        UniqueConstraint('down_payment_id', name='receipts_down_payment_id_key'),
        UniqueConstraint('receipt_number', name='receipts_receipt_number_key'),
        CheckConstraint('(((down_payment_id IS NOT NULL) AND (app_payment_id IS NULL)) OR ((down_payment_id IS NULL) AND (app_payment_id IS NOT NULL)))', name='chk_receipt_one_source'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    down_payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.mobile_down_payment.id', ondelete='CASCADE', name='fk_receipt_down_payment'),
        nullable=True,
    )
    app_payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.mobile_app_payment.id', ondelete='CASCADE', name='fk_receipt_app_payment'),
        nullable=True,
    )
    receipt_number: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    file_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    generated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    app_payment: Mapped[Optional["MobileAppPayment"]] = relationship(back_populates="receipt")
    down_payment: Mapped[Optional["MobileDownPayment"]] = relationship(back_populates="receipt")

class ReceiptBase(BaseModel):
    """Shared user-editable domain schema for `public.receipts`."""

    receipt_number: str = Field(..., max_length=50)
    down_payment_id: Optional[UUID] = None
    app_payment_id: Optional[UUID] = None
    file_url: Optional[str] = Field(default=None, max_length=500)
    generated_at: Optional[datetime] = None

class ReceiptCreate(ReceiptBase):
    """Create request payload for `public.receipts` (excludes DB-generated/server-owned fields)."""

    pass

class ReceiptUpdate(BaseModel):
    """Partial PATCH request payload for `public.receipts`."""

    down_payment_id: Optional[UUID] = None
    app_payment_id: Optional[UUID] = None
    receipt_number: Optional[str] = Field(default=None, max_length=50)
    file_url: Optional[str] = Field(default=None, max_length=500)
    generated_at: Optional[datetime] = None

class ReceiptResponse(BaseModel):
    """API response DTO for `public.receipts`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    receipt_number: str
    generated_at: datetime
    down_payment_id: Optional[UUID] = None
    app_payment_id: Optional[UUID] = None
    file_url: Optional[str] = None

# ==============================================================================
# TABLE: public.binding_loan_receipts (Source: AutoFinex_final_schema.sql:1588)
# ==============================================================================

class BindingLoanReceipt(Base):
    """Interest/principal receipts against non-EMI binding_loan_ledgers.
    """

    __tablename__ = "binding_loan_receipts"
    __table_args__ = (
        UniqueConstraint('finance_id', 'receipt_no', name='uq_binding_loan_receipts_finance_no'),
        CheckConstraint('((receipt_no > 0) AND (principal_amount >= (0)::numeric) AND (interest_amount >= (0)::numeric) AND (default_amount >= (0)::numeric) AND (hl_amount >= (0)::numeric) AND ((((principal_amount + interest_amount) + default_amount) + hl_amount) > (0)::numeric))', name='chk_binding_receipts_amounts'),
        CheckConstraint("((status)::text = ANY ((ARRAY['active'::character varying, 'cancelled'::character varying])::text[]))", name='chk_binding_receipts_status'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_binding_receipts_finance'),
        nullable=False,
    )
    binding_loan_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.binding_loan_ledgers.id', ondelete='RESTRICT', name='fk_binding_receipts_loan'),
        nullable=False,
    )
    receipt_no: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    receipt_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    next_due_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    principal_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    interest_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    default_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    hl_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    payment_mode: Mapped[PayModeEnum] = mapped_column(
        SAEnum(PayModeEnum, name='pay_mode_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'cash'::pay_mode_enum"),
    )
    payment_ledger_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.acc_ledgers.id', ondelete='SET NULL', name='fk_binding_receipts_pay_ledger'),
        nullable=True,
    )
    voucher_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.acc_vouchers.id', ondelete='SET NULL', name='fk_binding_receipts_voucher'),
        nullable=True,
    )
    collected_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_binding_receipts_collected_by'),
        nullable=True,
    )
    updated_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_binding_receipts_updated_by'),
        nullable=True,
    )
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default=text("'active'::character varying"),
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

class BindingLoanReceiptBase(BaseModel):
    """Shared user-editable domain schema for `public.binding_loan_receipts`."""

    finance_id: UUID
    binding_loan_id: UUID
    receipt_date: date
    next_due_date: Optional[date] = None
    principal_amount: Decimal = Field(default=Decimal('0.00'))
    interest_amount: Decimal = Field(default=Decimal('0.00'))
    default_amount: Decimal = Field(default=Decimal('0.00'))
    hl_amount: Decimal = Field(default=Decimal('0.00'))
    payment_mode: PayModeEnum = Field(default=PayModeEnum('cash'))
    payment_ledger_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    collected_by: Optional[UUID] = None
    updated_by: Optional[UUID] = None
    status: str = Field(default='active', max_length=20)

class BindingLoanReceiptCreate(BindingLoanReceiptBase):
    """Create request payload for `public.binding_loan_receipts` (excludes DB-generated/server-owned fields)."""

    pass

class BindingLoanReceiptUpdate(BaseModel):
    """Partial PATCH request payload for `public.binding_loan_receipts`."""

    finance_id: Optional[UUID] = None
    binding_loan_id: Optional[UUID] = None
    receipt_date: Optional[date] = None
    next_due_date: Optional[date] = None
    principal_amount: Optional[Decimal] = None
    interest_amount: Optional[Decimal] = None
    default_amount: Optional[Decimal] = None
    hl_amount: Optional[Decimal] = None
    payment_mode: Optional[PayModeEnum] = None
    payment_ledger_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    collected_by: Optional[UUID] = None
    updated_by: Optional[UUID] = None
    status: Optional[str] = Field(default=None, max_length=20)

class BindingLoanReceiptResponse(BaseModel):
    """API response DTO for `public.binding_loan_receipts`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    binding_loan_id: UUID
    receipt_no: int
    receipt_date: date
    principal_amount: Decimal
    interest_amount: Decimal
    default_amount: Decimal
    hl_amount: Decimal
    payment_mode: PayModeEnum
    status: str
    created_at: datetime
    updated_at: datetime
    next_due_date: Optional[date] = None
    payment_ledger_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    collected_by: Optional[UUID] = None
    updated_by: Optional[UUID] = None

# ==============================================================================
# TABLE: public.loan_charge_invoices (Source: Autofinex_account_schema.sql:649)
# ==============================================================================

class LoanChargeInvoice(Base):
    """GST-compliant invoices/credit notes for loan processing, documentation, and foreclosure fees.
    """

    __tablename__ = "loan_charge_invoices"
    __table_args__ = (
        UniqueConstraint('finance_id', 'invoice_number', name='uq_lci_finance_invoice_number'),
        CheckConstraint('((taxable_value >= 0.00) AND (exempt_value >= 0.00) AND (non_gst_value >= 0.00) AND (cgst_rate >= 0.00) AND (cgst_amount >= 0.00) AND (sgst_rate >= 0.00) AND (sgst_amount >= 0.00) AND (igst_rate >= 0.00) AND (igst_amount >= 0.00) AND (total_tax_amount >= 0.00) AND (grand_total >= 0.00))', name='chk_lci_amounts_nonneg'),
        CheckConstraint("(((doc_type)::text <> 'bill_of_supply'::text) OR ((taxable_value = 0.00) AND (cgst_amount = 0.00) AND (sgst_amount = 0.00) AND (igst_amount = 0.00) AND (total_tax_amount = 0.00)))", name='chk_lci_bos_zero_tax'),
        CheckConstraint("(((doc_type)::text <> 'credit_note'::text) OR (original_invoice_id IS NOT NULL))", name='chk_lci_credit_note_link'),
        CheckConstraint("((doc_type)::text = ANY ((ARRAY['tax_invoice'::character varying, 'bill_of_supply'::character varying, 'credit_note'::character varying])::text[]))", name='chk_lci_doc_type'),
        CheckConstraint('(round((((taxable_value + exempt_value) + non_gst_value) + total_tax_amount), 2) = round(grand_total, 2))', name='chk_lci_grand_total'),
        CheckConstraint("((pricing_mode)::text = ANY ((ARRAY['exclusive'::character varying, 'inclusive'::character varying])::text[]))", name='chk_lci_pricing_mode'),
        CheckConstraint("((status)::text = ANY ((ARRAY['issued'::character varying, 'cancelled'::character varying])::text[]))", name='chk_lci_status'),
        CheckConstraint("((supply_type)::text = ANY ((ARRAY['intra_state'::character varying, 'inter_state'::character varying, 'exempt'::character varying])::text[]))", name='chk_lci_supply_type'),
        CheckConstraint('(round(((cgst_amount + sgst_amount) + igst_amount), 2) = round(total_tax_amount, 2))', name='chk_lci_tax_sum'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_lci_finance'),
        nullable=False,
    )
    customer_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='SET NULL', name='fk_lci_customer'),
        nullable=True,
    )
    loan_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='SET NULL', name='fk_lci_loan'),
        nullable=True,
    )
    payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.payments.id', ondelete='SET NULL', name='fk_lci_payment'),
        nullable=True,
    )
    doc_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )
    invoice_number: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    financial_year: Mapped[str] = mapped_column(
        String(12),
        nullable=False,
    )
    invoice_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    supply_type: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default=text("'intra_state'::character varying"),
    )
    pricing_mode: Mapped[str] = mapped_column(
        String(15),
        nullable=False,
        server_default=text("'exclusive'::character varying"),
    )
    place_of_supply_state_code: Mapped[Optional[str]] = mapped_column(
        CHAR(2),
        nullable=True,
    )
    supplier_gstin: Mapped[Optional[str]] = mapped_column(
        String(15),
        nullable=True,
    )
    supplier_state_code: Mapped[Optional[str]] = mapped_column(
        CHAR(2),
        nullable=True,
    )
    customer_name: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    customer_gstin: Mapped[Optional[str]] = mapped_column(
        String(15),
        nullable=True,
    )
    customer_state_code: Mapped[Optional[str]] = mapped_column(
        CHAR(2),
        nullable=True,
    )
    customer_address: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    sac_code: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        server_default=text("'997113'::character varying"),
    )
    taxable_value: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    exempt_value: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    non_gst_value: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    cgst_rate: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    cgst_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    sgst_rate: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    sgst_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    igst_rate: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    igst_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    total_tax_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    grand_total: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    payment_mode: Mapped[Optional[str]] = mapped_column(
        String(30),
        nullable=True,
        server_default=text("'cash'::character varying"),
    )
    voucher_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.acc_vouchers.id', ondelete='SET NULL', name='fk_lci_voucher'),
        nullable=True,
    )
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default=text("'issued'::character varying"),
    )
    original_invoice_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loan_charge_invoices.id', ondelete='RESTRICT', name='fk_lci_original_invoice'),
        nullable=True,
    )
    credit_note_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loan_charge_invoices.id', ondelete='SET NULL', name='fk_lci_credit_note'),
        nullable=True,
    )
    cancel_reason: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    cancelled_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    cancelled_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_lci_cancelled_by'),
        nullable=True,
    )
    notes: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    created_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_lci_created_by'),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    items: Mapped[list["LoanChargeInvoiceItem"]] = relationship(back_populates="invoice", cascade="all, delete-orphan")

class LoanChargeInvoiceBase(BaseModel):
    """Shared user-editable domain schema for `public.loan_charge_invoices`."""

    finance_id: UUID
    doc_type: str = Field(..., max_length=20)
    invoice_number: str = Field(..., max_length=50)
    financial_year: str = Field(..., max_length=12)
    invoice_date: date
    customer_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    payment_id: Optional[UUID] = None
    supply_type: str = Field(default='intra_state', max_length=20)
    pricing_mode: str = Field(default='exclusive', max_length=15)
    place_of_supply_state_code: Optional[str] = Field(default=None, max_length=2)
    supplier_gstin: Optional[str] = Field(default=None, max_length=15)
    supplier_state_code: Optional[str] = Field(default=None, max_length=2)
    customer_name: Optional[str] = Field(default=None, max_length=255)
    customer_gstin: Optional[str] = Field(default=None, max_length=15)
    customer_state_code: Optional[str] = Field(default=None, max_length=2)
    customer_address: Optional[str] = None
    sac_code: str = Field(default='997113', max_length=10)
    taxable_value: Decimal = Field(default=Decimal('0.00'))
    exempt_value: Decimal = Field(default=Decimal('0.00'))
    non_gst_value: Decimal = Field(default=Decimal('0.00'))
    cgst_rate: Decimal = Field(default=Decimal('0.00'))
    cgst_amount: Decimal = Field(default=Decimal('0.00'))
    sgst_rate: Decimal = Field(default=Decimal('0.00'))
    sgst_amount: Decimal = Field(default=Decimal('0.00'))
    igst_rate: Decimal = Field(default=Decimal('0.00'))
    igst_amount: Decimal = Field(default=Decimal('0.00'))
    total_tax_amount: Decimal = Field(default=Decimal('0.00'))
    grand_total: Decimal = Field(default=Decimal('0.00'))
    payment_mode: Optional[str] = Field(default='cash', max_length=30)
    voucher_id: Optional[UUID] = None
    status: str = Field(default='issued', max_length=20)
    original_invoice_id: Optional[UUID] = None
    credit_note_id: Optional[UUID] = None
    cancel_reason: Optional[str] = None
    cancelled_at: Optional[datetime] = None
    cancelled_by: Optional[UUID] = None
    notes: Optional[str] = None
    created_by: Optional[UUID] = None

class LoanChargeInvoiceCreate(LoanChargeInvoiceBase):
    """Create request payload for `public.loan_charge_invoices` (excludes DB-generated/server-owned fields)."""

    pass

class LoanChargeInvoiceUpdate(BaseModel):
    """Partial PATCH request payload for `public.loan_charge_invoices`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    payment_id: Optional[UUID] = None
    doc_type: Optional[str] = Field(default=None, max_length=20)
    invoice_number: Optional[str] = Field(default=None, max_length=50)
    financial_year: Optional[str] = Field(default=None, max_length=12)
    invoice_date: Optional[date] = None
    supply_type: Optional[str] = Field(default=None, max_length=20)
    pricing_mode: Optional[str] = Field(default=None, max_length=15)
    place_of_supply_state_code: Optional[str] = Field(default=None, max_length=2)
    supplier_gstin: Optional[str] = Field(default=None, max_length=15)
    supplier_state_code: Optional[str] = Field(default=None, max_length=2)
    customer_name: Optional[str] = Field(default=None, max_length=255)
    customer_gstin: Optional[str] = Field(default=None, max_length=15)
    customer_state_code: Optional[str] = Field(default=None, max_length=2)
    customer_address: Optional[str] = None
    sac_code: Optional[str] = Field(default=None, max_length=10)
    taxable_value: Optional[Decimal] = None
    exempt_value: Optional[Decimal] = None
    non_gst_value: Optional[Decimal] = None
    cgst_rate: Optional[Decimal] = None
    cgst_amount: Optional[Decimal] = None
    sgst_rate: Optional[Decimal] = None
    sgst_amount: Optional[Decimal] = None
    igst_rate: Optional[Decimal] = None
    igst_amount: Optional[Decimal] = None
    total_tax_amount: Optional[Decimal] = None
    grand_total: Optional[Decimal] = None
    payment_mode: Optional[str] = Field(default=None, max_length=30)
    voucher_id: Optional[UUID] = None
    status: Optional[str] = Field(default=None, max_length=20)
    original_invoice_id: Optional[UUID] = None
    credit_note_id: Optional[UUID] = None
    cancel_reason: Optional[str] = None
    cancelled_at: Optional[datetime] = None
    cancelled_by: Optional[UUID] = None
    notes: Optional[str] = None
    created_by: Optional[UUID] = None

class LoanChargeInvoiceResponse(BaseModel):
    """API response DTO for `public.loan_charge_invoices`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    doc_type: str
    invoice_number: str
    financial_year: str
    invoice_date: date
    supply_type: str
    pricing_mode: str
    sac_code: str
    taxable_value: Decimal
    exempt_value: Decimal
    non_gst_value: Decimal
    cgst_rate: Decimal
    cgst_amount: Decimal
    sgst_rate: Decimal
    sgst_amount: Decimal
    igst_rate: Decimal
    igst_amount: Decimal
    total_tax_amount: Decimal
    grand_total: Decimal
    status: str
    created_at: datetime
    updated_at: datetime
    customer_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    payment_id: Optional[UUID] = None
    place_of_supply_state_code: Optional[str] = None
    supplier_gstin: Optional[str] = None
    supplier_state_code: Optional[str] = None
    customer_name: Optional[str] = None
    customer_gstin: Optional[str] = None
    customer_state_code: Optional[str] = None
    customer_address: Optional[str] = None
    payment_mode: Optional[str] = None
    voucher_id: Optional[UUID] = None
    original_invoice_id: Optional[UUID] = None
    credit_note_id: Optional[UUID] = None
    cancel_reason: Optional[str] = None
    cancelled_at: Optional[datetime] = None
    cancelled_by: Optional[UUID] = None
    notes: Optional[str] = None
    created_by: Optional[UUID] = None

# ==============================================================================
# TABLE: public.loan_charge_invoice_items (Source: Autofinex_account_schema.sql:714)
# ==============================================================================

class LoanChargeInvoiceItem(Base):
    """Line-item tax breakdown rows under loan_charge_invoices.
    """

    __tablename__ = "loan_charge_invoice_items"
    __table_args__ = (
        CheckConstraint('((taxable_value >= 0.00) AND (gst_rate >= 0.00) AND (cgst_amount >= 0.00) AND (sgst_amount >= 0.00) AND (igst_amount >= 0.00) AND (line_total >= 0.00))', name='chk_lcii_amounts_nonneg'),
        CheckConstraint('(round((((taxable_value + cgst_amount) + sgst_amount) + igst_amount), 2) = round(line_total, 2))', name='chk_lcii_line_total'),
        CheckConstraint("(((tax_bucket)::text = 'taxable_fee'::text) OR ((gst_rate = 0.00) AND (cgst_amount = 0.00) AND (sgst_amount = 0.00) AND (igst_amount = 0.00)))", name='chk_lcii_only_taxable_fees_carry_gst'),
        CheckConstraint("((tax_bucket)::text = ANY ((ARRAY['taxable_fee'::character varying, 'exempt_interest'::character varying, 'non_gst_principal'::character varying, 'non_gst_reimbursement'::character varying])::text[]))", name='chk_lcii_tax_bucket'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    invoice_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loan_charge_invoices.id', ondelete='CASCADE', name='fk_lcii_invoice'),
        nullable=False,
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_lcii_finance'),
        nullable=False,
    )
    sort_order: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text('0'),
    )
    charge_head: Mapped[str] = mapped_column(
        String(40),
        nullable=False,
    )
    tax_bucket: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        server_default=text("'taxable_fee'::character varying"),
    )
    description: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    sac_code: Mapped[str] = mapped_column(
        String(10),
        nullable=False,
        server_default=text("'997113'::character varying"),
    )
    taxable_value: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    gst_rate: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    cgst_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    sgst_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    igst_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    line_total: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    invoice: Mapped["LoanChargeInvoice"] = relationship(back_populates="items")

class LoanChargeInvoiceItemBase(BaseModel):
    """Shared user-editable domain schema for `public.loan_charge_invoice_items`."""

    invoice_id: UUID
    finance_id: UUID
    charge_head: str = Field(..., max_length=40)
    description: str = Field(..., max_length=255)
    sort_order: int = Field(default=0)
    tax_bucket: str = Field(default='taxable_fee', max_length=30)
    sac_code: str = Field(default='997113', max_length=10)
    taxable_value: Decimal = Field(default=Decimal('0.00'))
    gst_rate: Decimal = Field(default=Decimal('0.00'))
    cgst_amount: Decimal = Field(default=Decimal('0.00'))
    sgst_amount: Decimal = Field(default=Decimal('0.00'))
    igst_amount: Decimal = Field(default=Decimal('0.00'))
    line_total: Decimal = Field(default=Decimal('0.00'))

class LoanChargeInvoiceItemCreate(LoanChargeInvoiceItemBase):
    """Create request payload for `public.loan_charge_invoice_items` (excludes DB-generated/server-owned fields)."""

    pass

class LoanChargeInvoiceItemUpdate(BaseModel):
    """Partial PATCH request payload for `public.loan_charge_invoice_items`."""

    invoice_id: Optional[UUID] = None
    finance_id: Optional[UUID] = None
    sort_order: Optional[int] = None
    charge_head: Optional[str] = Field(default=None, max_length=40)
    tax_bucket: Optional[str] = Field(default=None, max_length=30)
    description: Optional[str] = Field(default=None, max_length=255)
    sac_code: Optional[str] = Field(default=None, max_length=10)
    taxable_value: Optional[Decimal] = None
    gst_rate: Optional[Decimal] = None
    cgst_amount: Optional[Decimal] = None
    sgst_amount: Optional[Decimal] = None
    igst_amount: Optional[Decimal] = None
    line_total: Optional[Decimal] = None

class LoanChargeInvoiceItemResponse(BaseModel):
    """API response DTO for `public.loan_charge_invoice_items`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    invoice_id: UUID
    finance_id: UUID
    sort_order: int
    charge_head: str
    tax_bucket: str
    description: str
    sac_code: str
    taxable_value: Decimal
    gst_rate: Decimal
    cgst_amount: Decimal
    sgst_amount: Decimal
    igst_amount: Decimal
    line_total: Decimal
    created_at: datetime

# ==============================================================================
# CUSTOMER APP WORKFLOW DTOs (Direct EMI Settlement, Payment Engine Result, Due Summary)
# ==============================================================================


class CustomerEmiPaymentInitiateRequest(BaseModel):
    """Initiates an in-app EMI payment settling directly into the finance company's primary bank account."""

    customer_id: UUID
    loan_id: UUID
    finance_id: UUID
    amount: Decimal = Field(..., gt=Decimal("0"))
    penalty_amount: Decimal = Field(default=Decimal("0.00"), ge=Decimal("0"))
    method: OnlinePayMethodEnum
    payment_method_id: Optional[UUID] = Field(default=None, description="Optional saved app_payment_methods.id")
    idempotency_key: str = Field(..., min_length=8, max_length=128)


class PaymentAllocationItem(BaseModel):
    """Single allocation step inside `fn_process_customer_payment` result."""

    target: str = Field(..., pattern="^(sub_due|current_due|advance_due)$")
    payment_id: Optional[UUID] = None
    sub_due_id: Optional[UUID] = None
    parent_payment_id: Optional[UUID] = None
    due_date: Optional[str] = None
    amount: Decimal
    principal_amount: Decimal
    interest_amount: Decimal
    status: Optional[str] = None
    parent_status: Optional[str] = None


class ProcessCustomerPaymentResult(BaseModel):
    """Exact JSONB output returned by `public.fn_process_customer_payment(...)`.

    IMPORTANT: After receiving this result inside a verified payment webhook transaction,
    link `mobile_app_payment_id` on `payments` (`payment_id` + `advance_ids`) and `sub_due`
    (`sub_due_ids`) within the SAME database transaction.
    """

    total_received: Decimal
    total_principal_allocated: Decimal
    total_interest_allocated: Decimal
    single_due_override_applied: bool
    old_due_cleared: Decimal
    sub_due_ids: list[UUID] = Field(default_factory=list)
    current_paid: Decimal
    payment_id: Optional[UUID] = None
    advance_split: int = 0
    advance_ids: list[UUID] = Field(default_factory=list)
    allocations: list[PaymentAllocationItem] = Field(default_factory=list)


class CustomerDueSummaryResponse(BaseModel):
    """Exact 18-column output mapping for `public.fn_calculate_customer_due_summary(...)`."""

    finance_id: UUID
    loan_id: Optional[UUID] = None
    loan_status: LoanStatusEnum
    primary_phone: Optional[str] = None
    phone_e164: Optional[str] = None
    is_phone_dnc: bool
    installment_amount: Decimal
    total_installments: int
    total_contractual_due: Decimal
    total_paid: Decimal
    total_balance_amount: Decimal
    due_so_far: int
    installments_covered: int
    pending_emi_count: int
    overdue_amount: Decimal
    earliest_unpaid_due_date: Optional[date] = None
    next_due_date: Optional[date] = None
    days_overdue: int


__all__ = [
    'FinanceBankAccount',
    'FinanceBankAccountBase',
    'FinanceBankAccountCreate',
    'FinanceBankAccountUpdate',
    'FinanceBankAccountResponse',
    'MobileAppPayment',
    'MobileAppPaymentBase',
    'MobileAppPaymentCreate',
    'MobileAppPaymentUpdate',
    'MobileAppPaymentResponse',
    'MobileDownPayment',
    'MobileDownPaymentBase',
    'MobileDownPaymentCreate',
    'MobileDownPaymentUpdate',
    'MobileDownPaymentResponse',
    'Payment',
    'PaymentBase',
    'PaymentCreate',
    'PaymentUpdate',
    'PaymentResponse',
    'SubDue',
    'SubDueBase',
    'SubDueCreate',
    'SubDueUpdate',
    'SubDueResponse',
    'Penalty',
    'PenaltyBase',
    'PenaltyCreate',
    'PenaltyUpdate',
    'PenaltyResponse',
    'QrPaymentRequest',
    'QrPaymentRequestBase',
    'QrPaymentRequestCreate',
    'QrPaymentRequestUpdate',
    'QrPaymentRequestResponse',
    'AutoDebitMandate',
    'AutoDebitMandateBase',
    'AutoDebitMandateCreate',
    'AutoDebitMandateUpdate',
    'AutoDebitMandateResponse',
    'AutoDebitExecutionLog',
    'AutoDebitExecutionLogBase',
    'AutoDebitExecutionLogCreate',
    'AutoDebitExecutionLogUpdate',
    'AutoDebitExecutionLogResponse',
    'Receipt',
    'ReceiptBase',
    'ReceiptCreate',
    'ReceiptUpdate',
    'ReceiptResponse',
    'BindingLoanReceipt',
    'BindingLoanReceiptBase',
    'BindingLoanReceiptCreate',
    'BindingLoanReceiptUpdate',
    'BindingLoanReceiptResponse',
    'LoanChargeInvoice',
    'LoanChargeInvoiceBase',
    'LoanChargeInvoiceCreate',
    'LoanChargeInvoiceUpdate',
    'LoanChargeInvoiceResponse',
    'LoanChargeInvoiceItem',
    'LoanChargeInvoiceItemBase',
    'LoanChargeInvoiceItemCreate',
    'LoanChargeInvoiceItemUpdate',
    'LoanChargeInvoiceItemResponse',
    'CustomerEmiPaymentInitiateRequest',
    'PaymentAllocationItem',
    'ProcessCustomerPaymentResult',
    'CustomerDueSummaryResponse',
]
