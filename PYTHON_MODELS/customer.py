"""AutoFinex Customer Identity, Authentication, Profile, Location Tracking, Reviews & Notifications Models.

20 PostgreSQL tables covering OTP-first customer auth, cross-finance account linking (mob_customers), KYC, addresses, Core Pillar #2 live GPS location tracking, wishlist, public finance company reviews, notifications, saved payment methods, referrals, rewards, and support tickets.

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
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import (
    BigInteger,
    Boolean,
    CheckConstraint,
    Date,
    DateTime,
    Enum as SAEnum,
    ForeignKey,
    ForeignKeyConstraint,
    Integer,
    Numeric,
    SmallInteger,
    String,
    Text,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.ext.asyncio import AsyncAttrs
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

from .enums import (
    AddressEntityTypeEnum,
    ContactEntityTypeEnum,
    ContactNumberTypeEnum,
    GovtIdTypeEnum,
    HistoryEntryTypeEnum,
    KycDocumentSideEnum,
    KycDocumentTypeEnum,
    KycEntityTypeEnum,
    KycUploaderTypeEnum,
    KycVerificationStatusEnum,
    LoanStatusEnum,
    NotificationTypeEnum,
    OnlinePayMethodEnum,
    ReferralStatusEnum,
    RewardsTxnTypeEnum,
    SupportPriorityEnum,
    SupportTicketStatusEnum,
)


class Base(AsyncAttrs, DeclarativeBase):
    """Shared Async SQLAlchemy 2.x Declarative Base for all AutoFinex ORM models."""

    pass


# ==============================================================================
# TABLE: public.customer_accounts (Source: AutoFinex_final_schema.sql:142)
# ==============================================================================

class CustomerAccount(Base):
    """Mobile customer login account (1 per person across all finance companies).
    """

    __tablename__ = "customer_accounts"
    __table_args__ = (
        UniqueConstraint('mobile_number', name='customer_accounts_mobile_number_key'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    mobile_number: Mapped[str] = mapped_column(
        String(15),
        nullable=False,
    )
    country_code: Mapped[str] = mapped_column(
        String(5),
        nullable=False,
        server_default=text("'+91'::character varying"),
    )
    full_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    email: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    dob: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    is_profile_complete: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    push_notifications_consent: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    location_tracking_consent: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    biometric_lock_enabled: Mapped[bool] = mapped_column(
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

    mob_links: Mapped[list["MobCustomer"]] = relationship(back_populates="customer_account", cascade="all, delete-orphan")
    refresh_tokens: Mapped[list["RefreshToken"]] = relationship(back_populates="customer_account", cascade="all, delete-orphan")
    wishlist_items: Mapped[list["Wishlist"]] = relationship(back_populates="customer_account", cascade="all, delete-orphan")
    reviews: Mapped[list["ProviderReview"]] = relationship(back_populates="customer_account", cascade="all, delete-orphan")
    notifications: Mapped[list["Notification"]] = relationship(back_populates="customer_account", cascade="all, delete-orphan")
    notification_setting: Mapped[Optional["NotificationSetting"]] = relationship(back_populates="customer_account", uselist=False, cascade="all, delete-orphan")
    payment_methods: Mapped[list["AppPaymentMethod"]] = relationship(back_populates="customer_account", cascade="all, delete-orphan")
    rewards: Mapped[list["RewardsLedger"]] = relationship(back_populates="customer_account", cascade="all, delete-orphan")
    support_tickets: Mapped[list["SupportTicket"]] = relationship(back_populates="customer_account", cascade="all, delete-orphan")

class CustomerAccountBase(BaseModel):
    """Shared user-editable domain schema for `public.customer_accounts`."""

    mobile_number: str = Field(..., max_length=15)
    country_code: str = Field(default='+91', max_length=5)
    full_name: Optional[str] = Field(default=None, max_length=100)
    email: Optional[str] = Field(default=None, max_length=150)
    dob: Optional[date] = None
    is_profile_complete: bool = Field(default=False)
    push_notifications_consent: bool = Field(default=False)
    location_tracking_consent: bool = Field(default=False)
    biometric_lock_enabled: bool = Field(default=False)
    is_active: bool = Field(default=True)

class CustomerAccountCreate(CustomerAccountBase):
    """Create request payload for `public.customer_accounts` (excludes DB-generated/server-owned fields)."""

    pass

class CustomerAccountUpdate(BaseModel):
    """Partial PATCH request payload for `public.customer_accounts`."""

    mobile_number: Optional[str] = Field(default=None, max_length=15)
    country_code: Optional[str] = Field(default=None, max_length=5)
    full_name: Optional[str] = Field(default=None, max_length=100)
    email: Optional[str] = Field(default=None, max_length=150)
    dob: Optional[date] = None
    is_profile_complete: Optional[bool] = None
    push_notifications_consent: Optional[bool] = None
    location_tracking_consent: Optional[bool] = None
    biometric_lock_enabled: Optional[bool] = None
    is_active: Optional[bool] = None

class CustomerAccountResponse(BaseModel):
    """API response DTO for `public.customer_accounts`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    mobile_number: str
    country_code: str
    is_profile_complete: bool
    push_notifications_consent: bool
    location_tracking_consent: bool
    biometric_lock_enabled: bool
    is_active: bool
    created_at: datetime
    updated_at: datetime
    full_name: Optional[str] = None
    email: Optional[str] = None
    dob: Optional[date] = None

# ==============================================================================
# TABLE: public.otp_verifications (Source: AutoFinex_final_schema.sql:227)
# ==============================================================================

class OtpVerification(Base):
    """WhatsApp (primary) / SMS (fallback) OTP challenge records (hashed, time-bound, keyed by mobile_number).
    """

    __tablename__ = "otp_verifications"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    mobile_number: Mapped[str] = mapped_column(
        String(15),
        nullable=False,
    )
    otp_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    purpose: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        server_default=text("'login_or_signup'::character varying"),
    )
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
    )
    is_verified: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    attempt_count: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
        server_default=text('0'),
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

class OtpVerificationBase(BaseModel):
    """Shared user-editable domain schema for `public.otp_verifications`."""

    mobile_number: str = Field(..., max_length=15)
    otp_hash: str = Field(..., max_length=255)
    expires_at: datetime
    purpose: str = Field(default='login_or_signup', max_length=30)

class OtpVerificationCreate(OtpVerificationBase):
    """Create request payload for `public.otp_verifications` (excludes DB-generated/server-owned fields)."""

    pass

class OtpVerificationUpdate(BaseModel):
    """Partial PATCH request payload for `public.otp_verifications`."""

    mobile_number: Optional[str] = Field(default=None, max_length=15)
    otp_hash: Optional[str] = Field(default=None, max_length=255)
    purpose: Optional[str] = Field(default=None, max_length=30)
    expires_at: Optional[datetime] = None

class OtpVerificationResponse(BaseModel):
    """API response DTO for `public.otp_verifications`. Redacts: otp_hash."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    mobile_number: str
    purpose: str
    expires_at: datetime
    is_verified: bool
    attempt_count: int
    created_at: datetime

# ==============================================================================
# TABLE: public.refresh_tokens (Source: AutoFinex_final_schema.sql:1024)
# ==============================================================================

class RefreshToken(Base):
    """Persistent 90-day refresh token store for Customer App sessions (rotated on use).

    KNOWN SCHEMA CONFLICT: `customer_account_id` is NOT NULL in DDL while CHECK `chk_refresh_token_owner` allows `(customer_account_id IS NULL AND user_id IS NOT NULL)`. Customer App tokens (`customer_account_id` set, `user_id` NULL) work cleanly; staff rows cannot satisfy both constraints.
    """

    __tablename__ = "refresh_tokens"
    __table_args__ = (
        UniqueConstraint('token_hash', name='refresh_tokens_token_hash_key'),
        CheckConstraint('(((customer_account_id IS NOT NULL) AND (user_id IS NULL)) OR ((customer_account_id IS NULL) AND (user_id IS NOT NULL)))', name='chk_refresh_token_owner'),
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
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_refresh_tokens_account'),
        nullable=False,
    )
    token_hash: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    device_id: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    device_name: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    platform: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )
    issued_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    expires_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
    )
    revoked_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    last_used_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    user_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='CASCADE', name='fk_refresh_tokens_user'),
        nullable=True,
    )

    customer_account: Mapped["CustomerAccount"] = relationship(back_populates="refresh_tokens")

class RefreshTokenBase(BaseModel):
    """Shared user-editable domain schema for `public.refresh_tokens`."""

    customer_account_id: UUID
    token_hash: str = Field(..., max_length=255)
    expires_at: datetime
    device_id: Optional[str] = Field(default=None, max_length=150)
    device_name: Optional[str] = Field(default=None, max_length=150)
    platform: Optional[str] = Field(default=None, max_length=20)
    user_id: Optional[UUID] = None

class RefreshTokenCreate(RefreshTokenBase):
    """Create request payload for `public.refresh_tokens` (excludes DB-generated/server-owned fields)."""

    pass

class RefreshTokenUpdate(BaseModel):
    """Partial PATCH request payload for `public.refresh_tokens`."""

    customer_account_id: Optional[UUID] = None
    token_hash: Optional[str] = Field(default=None, max_length=255)
    device_id: Optional[str] = Field(default=None, max_length=150)
    device_name: Optional[str] = Field(default=None, max_length=150)
    platform: Optional[str] = Field(default=None, max_length=20)
    expires_at: Optional[datetime] = None
    user_id: Optional[UUID] = None

class RefreshTokenResponse(BaseModel):
    """API response DTO for `public.refresh_tokens`. Redacts: token_hash."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    issued_at: datetime
    expires_at: datetime
    device_id: Optional[str] = None
    device_name: Optional[str] = None
    platform: Optional[str] = None
    revoked_at: Optional[datetime] = None
    last_used_at: Optional[datetime] = None
    user_id: Optional[UUID] = None

# ==============================================================================
# TABLE: public.mob_customers (Source: AutoFinex_final_schema.sql:1992)
# ==============================================================================

class MobCustomer(Base):
    """Cross-finance bridge linking one customer_accounts identity to finance-scoped customers rows.
    """

    __tablename__ = "mob_customers"
    __table_args__ = (
        ForeignKeyConstraint(['finance_id', 'aadhar_id'], ['public.customers.finance_id', 'public.customers.aadhar_id'], ondelete='CASCADE', onupdate='CASCADE', name='fk_mc_finance_aadhar'),
        UniqueConstraint('customer_id', name='mob_customers_customer_id_key'),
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
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_mc_account'),
        nullable=False,
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='CASCADE', name='fk_mc_customer'),
        nullable=False,
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        nullable=False,
    )
    aadhar_id: Mapped[str] = mapped_column(
        String(12),
        nullable=False,
    )
    is_primary_link: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    linked_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    customer_account: Mapped["CustomerAccount"] = relationship(back_populates="mob_links")
    customer: Mapped["Customer"] = relationship(back_populates="mob_link", foreign_keys="[MobCustomer.customer_id]")

class MobCustomerBase(BaseModel):
    """Shared user-editable domain schema for `public.mob_customers`."""

    customer_account_id: UUID
    customer_id: UUID
    finance_id: UUID
    aadhar_id: str = Field(..., max_length=12)
    is_primary_link: bool = Field(default=False)
    linked_at: Optional[datetime] = None

class MobCustomerCreate(MobCustomerBase):
    """Create request payload for `public.mob_customers` (excludes DB-generated/server-owned fields)."""

    pass

class MobCustomerUpdate(BaseModel):
    """Partial PATCH request payload for `public.mob_customers`."""

    customer_account_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    finance_id: Optional[UUID] = None
    aadhar_id: Optional[str] = Field(default=None, max_length=12)
    is_primary_link: Optional[bool] = None
    linked_at: Optional[datetime] = None

class MobCustomerResponse(BaseModel):
    """API response DTO for `public.mob_customers`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    customer_id: UUID
    finance_id: UUID
    aadhar_id: str
    is_primary_link: bool
    linked_at: datetime

# ==============================================================================
# TABLE: public.customers (Source: AutoFinex_final_schema.sql:1516)
# ==============================================================================

class Customer(Base):
    """Finance-company scoped borrower master record (assigned unique hplno per tenant).
    """

    __tablename__ = "customers"
    __table_args__ = (
        UniqueConstraint('finance_id', 'aadhar_id', name='ux_customers_finance_aadhar'),
        CheckConstraint('((date_of_birth IS NULL) OR (date_of_birth <= CURRENT_DATE))', name='chk_customers_dob_not_future'),
        CheckConstraint("((gender IS NULL) OR ((gender)::text = ANY ((ARRAY['male'::character varying, 'female'::character varying])::text[])))", name='chk_customers_gender'),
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
        ForeignKey('public.finance_detail.id', ondelete='SET NULL', name='fk_customers_finance'),
        nullable=True,
    )
    hplno: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    loan_status: Mapped[LoanStatusEnum] = mapped_column(
        SAEnum(LoanStatusEnum, name='loan_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    broker_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    cname: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    cfname_value: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    cfname_unit: Mapped[Optional[str]] = mapped_column(
        String(10),
        nullable=True,
    )
    date_of_birth: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    gender: Mapped[Optional[str]] = mapped_column(
        String(10),
        nullable=True,
    )
    vehicle_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.vehicle_detail.id', ondelete='SET NULL', name='fk_customers_vehicle'),
        nullable=True,
    )
    aadhar_id: Mapped[Optional[str]] = mapped_column(
        String(12),
        nullable=True,
    )
    other_govt_id_type: Mapped[Optional[GovtIdTypeEnum]] = mapped_column(
        SAEnum(GovtIdTypeEnum, name='govt_id_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
    )
    other_govt_id_number: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    profession: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    work_office_address: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    created_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    home_latitude: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 7),
        nullable=True,
    )
    home_longitude: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 7),
        nullable=True,
    )
    home_address: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    current_address: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    mob_link: Mapped[Optional["MobCustomer"]] = relationship(back_populates="customer", uselist=False, foreign_keys="[MobCustomer.customer_id]")
    guardians: Mapped[list["Guardian"]] = relationship(back_populates="customer", cascade="all, delete-orphan")
    contacts: Mapped[list["Contact"]] = relationship(back_populates="customer", cascade="all, delete-orphan")
    live_location: Mapped[Optional["CustomerLiveLocation"]] = relationship(back_populates="customer", uselist=False, cascade="all, delete-orphan")

class CustomerBase(BaseModel):
    """Shared user-editable domain schema for `public.customers`."""

    loan_status: LoanStatusEnum
    cname: str = Field(..., max_length=100)
    finance_id: Optional[UUID] = None
    hplno: Optional[int] = None
    broker_name: Optional[str] = Field(default=None, max_length=100)
    cfname_value: Optional[str] = Field(default=None, max_length=100)
    cfname_unit: Optional[str] = Field(default=None, max_length=10)
    date_of_birth: Optional[date] = None
    gender: Optional[str] = Field(default=None, max_length=10)
    vehicle_id: Optional[UUID] = None
    aadhar_id: Optional[str] = Field(default=None, max_length=12)
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = Field(default=None, max_length=50)
    profession: Optional[str] = Field(default=None, max_length=100)
    work_office_address: Optional[str] = None
    home_latitude: Optional[Decimal] = None
    home_longitude: Optional[Decimal] = None
    home_address: Optional[str] = None
    current_address: Optional[str] = None

class CustomerCreate(CustomerBase):
    """Create request payload for `public.customers` (excludes DB-generated/server-owned fields)."""

    pass

class CustomerUpdate(BaseModel):
    """Partial PATCH request payload for `public.customers`."""

    finance_id: Optional[UUID] = None
    hplno: Optional[int] = None
    loan_status: Optional[LoanStatusEnum] = None
    broker_name: Optional[str] = Field(default=None, max_length=100)
    cname: Optional[str] = Field(default=None, max_length=100)
    cfname_value: Optional[str] = Field(default=None, max_length=100)
    cfname_unit: Optional[str] = Field(default=None, max_length=10)
    date_of_birth: Optional[date] = None
    gender: Optional[str] = Field(default=None, max_length=10)
    vehicle_id: Optional[UUID] = None
    aadhar_id: Optional[str] = Field(default=None, max_length=12)
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = Field(default=None, max_length=50)
    profession: Optional[str] = Field(default=None, max_length=100)
    work_office_address: Optional[str] = None
    home_latitude: Optional[Decimal] = None
    home_longitude: Optional[Decimal] = None
    home_address: Optional[str] = None
    current_address: Optional[str] = None

class CustomerResponse(BaseModel):
    """API response DTO for `public.customers`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    loan_status: LoanStatusEnum
    cname: str
    updated_at: datetime
    finance_id: Optional[UUID] = None
    hplno: Optional[int] = None
    broker_name: Optional[str] = None
    cfname_value: Optional[str] = None
    cfname_unit: Optional[str] = None
    date_of_birth: Optional[date] = None
    gender: Optional[str] = None
    vehicle_id: Optional[UUID] = None
    aadhar_id: Optional[str] = None
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = None
    profession: Optional[str] = None
    work_office_address: Optional[str] = None
    created_at: Optional[datetime] = None
    home_latitude: Optional[Decimal] = None
    home_longitude: Optional[Decimal] = None
    home_address: Optional[str] = None
    current_address: Optional[str] = None

# ==============================================================================
# TABLE: public.guardians (Source: AutoFinex_final_schema.sql:1701)
# ==============================================================================

class Guardian(Base):
    """Co-applicant / guarantor profile linked to a customer loan record.
    """

    __tablename__ = "guardians"
    __table_args__ = (
        UniqueConstraint('customer_id', 'aadhar_id', name='ux_guardians_customer_aadhar'),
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
        ForeignKey('public.finance_detail.id', ondelete='SET NULL', name='fk_guardians_finance'),
        nullable=True,
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='CASCADE', name='fk_guardians_customer'),
        nullable=False,
    )
    gname: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    gfname_value: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    gfname_unit: Mapped[Optional[str]] = mapped_column(
        String(10),
        nullable=True,
    )
    aadhar_id: Mapped[Optional[str]] = mapped_column(
        String(12),
        nullable=True,
    )
    other_govt_id_type: Mapped[Optional[GovtIdTypeEnum]] = mapped_column(
        SAEnum(GovtIdTypeEnum, name='govt_id_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
    )
    other_govt_id_number: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    profession: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    remarks: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    work_office_address: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )

    customer: Mapped["Customer"] = relationship(back_populates="guardians")

class GuardianBase(BaseModel):
    """Shared user-editable domain schema for `public.guardians`."""

    customer_id: UUID
    gname: str = Field(..., max_length=100)
    finance_id: Optional[UUID] = None
    gfname_value: Optional[str] = Field(default=None, max_length=100)
    gfname_unit: Optional[str] = Field(default=None, max_length=10)
    aadhar_id: Optional[str] = Field(default=None, max_length=12)
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = Field(default=None, max_length=50)
    profession: Optional[str] = Field(default=None, max_length=100)
    remarks: Optional[str] = Field(default=None, max_length=100)
    work_office_address: Optional[str] = None

class GuardianCreate(GuardianBase):
    """Create request payload for `public.guardians` (excludes DB-generated/server-owned fields)."""

    pass

class GuardianUpdate(BaseModel):
    """Partial PATCH request payload for `public.guardians`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    gname: Optional[str] = Field(default=None, max_length=100)
    gfname_value: Optional[str] = Field(default=None, max_length=100)
    gfname_unit: Optional[str] = Field(default=None, max_length=10)
    aadhar_id: Optional[str] = Field(default=None, max_length=12)
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = Field(default=None, max_length=50)
    profession: Optional[str] = Field(default=None, max_length=100)
    remarks: Optional[str] = Field(default=None, max_length=100)
    work_office_address: Optional[str] = None

class GuardianResponse(BaseModel):
    """API response DTO for `public.guardians`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_id: UUID
    gname: str
    finance_id: Optional[UUID] = None
    gfname_value: Optional[str] = None
    gfname_unit: Optional[str] = None
    aadhar_id: Optional[str] = None
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = None
    profession: Optional[str] = None
    remarks: Optional[str] = None
    work_office_address: Optional[str] = None

# ==============================================================================
# TABLE: public.contacts (Source: AutoFinex_final_schema.sql:1617)
# ==============================================================================

class Contact(Base):
    """Phone numbers for customers and guardians (auto-normalized to E.164 by trigger).
    """

    __tablename__ = "contacts"
    __table_args__ = (
        UniqueConstraint('customer_id', 'number', 'contact_type', name='contacts_customer_id_number_contact_type_key'),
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
        ForeignKey('public.customers.id', ondelete='CASCADE', name='fk_contacts_customer'),
        nullable=False,
    )
    contact_type: Mapped[ContactEntityTypeEnum] = mapped_column(
        SAEnum(ContactEntityTypeEnum, name='contact_entity_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    type: Mapped[ContactNumberTypeEnum] = mapped_column(
        SAEnum(ContactNumberTypeEnum, name='contact_number_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    number: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )
    finance_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='SET NULL', name='fk_contacts_finance'),
        nullable=True,
    )
    phone_e164: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )
    is_dnc: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    dnc_reason: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    dnc_updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    customer: Mapped[Optional["Customer"]] = relationship(back_populates="contacts")

class ContactBase(BaseModel):
    """Shared user-editable domain schema for `public.contacts`."""

    customer_id: UUID
    contact_type: ContactEntityTypeEnum
    type: ContactNumberTypeEnum
    number: str = Field(..., max_length=20)
    finance_id: Optional[UUID] = None
    is_dnc: bool = Field(default=False)
    dnc_reason: Optional[str] = Field(default=None, max_length=100)

class ContactCreate(ContactBase):
    """Create request payload for `public.contacts` (excludes DB-generated/server-owned fields)."""

    pass

class ContactUpdate(BaseModel):
    """Partial PATCH request payload for `public.contacts`."""

    customer_id: Optional[UUID] = None
    contact_type: Optional[ContactEntityTypeEnum] = None
    type: Optional[ContactNumberTypeEnum] = None
    number: Optional[str] = Field(default=None, max_length=20)
    finance_id: Optional[UUID] = None
    is_dnc: Optional[bool] = None
    dnc_reason: Optional[str] = Field(default=None, max_length=100)

class ContactResponse(BaseModel):
    """API response DTO for `public.contacts`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_id: UUID
    contact_type: ContactEntityTypeEnum
    type: ContactNumberTypeEnum
    number: str
    is_dnc: bool
    finance_id: Optional[UUID] = None
    phone_e164: Optional[str] = None
    dnc_reason: Optional[str] = None
    dnc_updated_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.addresses (Source: AutoFinex_final_schema.sql:111)
# ==============================================================================

class Address(Base):
    """Normalized physical address master (must NOT be shared across different finance companies).
    """

    __tablename__ = "addresses"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    house_no: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    street: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    street_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    village: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    land_mark: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    address: Mapped[Optional[str]] = mapped_column(
        String(225),
        nullable=True,
    )
    city: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    district: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    state: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    pincode: Mapped[Optional[str]] = mapped_column(
        String(10),
        nullable=True,
    )
    location: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    latitude: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 7),
        nullable=True,
    )
    longitude: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 7),
        nullable=True,
    )
    label: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )

    history_entries: Mapped[list["AddressHistory"]] = relationship(back_populates="address", cascade="all, delete-orphan")

class AddressBase(BaseModel):
    """Shared user-editable domain schema for `public.addresses`."""

    house_no: Optional[str] = Field(default=None, max_length=50)
    street: Optional[str] = Field(default=None, max_length=100)
    street_name: Optional[str] = Field(default=None, max_length=100)
    village: Optional[str] = Field(default=None, max_length=100)
    land_mark: Optional[str] = Field(default=None, max_length=100)
    address: Optional[str] = Field(default=None, max_length=225)
    city: Optional[str] = Field(default=None, max_length=100)
    district: Optional[str] = Field(default=None, max_length=100)
    state: Optional[str] = Field(default=None, max_length=100)
    pincode: Optional[str] = Field(default=None, max_length=10)
    location: Optional[str] = Field(default=None, max_length=255)
    latitude: Optional[Decimal] = None
    longitude: Optional[Decimal] = None
    label: Optional[str] = Field(default=None, max_length=20)

class AddressCreate(AddressBase):
    """Create request payload for `public.addresses` (excludes DB-generated/server-owned fields)."""

    pass

class AddressUpdate(BaseModel):
    """Partial PATCH request payload for `public.addresses`."""

    house_no: Optional[str] = Field(default=None, max_length=50)
    street: Optional[str] = Field(default=None, max_length=100)
    street_name: Optional[str] = Field(default=None, max_length=100)
    village: Optional[str] = Field(default=None, max_length=100)
    land_mark: Optional[str] = Field(default=None, max_length=100)
    address: Optional[str] = Field(default=None, max_length=225)
    city: Optional[str] = Field(default=None, max_length=100)
    district: Optional[str] = Field(default=None, max_length=100)
    state: Optional[str] = Field(default=None, max_length=100)
    pincode: Optional[str] = Field(default=None, max_length=10)
    location: Optional[str] = Field(default=None, max_length=255)
    latitude: Optional[Decimal] = None
    longitude: Optional[Decimal] = None
    label: Optional[str] = Field(default=None, max_length=20)

class AddressResponse(BaseModel):
    """API response DTO for `public.addresses`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    created_at: datetime
    house_no: Optional[str] = None
    street: Optional[str] = None
    street_name: Optional[str] = None
    village: Optional[str] = None
    land_mark: Optional[str] = None
    address: Optional[str] = None
    city: Optional[str] = None
    district: Optional[str] = None
    state: Optional[str] = None
    pincode: Optional[str] = None
    location: Optional[str] = None
    latitude: Optional[Decimal] = None
    longitude: Optional[Decimal] = None
    label: Optional[str] = None

# ==============================================================================
# TABLE: public.address_history (Source: AutoFinex_final_schema.sql:131)
# ==============================================================================

class AddressHistory(Base):
    """Versioned entity-to-address history log (polymorphic entity_type + entity_id).
    """

    __tablename__ = "address_history"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    entity_type: Mapped[AddressEntityTypeEnum] = mapped_column(
        SAEnum(AddressEntityTypeEnum, name='address_entity_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    entity_id: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    address_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.addresses.id', ondelete='CASCADE', name='fk_address_history_address'),
        nullable=False,
    )
    is_current: Mapped[Optional[int]] = mapped_column(
        SmallInteger,
        nullable=True,
        server_default=text('1'),
    )
    changed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    address: Mapped["Address"] = relationship(back_populates="history_entries")

class AddressHistoryBase(BaseModel):
    """Shared user-editable domain schema for `public.address_history`."""

    entity_type: AddressEntityTypeEnum
    entity_id: str = Field(..., max_length=50)
    address_id: UUID
    is_current: Optional[int] = Field(default=1)
    changed_at: Optional[datetime] = None

class AddressHistoryCreate(AddressHistoryBase):
    """Create request payload for `public.address_history` (excludes DB-generated/server-owned fields)."""

    pass

class AddressHistoryUpdate(BaseModel):
    """Partial PATCH request payload for `public.address_history`."""

    entity_type: Optional[AddressEntityTypeEnum] = None
    entity_id: Optional[str] = Field(default=None, max_length=50)
    address_id: Optional[UUID] = None
    is_current: Optional[int] = None
    changed_at: Optional[datetime] = None

class AddressHistoryResponse(BaseModel):
    """API response DTO for `public.address_history`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    entity_type: AddressEntityTypeEnum
    entity_id: str
    address_id: UUID
    is_current: Optional[int] = None
    changed_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.kyc_documents (Source: AutoFinex_final_schema.sql:176)
# ==============================================================================

class KycDocument(Base):
    """Encrypted/signed KYC documents and customer digital signatures (document_type='signature').
    """

    __tablename__ = "kyc_documents"
    __table_args__ = (
        CheckConstraint("(((document_type = ANY (ARRAY['aadhar_card'::kyc_document_type_enum, 'driving_license'::kyc_document_type_enum, 'voter_id'::kyc_document_type_enum])) AND (side = ANY (ARRAY['front'::kyc_document_side_enum, 'back'::kyc_document_side_enum]))) OR ((document_type <> ALL (ARRAY['aadhar_card'::kyc_document_type_enum, 'driving_license'::kyc_document_type_enum, 'voter_id'::kyc_document_type_enum])) AND (side = 'single'::kyc_document_side_enum)))", name='chk_kycdocs_side_valid'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    entity_type: Mapped[KycEntityTypeEnum] = mapped_column(
        SAEnum(KycEntityTypeEnum, name='kyc_entity_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    entity_id: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    document_type: Mapped[KycDocumentTypeEnum] = mapped_column(
        SAEnum(KycDocumentTypeEnum, name='kyc_document_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    side: Mapped[KycDocumentSideEnum] = mapped_column(
        SAEnum(KycDocumentSideEnum, name='kyc_document_side_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'single'::kyc_document_side_enum"),
    )
    file_name: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    file_path: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    file_size: Mapped[Optional[int]] = mapped_column(
        BigInteger,
        nullable=True,
    )
    mime_type: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    uploaded_by: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    uploaded_by_type: Mapped[KycUploaderTypeEnum] = mapped_column(
        SAEnum(KycUploaderTypeEnum, name='kyc_uploader_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'staff'::kyc_uploader_type_enum"),
    )
    uploaded_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    is_current: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('true'),
    )
    verification_status: Mapped[KycVerificationStatusEnum] = mapped_column(
        SAEnum(KycVerificationStatusEnum, name='kyc_verification_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'pending'::kyc_verification_status_enum"),
    )
    verified_by: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    verified_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    rejection_reason: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    remarks: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    created_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )

class KycDocumentBase(BaseModel):
    """Shared user-editable domain schema for `public.kyc_documents`."""

    entity_type: KycEntityTypeEnum
    entity_id: str = Field(..., max_length=50)
    document_type: KycDocumentTypeEnum
    file_path: str
    side: KycDocumentSideEnum = Field(default=KycDocumentSideEnum('single'))
    file_name: Optional[str] = Field(default=None, max_length=255)
    file_size: Optional[int] = None
    mime_type: Optional[str] = Field(default=None, max_length=100)
    uploaded_by: Optional[str] = Field(default=None, max_length=100)
    uploaded_by_type: KycUploaderTypeEnum = Field(default=KycUploaderTypeEnum('staff'))
    is_current: bool = Field(default=True)
    verification_status: KycVerificationStatusEnum = Field(default=KycVerificationStatusEnum('pending'))
    rejection_reason: Optional[str] = Field(default=None, max_length=255)
    remarks: Optional[str] = None

class KycDocumentCreate(KycDocumentBase):
    """Create request payload for `public.kyc_documents` (excludes DB-generated/server-owned fields)."""

    pass

class KycDocumentUpdate(BaseModel):
    """Partial PATCH request payload for `public.kyc_documents`."""

    entity_type: Optional[KycEntityTypeEnum] = None
    entity_id: Optional[str] = Field(default=None, max_length=50)
    document_type: Optional[KycDocumentTypeEnum] = None
    side: Optional[KycDocumentSideEnum] = None
    file_name: Optional[str] = Field(default=None, max_length=255)
    file_path: Optional[str] = None
    file_size: Optional[int] = None
    mime_type: Optional[str] = Field(default=None, max_length=100)
    uploaded_by: Optional[str] = Field(default=None, max_length=100)
    uploaded_by_type: Optional[KycUploaderTypeEnum] = None
    is_current: Optional[bool] = None
    verification_status: Optional[KycVerificationStatusEnum] = None
    rejection_reason: Optional[str] = Field(default=None, max_length=255)
    remarks: Optional[str] = None

class KycDocumentResponse(BaseModel):
    """API response DTO for `public.kyc_documents`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    entity_type: KycEntityTypeEnum
    entity_id: str
    document_type: KycDocumentTypeEnum
    side: KycDocumentSideEnum
    file_path: str
    uploaded_by_type: KycUploaderTypeEnum
    is_current: bool
    verification_status: KycVerificationStatusEnum
    file_name: Optional[str] = None
    file_size: Optional[int] = None
    mime_type: Optional[str] = None
    uploaded_by: Optional[str] = None
    uploaded_at: Optional[datetime] = None
    verified_by: Optional[str] = None
    verified_at: Optional[datetime] = None
    rejection_reason: Optional[str] = None
    remarks: Optional[str] = None
    created_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.customer_live_locations (Source: AutoFinex_final_schema.sql:1678)
# ==============================================================================

class CustomerLiveLocation(Base):
    """Core Pillar #2: Latest live GPS ping, home geofence distance, and risk score per customer.

    CORE PILLAR #2: Always ingest GPS pings through `public.fn_record_customer_live_location(...)` so home geofence distance (`<= 0.20 km`), `risk_level`, and `risk_score` are computed consistently in PostgreSQL.
    """

    __tablename__ = "customer_live_locations"
    __table_args__ = (
        UniqueConstraint('customer_id', name='customer_live_locations_customer_id_key'),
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
        ForeignKey('public.customers.id', ondelete='CASCADE', name='fk_cll_customer'),
        nullable=False,
    )
    latitude: Mapped[Decimal] = mapped_column(
        Numeric(10, 7),
        nullable=False,
    )
    longitude: Mapped[Decimal] = mapped_column(
        Numeric(10, 7),
        nullable=False,
    )
    speed: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(5, 2),
        nullable=True,
    )
    heading: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(5, 2),
        nullable=True,
    )
    accuracy: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(6, 2),
        nullable=True,
    )
    altitude: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(7, 2),
        nullable=True,
    )
    battery_level: Mapped[Optional[int]] = mapped_column(
        SmallInteger,
        nullable=True,
    )
    is_online: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('true'),
    )
    distance_from_home: Mapped[Decimal] = mapped_column(
        Numeric(8, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    risk_level: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default=text("'safe'::character varying"),
    )
    risk_score: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text('0'),
    )
    device_id: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    device_model: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    last_ping_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    customer: Mapped["Customer"] = relationship(back_populates="live_location")

class CustomerLiveLocationBase(BaseModel):
    """Shared user-editable domain schema for `public.customer_live_locations`."""

    customer_id: UUID
    latitude: Decimal
    longitude: Decimal
    speed: Optional[Decimal] = None
    heading: Optional[Decimal] = None
    accuracy: Optional[Decimal] = None
    altitude: Optional[Decimal] = None
    battery_level: Optional[int] = None
    is_online: bool = Field(default=True)
    device_id: Optional[str] = Field(default=None, max_length=150)
    device_model: Optional[str] = Field(default=None, max_length=100)

class CustomerLiveLocationCreate(CustomerLiveLocationBase):
    """Create request payload for `public.customer_live_locations` (excludes DB-generated/server-owned fields)."""

    pass

class CustomerLiveLocationUpdate(BaseModel):
    """Partial PATCH request payload for `public.customer_live_locations`."""

    customer_id: Optional[UUID] = None
    latitude: Optional[Decimal] = None
    longitude: Optional[Decimal] = None
    speed: Optional[Decimal] = None
    heading: Optional[Decimal] = None
    accuracy: Optional[Decimal] = None
    altitude: Optional[Decimal] = None
    battery_level: Optional[int] = None
    is_online: Optional[bool] = None
    device_id: Optional[str] = Field(default=None, max_length=150)
    device_model: Optional[str] = Field(default=None, max_length=100)

class CustomerLiveLocationResponse(BaseModel):
    """API response DTO for `public.customer_live_locations`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_id: UUID
    latitude: Decimal
    longitude: Decimal
    is_online: bool
    distance_from_home: Decimal
    risk_level: str
    risk_score: int
    last_ping_at: datetime
    updated_at: datetime
    speed: Optional[Decimal] = None
    heading: Optional[Decimal] = None
    accuracy: Optional[Decimal] = None
    altitude: Optional[Decimal] = None
    battery_level: Optional[int] = None
    device_id: Optional[str] = None
    device_model: Optional[str] = None

# ==============================================================================
# TABLE: public.wishlist (Source: AutoFinex_final_schema.sql:2449)
# ==============================================================================

class Wishlist(Base):
    """Customer App marketplace liked / wishlisted hosted vehicles.
    """

    __tablename__ = "wishlist"
    __table_args__ = (
        UniqueConstraint('customer_account_id', 'vehicle_detail_id', name='wishlist_customer_account_id_vehicle_detail_id_key'),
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
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_wishlist_account'),
        nullable=False,
    )
    vehicle_detail_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.vehicle_detail.id', ondelete='CASCADE', name='fk_wishlist_vehicle'),
        nullable=False,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    customer_account: Mapped["CustomerAccount"] = relationship(back_populates="wishlist_items")

class WishlistBase(BaseModel):
    """Shared user-editable domain schema for `public.wishlist`."""

    customer_account_id: UUID
    vehicle_detail_id: UUID

class WishlistCreate(WishlistBase):
    """Create request payload for `public.wishlist` (excludes DB-generated/server-owned fields)."""

    pass

class WishlistUpdate(BaseModel):
    """Partial PATCH request payload for `public.wishlist`."""

    customer_account_id: Optional[UUID] = None
    vehicle_detail_id: Optional[UUID] = None

class WishlistResponse(BaseModel):
    """API response DTO for `public.wishlist`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    vehicle_detail_id: UUID
    created_at: datetime

# ==============================================================================
# TABLE: public.provider_reviews (Source: AutoFinex_final_schema.sql:2165)
# ==============================================================================

class ProviderReview(Base):
    """Flipkart-style public finance company reviews (gated by verified loan_id ownership).

    FLIPKART-STYLE PUBLIC REVIEWS: Eligible only for customers holding a verified `loan_id` with that finance company (`UNIQUE(customer_account_id, loan_id)`). Reviews are readable publicly by all Customer App users.
    """

    __tablename__ = "provider_reviews"
    __table_args__ = (
        UniqueConstraint('customer_account_id', 'loan_id', name='provider_reviews_customer_account_id_loan_id_key'),
        CheckConstraint('((rating >= 1) AND (rating <= 5))', name='chk_review_rating'),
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
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_review_account'),
        nullable=False,
    )
    loan_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='CASCADE', name='fk_review_loan'),
        nullable=False,
    )
    finance_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_review_finance'),
        nullable=False,
    )
    rating: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
    )
    review_text: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    is_pinned: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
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

    customer_account: Mapped["CustomerAccount"] = relationship(back_populates="reviews")

class ProviderReviewBase(BaseModel):
    """Shared user-editable domain schema for `public.provider_reviews`."""

    customer_account_id: UUID
    loan_id: UUID
    finance_id: UUID
    rating: int
    review_text: Optional[str] = Field(default=None, max_length=500)
    is_pinned: bool = Field(default=False)

class ProviderReviewCreate(ProviderReviewBase):
    """Create request payload for `public.provider_reviews` (excludes DB-generated/server-owned fields)."""

    pass

class ProviderReviewUpdate(BaseModel):
    """Partial PATCH request payload for `public.provider_reviews`."""

    customer_account_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    finance_id: Optional[UUID] = None
    rating: Optional[int] = None
    review_text: Optional[str] = Field(default=None, max_length=500)
    is_pinned: Optional[bool] = None

class ProviderReviewResponse(BaseModel):
    """API response DTO for `public.provider_reviews`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    loan_id: UUID
    finance_id: UUID
    rating: int
    is_pinned: bool
    created_at: datetime
    updated_at: datetime
    review_text: Optional[str] = None

# ==============================================================================
# TABLE: public.notifications (Source: AutoFinex_final_schema.sql:213)
# ==============================================================================

class Notification(Base):
    """Customer notification inbox (EMI reminders, loan approvals, payment confirmations, offers).
    """

    __tablename__ = "notifications"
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
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_notif_account'),
        nullable=False,
    )
    type: Mapped[NotificationTypeEnum] = mapped_column(
        SAEnum(NotificationTypeEnum, name='notification_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'system'::notification_type_enum"),
    )
    title: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )
    body: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    deep_link: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    is_read: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    read_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    customer_account: Mapped[Optional["CustomerAccount"]] = relationship(back_populates="notifications")

class NotificationBase(BaseModel):
    """Shared user-editable domain schema for `public.notifications`."""

    customer_account_id: UUID
    title: str = Field(..., max_length=150)
    type: NotificationTypeEnum = Field(default=NotificationTypeEnum('system'))
    body: Optional[str] = Field(default=None, max_length=500)
    deep_link: Optional[str] = Field(default=None, max_length=255)
    is_read: bool = Field(default=False)

class NotificationCreate(NotificationBase):
    """Create request payload for `public.notifications` (excludes DB-generated/server-owned fields)."""

    pass

class NotificationUpdate(BaseModel):
    """Partial PATCH request payload for `public.notifications`."""

    customer_account_id: Optional[UUID] = None
    type: Optional[NotificationTypeEnum] = None
    title: Optional[str] = Field(default=None, max_length=150)
    body: Optional[str] = Field(default=None, max_length=500)
    deep_link: Optional[str] = Field(default=None, max_length=255)
    is_read: Optional[bool] = None

class NotificationResponse(BaseModel):
    """API response DTO for `public.notifications`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    type: NotificationTypeEnum
    title: str
    is_read: bool
    created_at: datetime
    body: Optional[str] = None
    deep_link: Optional[str] = None
    read_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.notification_settings (Source: AutoFinex_final_schema.sql:200)
# ==============================================================================

class NotificationSetting(Base):
    """Per-customer notification channel preferences (push, SMS, WhatsApp, email).
    """

    __tablename__ = "notification_settings"
    __table_args__ = (
        UniqueConstraint('customer_account_id', name='notification_settings_customer_account_id_key'),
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
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_notifsettings_account'),
        nullable=False,
    )
    sms_enabled: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('true'),
    )
    whatsapp_enabled: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('true'),
    )
    email_enabled: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('true'),
    )
    push_enabled: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('true'),
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    customer_account: Mapped["CustomerAccount"] = relationship(back_populates="notification_setting")

class NotificationSettingBase(BaseModel):
    """Shared user-editable domain schema for `public.notification_settings`."""

    customer_account_id: UUID
    sms_enabled: bool = Field(default=True)
    whatsapp_enabled: bool = Field(default=True)
    email_enabled: bool = Field(default=True)
    push_enabled: bool = Field(default=True)

class NotificationSettingCreate(NotificationSettingBase):
    """Create request payload for `public.notification_settings` (excludes DB-generated/server-owned fields)."""

    pass

class NotificationSettingUpdate(BaseModel):
    """Partial PATCH request payload for `public.notification_settings`."""

    customer_account_id: Optional[UUID] = None
    sms_enabled: Optional[bool] = None
    whatsapp_enabled: Optional[bool] = None
    email_enabled: Optional[bool] = None
    push_enabled: Optional[bool] = None

class NotificationSettingResponse(BaseModel):
    """API response DTO for `public.notification_settings`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    sms_enabled: bool
    whatsapp_enabled: bool
    email_enabled: bool
    push_enabled: bool
    updated_at: datetime

# ==============================================================================
# TABLE: public.app_payment_methods (Source: AutoFinex_final_schema.sql:160)
# ==============================================================================

class AppPaymentMethod(Base):
    """Customer's tokenized saved UPI / bank / card payment instruments.
    """

    __tablename__ = "app_payment_methods"
    __table_args__ = (
        UniqueConstraint('customer_account_id', 'gateway_token', name='app_payment_methods_customer_account_id_gateway_token_key'),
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
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_apm_account'),
        nullable=False,
    )
    method_type: Mapped[OnlinePayMethodEnum] = mapped_column(
        SAEnum(OnlinePayMethodEnum, name='online_pay_method_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    gateway_token: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    display_label: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    masked_identifier: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    issuer_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    is_default: Mapped[bool] = mapped_column(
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

    customer_account: Mapped["CustomerAccount"] = relationship(back_populates="payment_methods")

class AppPaymentMethodBase(BaseModel):
    """Shared user-editable domain schema for `public.app_payment_methods`."""

    customer_account_id: UUID
    method_type: OnlinePayMethodEnum
    gateway_token: str = Field(..., max_length=255)
    display_label: str = Field(..., max_length=100)
    masked_identifier: Optional[str] = Field(default=None, max_length=50)
    issuer_name: Optional[str] = Field(default=None, max_length=100)
    is_default: bool = Field(default=False)
    is_active: bool = Field(default=True)

class AppPaymentMethodCreate(AppPaymentMethodBase):
    """Create request payload for `public.app_payment_methods` (excludes DB-generated/server-owned fields)."""

    pass

class AppPaymentMethodUpdate(BaseModel):
    """Partial PATCH request payload for `public.app_payment_methods`."""

    customer_account_id: Optional[UUID] = None
    method_type: Optional[OnlinePayMethodEnum] = None
    gateway_token: Optional[str] = Field(default=None, max_length=255)
    display_label: Optional[str] = Field(default=None, max_length=100)
    masked_identifier: Optional[str] = Field(default=None, max_length=50)
    issuer_name: Optional[str] = Field(default=None, max_length=100)
    is_default: Optional[bool] = None
    is_active: Optional[bool] = None

class AppPaymentMethodResponse(BaseModel):
    """API response DTO for `public.app_payment_methods`. Redacts: gateway_token."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    method_type: OnlinePayMethodEnum
    display_label: str
    is_default: bool
    is_active: bool
    created_at: datetime
    masked_identifier: Optional[str] = None
    issuer_name: Optional[str] = None

# ==============================================================================
# TABLE: public.referrals (Source: AutoFinex_final_schema.sql:308)
# ==============================================================================

class Referral(Base):
    """Customer-to-customer app referral tracking.
    """

    __tablename__ = "referrals"
    __table_args__ = (
        UniqueConstraint('referral_code', name='referrals_referral_code_key'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    referrer_customer_account_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_referral_referrer'),
        nullable=False,
    )
    referral_code: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )
    referred_mobile_number: Mapped[Optional[str]] = mapped_column(
        String(15),
        nullable=True,
    )
    referred_customer_account_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customer_accounts.id', ondelete='SET NULL', name='fk_referral_referred'),
        nullable=True,
    )
    status: Mapped[ReferralStatusEnum] = mapped_column(
        SAEnum(ReferralStatusEnum, name='referral_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'pending'::referral_status_enum"),
    )
    reward_points: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text('0'),
    )
    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

class ReferralBase(BaseModel):
    """Shared user-editable domain schema for `public.referrals`."""

    referrer_customer_account_id: UUID
    referral_code: str = Field(..., max_length=20)
    referred_mobile_number: Optional[str] = Field(default=None, max_length=15)
    referred_customer_account_id: Optional[UUID] = None
    status: ReferralStatusEnum = Field(default=ReferralStatusEnum('pending'))
    reward_points: int = Field(default=0)
    completed_at: Optional[datetime] = None

class ReferralCreate(ReferralBase):
    """Create request payload for `public.referrals` (excludes DB-generated/server-owned fields)."""

    pass

class ReferralUpdate(BaseModel):
    """Partial PATCH request payload for `public.referrals`."""

    referrer_customer_account_id: Optional[UUID] = None
    referral_code: Optional[str] = Field(default=None, max_length=20)
    referred_mobile_number: Optional[str] = Field(default=None, max_length=15)
    referred_customer_account_id: Optional[UUID] = None
    status: Optional[ReferralStatusEnum] = None
    reward_points: Optional[int] = None
    completed_at: Optional[datetime] = None

class ReferralResponse(BaseModel):
    """API response DTO for `public.referrals`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    referrer_customer_account_id: UUID
    referral_code: str
    status: ReferralStatusEnum
    reward_points: int
    created_at: datetime
    referred_mobile_number: Optional[str] = None
    referred_customer_account_id: Optional[UUID] = None
    completed_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.rewards_ledger (Source: AutoFinex_final_schema.sql:324)
# ==============================================================================

class RewardsLedger(Base):
    """Customer loyalty points credit/debit ledger (note: reference_id is INTEGER in DB).

    KNOWN SCHEMA ANOMALY: `reference_id` is `INTEGER` in PostgreSQL even though platform IDs are `UUID`. Use `reference_type` + application mapping or request DB migration before storing UUIDs.
    """

    __tablename__ = "rewards_ledger"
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
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_rewards_account'),
        nullable=False,
    )
    txn_type: Mapped[RewardsTxnTypeEnum] = mapped_column(
        SAEnum(RewardsTxnTypeEnum, name='rewards_txn_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    points: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    balance_after: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    reference_type: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    reference_id: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    description: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    customer_account: Mapped["CustomerAccount"] = relationship(back_populates="rewards")

class RewardsLedgerBase(BaseModel):
    """Shared user-editable domain schema for `public.rewards_ledger`."""

    customer_account_id: UUID
    txn_type: RewardsTxnTypeEnum
    points: int
    balance_after: int
    reference_type: Optional[str] = Field(default=None, max_length=50)
    reference_id: Optional[int] = None
    description: Optional[str] = Field(default=None, max_length=255)

class RewardsLedgerCreate(RewardsLedgerBase):
    """Create request payload for `public.rewards_ledger` (excludes DB-generated/server-owned fields)."""

    pass

class RewardsLedgerUpdate(BaseModel):
    """Partial PATCH request payload for `public.rewards_ledger`."""

    customer_account_id: Optional[UUID] = None
    txn_type: Optional[RewardsTxnTypeEnum] = None
    points: Optional[int] = None
    balance_after: Optional[int] = None
    reference_type: Optional[str] = Field(default=None, max_length=50)
    reference_id: Optional[int] = None
    description: Optional[str] = Field(default=None, max_length=255)

class RewardsLedgerResponse(BaseModel):
    """API response DTO for `public.rewards_ledger`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    txn_type: RewardsTxnTypeEnum
    points: int
    balance_after: int
    created_at: datetime
    reference_type: Optional[str] = None
    reference_id: Optional[int] = None
    description: Optional[str] = None

# ==============================================================================
# TABLE: public.support_tickets (Source: AutoFinex_final_schema.sql:1366)
# ==============================================================================

class SupportTicket(Base):
    """In-app customer support tickets linked optionally to finance company or loan.
    """

    __tablename__ = "support_tickets"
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
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_ticket_account'),
        nullable=False,
    )
    category: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    subject: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )
    description: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    status: Mapped[SupportTicketStatusEnum] = mapped_column(
        SAEnum(SupportTicketStatusEnum, name='support_ticket_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'open'::support_ticket_status_enum"),
    )
    assigned_to: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_ticket_staff'),
        nullable=True,
    )
    resolved_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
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
    finance_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_ticket_finance'),
        nullable=True,
    )
    ticket_number: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    priority: Mapped[SupportPriorityEnum] = mapped_column(
        SAEnum(SupportPriorityEnum, name='support_priority_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'medium'::support_priority_enum"),
    )
    resolved_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_ticket_resolved_by'),
        nullable=True,
    )

    customer_account: Mapped["CustomerAccount"] = relationship(back_populates="support_tickets")

class SupportTicketBase(BaseModel):
    """Shared user-editable domain schema for `public.support_tickets`."""

    customer_account_id: UUID
    category: str = Field(..., max_length=100)
    subject: str = Field(..., max_length=150)
    description: Optional[str] = None
    status: SupportTicketStatusEnum = Field(default=SupportTicketStatusEnum('open'))
    assigned_to: Optional[UUID] = None
    resolved_at: Optional[datetime] = None
    finance_id: Optional[UUID] = None
    ticket_number: Optional[str] = Field(default=None, max_length=50)
    priority: SupportPriorityEnum = Field(default=SupportPriorityEnum('medium'))
    resolved_by: Optional[UUID] = None

class SupportTicketCreate(SupportTicketBase):
    """Create request payload for `public.support_tickets` (excludes DB-generated/server-owned fields)."""

    pass

class SupportTicketUpdate(BaseModel):
    """Partial PATCH request payload for `public.support_tickets`."""

    customer_account_id: Optional[UUID] = None
    category: Optional[str] = Field(default=None, max_length=100)
    subject: Optional[str] = Field(default=None, max_length=150)
    description: Optional[str] = None
    status: Optional[SupportTicketStatusEnum] = None
    assigned_to: Optional[UUID] = None
    resolved_at: Optional[datetime] = None
    finance_id: Optional[UUID] = None
    ticket_number: Optional[str] = Field(default=None, max_length=50)
    priority: Optional[SupportPriorityEnum] = None
    resolved_by: Optional[UUID] = None

class SupportTicketResponse(BaseModel):
    """API response DTO for `public.support_tickets`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_account_id: UUID
    category: str
    subject: str
    status: SupportTicketStatusEnum
    created_at: datetime
    updated_at: datetime
    priority: SupportPriorityEnum
    description: Optional[str] = None
    assigned_to: Optional[UUID] = None
    resolved_at: Optional[datetime] = None
    finance_id: Optional[UUID] = None
    ticket_number: Optional[str] = None
    resolved_by: Optional[UUID] = None

# ==============================================================================
# TABLE: public.history_entries (Source: AutoFinex_final_schema.sql:1720)
# ==============================================================================

class HistoryEntry(Base):
    """Audit timeline entries for customer/loan lifecycle events.
    """

    __tablename__ = "history_entries"
    __table_args__ = (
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
        ForeignKey('public.finance_detail.id', ondelete='SET NULL', name='fk_history_finance'),
        nullable=True,
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='CASCADE', name='fk_history_customer'),
        nullable=False,
    )
    entry_type: Mapped[HistoryEntryTypeEnum] = mapped_column(
        SAEnum(HistoryEntryTypeEnum, name='history_entry_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    message: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    entry_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    created_by: Mapped[Optional[str]] = mapped_column(
        String(255),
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

class HistoryEntryBase(BaseModel):
    """Shared user-editable domain schema for `public.history_entries`."""

    customer_id: UUID
    entry_type: HistoryEntryTypeEnum
    message: str
    entry_date: date
    finance_id: Optional[UUID] = None
    created_by: Optional[str] = Field(default=None, max_length=255)

class HistoryEntryCreate(HistoryEntryBase):
    """Create request payload for `public.history_entries` (excludes DB-generated/server-owned fields)."""

    pass

class HistoryEntryUpdate(BaseModel):
    """Partial PATCH request payload for `public.history_entries`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    entry_type: Optional[HistoryEntryTypeEnum] = None
    message: Optional[str] = None
    entry_date: Optional[date] = None
    created_by: Optional[str] = Field(default=None, max_length=255)

class HistoryEntryResponse(BaseModel):
    """API response DTO for `public.history_entries`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_id: UUID
    entry_type: HistoryEntryTypeEnum
    message: str
    entry_date: date
    finance_id: Optional[UUID] = None
    created_by: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

# ==============================================================================
# CUSTOMER APP WORKFLOW DTOs (Auth, Core Pillar #2 Location Tracking, Public Reviews)
# ==============================================================================


class OtpSendRequest(BaseModel):
    """OTP-first login request: WhatsApp OTP (primary) with SMS OTP fallback."""

    mobile_number: str = Field(..., min_length=10, max_length=15, description="10-digit Indian mobile or E.164 format")
    country_code: str = Field(default="+91", max_length=5)
    preferred_channel: str = Field(
        default="whatsapp",
        pattern="^(whatsapp|sms)$",
        description="Primary channel is 'whatsapp'; falls back to 'sms' automatically or on user choice.",
    )
    purpose: str = Field(
        default="login_or_signup",
        pattern="^(login_or_signup|loan_terms_acceptance|bank_link|profile_update)$",
    )


class OtpVerifyRequest(BaseModel):
    """OTP challenge verification payload."""

    mobile_number: str = Field(..., min_length=10, max_length=15)
    country_code: str = Field(default="+91", max_length=5)
    otp_code: str = Field(..., min_length=4, max_length=8)
    purpose: str = Field(default="login_or_signup", max_length=30)
    device_id: Optional[str] = Field(default=None, max_length=100)
    device_name: Optional[str] = Field(default=None, max_length=150)
    platform: Optional[str] = Field(default=None, max_length=20)


class AuthTokenResponse(BaseModel):
    """Issued after OTP verification; refresh token persists up to 90 days."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in_seconds: int
    customer_account: CustomerAccountResponse
    linked_finance_count: int = Field(default=0, ge=0)


class LiveLocationPingRequest(BaseModel):
    """Core Pillar #2: Flutter foreground/background GPS ping payload.

    Ingested via `SELECT public.fn_record_customer_live_location(...)` across each
    linked active customer profile whose finance company has `location_tracking` enabled.
    """

    latitude: Decimal = Field(..., ge=Decimal("-90"), le=Decimal("90"))
    longitude: Decimal = Field(..., ge=Decimal("-180"), le=Decimal("180"))
    speed: Optional[Decimal] = Field(default=None, ge=Decimal("0"))
    heading: Optional[Decimal] = Field(default=None, ge=Decimal("0"), le=Decimal("360"))
    accuracy: Optional[Decimal] = Field(default=None, ge=Decimal("0"))
    altitude: Optional[Decimal] = None
    battery_level: Optional[int] = Field(default=None, ge=0, le=100)
    device_id: Optional[str] = Field(default=None, max_length=100)
    device_model: Optional[str] = Field(default=None, max_length=100)


class LiveLocationPingResponse(BaseModel):
    """Direct response shape returned by `public.fn_record_customer_live_location(...)`."""

    status: str
    customer_id: UUID
    distance_from_home_km: Decimal
    is_home: bool
    risk_level: str = Field(..., pattern="^(safe|warning|high|critical)$")
    risk_score: int = Field(..., ge=0, le=100)
    timestamp: datetime


class PublicProviderReviewResponse(BaseModel):
    """Flipkart-style public finance company review visible to ALL Customer App users.

    Maps directly to `public.provider_reviews` (eligible only for verified loan holders).
    """

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    loan_id: UUID
    rating: int = Field(..., ge=1, le=5)
    review_text: Optional[str] = Field(default=None, max_length=500)
    is_pinned: bool
    created_at: datetime
    updated_at: datetime


__all__ = [
    'Base',
    'CustomerAccount',
    'CustomerAccountBase',
    'CustomerAccountCreate',
    'CustomerAccountUpdate',
    'CustomerAccountResponse',
    'OtpVerification',
    'OtpVerificationBase',
    'OtpVerificationCreate',
    'OtpVerificationUpdate',
    'OtpVerificationResponse',
    'RefreshToken',
    'RefreshTokenBase',
    'RefreshTokenCreate',
    'RefreshTokenUpdate',
    'RefreshTokenResponse',
    'MobCustomer',
    'MobCustomerBase',
    'MobCustomerCreate',
    'MobCustomerUpdate',
    'MobCustomerResponse',
    'Customer',
    'CustomerBase',
    'CustomerCreate',
    'CustomerUpdate',
    'CustomerResponse',
    'Guardian',
    'GuardianBase',
    'GuardianCreate',
    'GuardianUpdate',
    'GuardianResponse',
    'Contact',
    'ContactBase',
    'ContactCreate',
    'ContactUpdate',
    'ContactResponse',
    'Address',
    'AddressBase',
    'AddressCreate',
    'AddressUpdate',
    'AddressResponse',
    'AddressHistory',
    'AddressHistoryBase',
    'AddressHistoryCreate',
    'AddressHistoryUpdate',
    'AddressHistoryResponse',
    'KycDocument',
    'KycDocumentBase',
    'KycDocumentCreate',
    'KycDocumentUpdate',
    'KycDocumentResponse',
    'CustomerLiveLocation',
    'CustomerLiveLocationBase',
    'CustomerLiveLocationCreate',
    'CustomerLiveLocationUpdate',
    'CustomerLiveLocationResponse',
    'Wishlist',
    'WishlistBase',
    'WishlistCreate',
    'WishlistUpdate',
    'WishlistResponse',
    'ProviderReview',
    'ProviderReviewBase',
    'ProviderReviewCreate',
    'ProviderReviewUpdate',
    'ProviderReviewResponse',
    'Notification',
    'NotificationBase',
    'NotificationCreate',
    'NotificationUpdate',
    'NotificationResponse',
    'NotificationSetting',
    'NotificationSettingBase',
    'NotificationSettingCreate',
    'NotificationSettingUpdate',
    'NotificationSettingResponse',
    'AppPaymentMethod',
    'AppPaymentMethodBase',
    'AppPaymentMethodCreate',
    'AppPaymentMethodUpdate',
    'AppPaymentMethodResponse',
    'Referral',
    'ReferralBase',
    'ReferralCreate',
    'ReferralUpdate',
    'ReferralResponse',
    'RewardsLedger',
    'RewardsLedgerBase',
    'RewardsLedgerCreate',
    'RewardsLedgerUpdate',
    'RewardsLedgerResponse',
    'SupportTicket',
    'SupportTicketBase',
    'SupportTicketCreate',
    'SupportTicketUpdate',
    'SupportTicketResponse',
    'HistoryEntry',
    'HistoryEntryBase',
    'HistoryEntryCreate',
    'HistoryEntryUpdate',
    'HistoryEntryResponse',
    'OtpSendRequest',
    'OtpVerifyRequest',
    'AuthTokenResponse',
    'LiveLocationPingRequest',
    'LiveLocationPingResponse',
    'PublicProviderReviewResponse',
]
