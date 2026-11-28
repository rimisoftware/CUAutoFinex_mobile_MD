"""AutoFinex Second-Hand Vehicle Marketplace, 4-Step Loan Application & Active Loan Lifecycle Models.

15 PostgreSQL tables covering vehicle catalog/inventory (strict hosted-only marketplace rule), 4-step loan applications, stage timeline, digital T&C agreements, active loans, delivery checklist, documents, cancellations, Promise-to-Pay, binding loans, and bad debt.

Tech Stack: Python 3.12+ | FastAPI | SQLAlchemy 2.x (Async) | Pydantic v2 | PostgreSQL 18+

IMPORTANT:
  - These models mirror the EXISTING PostgreSQL database verbatim.
  - Do NOT alter or redesign database columns directly; submit schema change requests to the DB owner.
  - ForeignKeys referencing unassigned platform/accounting/voice tables (e.g., `public.finance_detail`,
    `public.users`, `public.acc_vouchers`) preserve exact DB constraints. Register stub/full Table
    declarations for those parent tables on `Base.metadata` in your application before metadata reflection.
"""

from __future__ import annotations

from datetime import date, datetime, time
from decimal import Decimal
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import (
    Boolean,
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
    Time,
    UniqueConstraint,
    text,
)
from sqlalchemy.dialects.postgresql import UUID as PG_UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .customer import Base
from .enums import (
    BodyTypeEnum,
    CancellationReasonEnum,
    CancellationStatusEnum,
    ChecklistItemEnum,
    DealTypeEnum,
    DocStatusEnum,
    FuelTypeEnum,
    GovtIdTypeEnum,
    LoanApplicationStatusEnum,
    LoanStatusEnum,
    OccupationTypeEnum,
    PayModeEnum,
    PtpCallStatusEnum,
    PtpStatusEnum,
    RcHolderEnum,
    RcStatusEnum,
    RelationTypeEnum,
    TermsTypeEnum,
    TransmissionEnum,
    VehicleMediaTypeEnum,
    VehicleStatusEnum,
)


# ==============================================================================
# TABLE: public.vehicle_info (Source: AutoFinex_final_schema.sql:1460)
# ==============================================================================

class VehicleInfo(Base):
    """Canonical vehicle make/model/variant catalog (brand, model_name, body_type, fuel_type).
    """

    __tablename__ = "vehicle_info"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    brand: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    model_name: Mapped[str] = mapped_column(
        String(255),
        nullable=False,
    )
    make_year: Mapped[int] = mapped_column(
        SmallInteger,
        nullable=False,
    )
    fuel_type: Mapped[FuelTypeEnum] = mapped_column(
        SAEnum(FuelTypeEnum, name='fuel_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    engine_capacity: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    fuel_tank_capacity: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    max_torque: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    top_speed: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    mileage: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    transmission: Mapped[Optional[TransmissionEnum]] = mapped_column(
        SAEnum(TransmissionEnum, name='transmission_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
    )
    seating_capacity: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    body_type: Mapped[Optional[BodyTypeEnum]] = mapped_column(
        SAEnum(BodyTypeEnum, name='body_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
    )
    base_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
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

    vehicles: Mapped[list["VehicleDetail"]] = relationship(back_populates="vehicle_info")

class VehicleInfoBase(BaseModel):
    """Shared user-editable domain schema for `public.vehicle_info`."""

    brand: str = Field(..., max_length=100)
    model_name: str = Field(..., max_length=255)
    make_year: int
    fuel_type: FuelTypeEnum
    engine_capacity: str = Field(..., max_length=50)
    base_price: Decimal
    fuel_tank_capacity: Optional[str] = Field(default=None, max_length=50)
    max_torque: Optional[str] = Field(default=None, max_length=50)
    top_speed: Optional[str] = Field(default=None, max_length=50)
    mileage: Optional[str] = Field(default=None, max_length=50)
    transmission: Optional[TransmissionEnum] = None
    seating_capacity: Optional[int] = None
    body_type: Optional[BodyTypeEnum] = None

class VehicleInfoCreate(VehicleInfoBase):
    """Create request payload for `public.vehicle_info` (excludes DB-generated/server-owned fields)."""

    pass

class VehicleInfoUpdate(BaseModel):
    """Partial PATCH request payload for `public.vehicle_info`."""

    brand: Optional[str] = Field(default=None, max_length=100)
    model_name: Optional[str] = Field(default=None, max_length=255)
    make_year: Optional[int] = None
    fuel_type: Optional[FuelTypeEnum] = None
    engine_capacity: Optional[str] = Field(default=None, max_length=50)
    fuel_tank_capacity: Optional[str] = Field(default=None, max_length=50)
    max_torque: Optional[str] = Field(default=None, max_length=50)
    top_speed: Optional[str] = Field(default=None, max_length=50)
    mileage: Optional[str] = Field(default=None, max_length=50)
    transmission: Optional[TransmissionEnum] = None
    seating_capacity: Optional[int] = None
    body_type: Optional[BodyTypeEnum] = None
    base_price: Optional[Decimal] = None

class VehicleInfoResponse(BaseModel):
    """API response DTO for `public.vehicle_info`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    brand: str
    model_name: str
    make_year: int
    fuel_type: FuelTypeEnum
    engine_capacity: str
    base_price: Decimal
    fuel_tank_capacity: Optional[str] = None
    max_torque: Optional[str] = None
    top_speed: Optional[str] = None
    mileage: Optional[str] = None
    transmission: Optional[TransmissionEnum] = None
    seating_capacity: Optional[int] = None
    body_type: Optional[BodyTypeEnum] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.vehicle_detail (Source: AutoFinex_final_schema.sql:1480)
# ==============================================================================

class VehicleDetail(Base):
    """Finance-company owned vehicle inventory. STRICT RULE: Customer App exposes ONLY status='hosted'.

    STRICT MARKETPLACE VISIBILITY RULE: Customer App public/browse APIs MUST ALWAYS filter `VehicleDetail.status == VehicleStatusEnum.HOSTED` AND verify the owning finance company is active (`finance_detail.is_active = 1`) and holds `has_feature(owner_id, 'customer_app')`.
    """

    __tablename__ = "vehicle_detail"
    __table_args__ = (
        UniqueConstraint('chassis_number', name='vehicle_detail_chassis_number_key'),
        UniqueConstraint('engine_number', name='vehicle_detail_engine_number_key'),
        UniqueConstraint('vehicle_number', name='vehicle_detail_vehicle_number_key'),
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
        ForeignKey('public.finance_detail.id', name='fk_vehicle_finance'),
        nullable=True,
    )
    vehicle_info_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.vehicle_info.id', ondelete='SET NULL', name='fk_vehicle_info'),
        nullable=True,
    )
    vehicle_number: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    vehicle_modal: Mapped[Optional[str]] = mapped_column(
        String(10),
        nullable=True,
    )
    chassis_number: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    engine_number: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    num_owner: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
        server_default=text('1'),
    )
    trip_driven: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
        server_default=text('0'),
    )
    color: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    variant: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    selling_price: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(12, 2),
        nullable=True,
    )
    emi_from: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(10, 2),
        nullable=True,
    )
    base_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
    )
    final_price: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
    )
    status: Mapped[Optional[VehicleStatusEnum]] = mapped_column(
        SAEnum(VehicleStatusEnum, name='vehicle_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'available'::vehicle_status_enum"),
    )
    created_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    selling_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    deal_type: Mapped[DealTypeEnum] = mapped_column(
        SAEnum(DealTypeEnum, name='deal_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    rc_holder: Mapped[Optional[RcHolderEnum]] = mapped_column(
        SAEnum(RcHolderEnum, name='rc_holder_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'Company'::rc_holder_enum"),
    )
    rc_status: Mapped[Optional[RcStatusEnum]] = mapped_column(
        SAEnum(RcStatusEnum, name='rc_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
        server_default=text("'original'::rc_status_enum"),
    )
    fc_expiry_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    insurance_expiry_date: Mapped[Optional[date]] = mapped_column(
        Date,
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
    updated_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    minimum_down_payment: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(12, 2),
        nullable=True,
    )

    vehicle_info: Mapped[Optional["VehicleInfo"]] = relationship(back_populates="vehicles")
    media: Mapped[list["VehicleMedia"]] = relationship(back_populates="vehicle", cascade="all, delete-orphan")
    assurances: Mapped[list["VehicleAssured"]] = relationship(back_populates="vehicle", cascade="all, delete-orphan")

class VehicleDetailBase(BaseModel):
    """Shared user-editable domain schema for `public.vehicle_detail`."""

    vehicle_number: str = Field(..., max_length=100)
    base_price: Decimal
    final_price: Decimal
    deal_type: DealTypeEnum
    finance_id: Optional[UUID] = None
    vehicle_info_id: Optional[UUID] = None
    vehicle_modal: Optional[str] = Field(default=None, max_length=10)
    chassis_number: Optional[str] = Field(default=None, max_length=255)
    engine_number: Optional[str] = Field(default=None, max_length=255)
    num_owner: Optional[int] = Field(default=1)
    trip_driven: Optional[int] = Field(default=0)
    color: Optional[str] = Field(default=None, max_length=100)
    variant: Optional[str] = Field(default=None, max_length=100)
    selling_price: Optional[Decimal] = None
    emi_from: Optional[Decimal] = None
    status: Optional[VehicleStatusEnum] = Field(default=VehicleStatusEnum('available'))
    created_date: Optional[date] = None
    selling_date: Optional[date] = None
    rc_holder: Optional[RcHolderEnum] = Field(default=RcHolderEnum('Company'))
    rc_status: Optional[RcStatusEnum] = Field(default=RcStatusEnum('original'))
    fc_expiry_date: Optional[date] = None
    insurance_expiry_date: Optional[date] = None
    remarks: Optional[str] = None
    minimum_down_payment: Optional[Decimal] = None

class VehicleDetailCreate(VehicleDetailBase):
    """Create request payload for `public.vehicle_detail` (excludes DB-generated/server-owned fields)."""

    pass

class VehicleDetailUpdate(BaseModel):
    """Partial PATCH request payload for `public.vehicle_detail`."""

    finance_id: Optional[UUID] = None
    vehicle_info_id: Optional[UUID] = None
    vehicle_number: Optional[str] = Field(default=None, max_length=100)
    vehicle_modal: Optional[str] = Field(default=None, max_length=10)
    chassis_number: Optional[str] = Field(default=None, max_length=255)
    engine_number: Optional[str] = Field(default=None, max_length=255)
    num_owner: Optional[int] = None
    trip_driven: Optional[int] = None
    color: Optional[str] = Field(default=None, max_length=100)
    variant: Optional[str] = Field(default=None, max_length=100)
    selling_price: Optional[Decimal] = None
    emi_from: Optional[Decimal] = None
    base_price: Optional[Decimal] = None
    final_price: Optional[Decimal] = None
    status: Optional[VehicleStatusEnum] = None
    created_date: Optional[date] = None
    selling_date: Optional[date] = None
    deal_type: Optional[DealTypeEnum] = None
    rc_holder: Optional[RcHolderEnum] = None
    rc_status: Optional[RcStatusEnum] = None
    fc_expiry_date: Optional[date] = None
    insurance_expiry_date: Optional[date] = None
    remarks: Optional[str] = None
    minimum_down_payment: Optional[Decimal] = None

class VehicleDetailResponse(BaseModel):
    """API response DTO for `public.vehicle_detail`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    vehicle_number: str
    base_price: Decimal
    final_price: Decimal
    deal_type: DealTypeEnum
    finance_id: Optional[UUID] = None
    vehicle_info_id: Optional[UUID] = None
    vehicle_modal: Optional[str] = None
    chassis_number: Optional[str] = None
    engine_number: Optional[str] = None
    num_owner: Optional[int] = None
    trip_driven: Optional[int] = None
    color: Optional[str] = None
    variant: Optional[str] = None
    selling_price: Optional[Decimal] = None
    emi_from: Optional[Decimal] = None
    status: Optional[VehicleStatusEnum] = None
    created_date: Optional[date] = None
    selling_date: Optional[date] = None
    rc_holder: Optional[RcHolderEnum] = None
    rc_status: Optional[RcStatusEnum] = None
    fc_expiry_date: Optional[date] = None
    insurance_expiry_date: Optional[date] = None
    remarks: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None
    minimum_down_payment: Optional[Decimal] = None

# ==============================================================================
# TABLE: public.vehicle_media (Source: AutoFinex_final_schema.sql:2432)
# ==============================================================================

class VehicleMedia(Base):
    """Ordered gallery photos and videos for hosted vehicles.
    """

    __tablename__ = "vehicle_media"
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
        ForeignKey('public.finance_detail.id', ondelete='SET NULL', name='fk_media_finance'),
        nullable=True,
    )
    vehicle_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.vehicle_detail.id', ondelete='CASCADE', name='fk_media_vehicle'),
        nullable=False,
    )
    media_url: Mapped[str] = mapped_column(
        String(500),
        nullable=False,
    )
    media_type: Mapped[VehicleMediaTypeEnum] = mapped_column(
        SAEnum(VehicleMediaTypeEnum, name='vehicle_media_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    thumbnail_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    is_primary: Mapped[Optional[int]] = mapped_column(
        SmallInteger,
        nullable=True,
        server_default=text('0'),
    )
    file_size: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    duration_seconds: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    upload_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
        server_default=text('CURRENT_DATE'),
    )
    created_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    vehicle: Mapped["VehicleDetail"] = relationship(back_populates="media")

class VehicleMediaBase(BaseModel):
    """Shared user-editable domain schema for `public.vehicle_media`."""

    vehicle_id: UUID
    media_url: str = Field(..., max_length=500)
    media_type: VehicleMediaTypeEnum
    finance_id: Optional[UUID] = None
    thumbnail_url: Optional[str] = Field(default=None, max_length=500)
    is_primary: Optional[int] = Field(default=0)
    file_size: Optional[int] = None
    duration_seconds: Optional[int] = None
    upload_date: Optional[date] = None

class VehicleMediaCreate(VehicleMediaBase):
    """Create request payload for `public.vehicle_media` (excludes DB-generated/server-owned fields)."""

    pass

class VehicleMediaUpdate(BaseModel):
    """Partial PATCH request payload for `public.vehicle_media`."""

    finance_id: Optional[UUID] = None
    vehicle_id: Optional[UUID] = None
    media_url: Optional[str] = Field(default=None, max_length=500)
    media_type: Optional[VehicleMediaTypeEnum] = None
    thumbnail_url: Optional[str] = Field(default=None, max_length=500)
    is_primary: Optional[int] = None
    file_size: Optional[int] = None
    duration_seconds: Optional[int] = None
    upload_date: Optional[date] = None

class VehicleMediaResponse(BaseModel):
    """API response DTO for `public.vehicle_media`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    vehicle_id: UUID
    media_url: str
    media_type: VehicleMediaTypeEnum
    finance_id: Optional[UUID] = None
    thumbnail_url: Optional[str] = None
    is_primary: Optional[int] = None
    file_size: Optional[int] = None
    duration_seconds: Optional[int] = None
    upload_date: Optional[date] = None
    created_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.vehicle_assured (Source: AutoFinex_final_schema.sql:2373)
# ==============================================================================

class VehicleAssured(Base):
    """Quality assurance / inspection badges attached to marketplace vehicles.
    """

    __tablename__ = "vehicle_assured"
    __table_args__ = (
        UniqueConstraint('vehicle_id', 'assurance_name', name='uq_vehicle_assurance'),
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
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_vehicle_assured_finance'),
        nullable=False,
    )
    vehicle_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.vehicle_detail.id', ondelete='CASCADE', name='fk_vehicle_assured_vehicle'),
        nullable=False,
    )
    assurance_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )
    remarks: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    created_by: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='RESTRICT', name='fk_vehicle_assured_created_by'),
        nullable=False,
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

    vehicle: Mapped["VehicleDetail"] = relationship(back_populates="assurances")

class VehicleAssuredBase(BaseModel):
    """Shared user-editable domain schema for `public.vehicle_assured`."""

    finance_id: UUID
    vehicle_id: UUID
    assurance_name: str = Field(..., max_length=150)
    created_by: UUID
    remarks: Optional[str] = None

class VehicleAssuredCreate(VehicleAssuredBase):
    """Create request payload for `public.vehicle_assured` (excludes DB-generated/server-owned fields)."""

    pass

class VehicleAssuredUpdate(BaseModel):
    """Partial PATCH request payload for `public.vehicle_assured`."""

    finance_id: Optional[UUID] = None
    vehicle_id: Optional[UUID] = None
    assurance_name: Optional[str] = Field(default=None, max_length=150)
    remarks: Optional[str] = None
    created_by: Optional[UUID] = None

class VehicleAssuredResponse(BaseModel):
    """API response DTO for `public.vehicle_assured`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    vehicle_id: UUID
    assurance_name: str
    created_by: UUID
    remarks: Optional[str] = None
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.loan_applications (Source: AutoFinex_final_schema.sql:1850)
# ==============================================================================

class LoanApplication(Base):
    """4-step Customer App loan request queued for AutoFinex Desktop (Loan Entry -> Requests).

    TRIGGER-GUARDED LIFECYCLE: `trg_loan_applications_preloan_guard` forbids setting `assigned_hplno`, `converted_customer_id`, or `converted_loan_id` unless `status == 'approved'`, blocks transitions out of terminal states (`approved`, `rejected`, `cancelled`), and forbids reusing `addresses.id` across different finance companies.
    """

    __tablename__ = "loan_applications"
    __table_args__ = (
        CheckConstraint('(((down_payment IS NULL) OR (down_payment >= (0)::numeric)) AND ((outstanding_amount IS NULL) OR (outstanding_amount >= (0)::numeric)) AND ((interest_rate IS NULL) OR (interest_rate >= (0)::numeric)) AND ((monthly_due_amount IS NULL) OR (monthly_due_amount >= (0)::numeric)) AND ((pre_booking_amount IS NULL) OR (pre_booking_amount >= (0)::numeric)) AND ((monthly_income IS NULL) OR (monthly_income >= (0)::numeric)) AND ((tenure_months IS NULL) OR (tenure_months > 0)))', name='chk_loanapp_amounts_nonneg'),
        CheckConstraint('((date_of_birth IS NULL) OR (date_of_birth <= CURRENT_DATE))', name='chk_loanapp_dob_not_future'),
        CheckConstraint('((due_month IS NULL) OR ((due_month >= 1) AND (due_month <= 31)))', name='chk_loanapp_due_month'),
        CheckConstraint("((gender IS NULL) OR ((gender)::text = ANY ((ARRAY['male'::character varying, 'female'::character varying])::text[])))", name='chk_loanapp_gender'),
        CheckConstraint("(((status = 'approved'::loan_application_status_enum) AND ((assigned_hplno IS NULL) OR (assigned_hplno > 0))) OR ((status <> 'approved'::loan_application_status_enum) AND (assigned_hplno IS NULL) AND (converted_customer_id IS NULL) AND (converted_loan_id IS NULL)))", name='chk_loanapp_hplno_on_approval'),
        CheckConstraint('(((penalty_amount IS NULL) OR (penalty_amount >= (0)::numeric)) AND ((penalty_days IS NULL) OR (penalty_days >= 0)) AND ((principle_part IS NULL) OR (principle_part >= (0)::numeric)) AND ((interest_part IS NULL) OR (interest_part >= (0)::numeric)) AND ((net_payment IS NULL) OR (net_payment >= (0)::numeric)) AND ((net_payable IS NULL) OR (net_payable >= (0)::numeric)) AND ((documentation_charge IS NULL) OR (documentation_charge >= (0)::numeric)) AND ((broker_commission IS NULL) OR (broker_commission >= (0)::numeric)))', name='chk_loanapp_preloan_amounts_nonneg'),
        CheckConstraint("((application_source)::text = ANY ((ARRAY['mobile'::character varying, 'system'::character varying])::text[]))", name='chk_loanapp_source'),
        CheckConstraint("((((application_source)::text = 'mobile'::text) AND (customer_account_id IS NOT NULL) AND (vehicle_detail_id IS NOT NULL)) OR (((application_source)::text = 'system'::text) AND (finance_id IS NOT NULL) AND (cname IS NOT NULL) AND ((status = 'draft'::loan_application_status_enum) OR (vehicle_detail_id IS NOT NULL))))", name='chk_loanapp_source_requirements'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    customer_account_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_loanapp_account'),
        nullable=True,
    )
    vehicle_detail_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.vehicle_detail.id', ondelete='RESTRICT', name='fk_loanapp_vehicle'),
        nullable=True,
    )
    finance_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.finance_detail.id', ondelete='SET NULL', name='fk_loanapp_finance'),
        nullable=True,
    )
    application_source: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default=text("'mobile'::character varying"),
    )
    status: Mapped[LoanApplicationStatusEnum] = mapped_column(
        SAEnum(LoanApplicationStatusEnum, name='loan_application_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'draft'::loan_application_status_enum"),
    )
    entered_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_loanapp_entered_by'),
        nullable=True,
    )
    assigned_to_user_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_loanapp_assigned_user'),
        nullable=True,
    )
    approved_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_loanapp_approved_by'),
        nullable=True,
    )
    approved_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    submitted_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    decided_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    rejection_reason: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    verification_notes: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    converted_customer_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='SET NULL', name='fk_loanapp_converted_customer'),
        nullable=True,
    )
    converted_loan_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='SET NULL', name='fk_loanapp_converted_loan'),
        nullable=True,
    )
    assigned_hplno: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    cname: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    relative_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    relation_type: Mapped[RelationTypeEnum] = mapped_column(
        SAEnum(RelationTypeEnum, name='relation_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'S/O'::relation_type_enum"),
    )
    date_of_birth: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    gender: Mapped[Optional[str]] = mapped_column(
        String(10),
        nullable=True,
    )
    primary_mobile: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )
    alter_native_num: Mapped[Optional[str]] = mapped_column(
        String(15),
        nullable=True,
    )
    work_office_phone: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )
    work_office_address: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    occupation_type: Mapped[OccupationTypeEnum] = mapped_column(
        SAEnum(OccupationTypeEnum, name='occupation_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'salaried'::occupation_type_enum"),
    )
    occupation_other_type: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    occupation_name: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    monthly_income: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(12, 2),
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
    customer_address_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.addresses.id', ondelete='SET NULL', name='fk_loanapp_customer_address'),
        nullable=True,
    )
    gname: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    gfname_value: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    gfname_unit: Mapped[Optional[str]] = mapped_column(
        String(10),
        nullable=True,
    )
    guardian_mobile: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )
    guardian_work_phone: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )
    guardian_work_address: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    guardian_profession: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    guardian_aadhar_id: Mapped[Optional[str]] = mapped_column(
        String(12),
        nullable=True,
    )
    guardian_other_govt_id_type: Mapped[Optional[GovtIdTypeEnum]] = mapped_column(
        SAEnum(GovtIdTypeEnum, name='govt_id_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
    )
    guardian_other_govt_id_number: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    guardian_remarks: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    guardian_address_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.addresses.id', ondelete='SET NULL', name='fk_loanapp_guardian_address'),
        nullable=True,
    )
    loan_type: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    hp_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        nullable=True,
    )
    pre_booking_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(12, 2),
        nullable=True,
    )
    down_payment: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    outstanding_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    approved_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    interest_rate: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(5, 2),
        nullable=True,
    )
    tenure_months: Mapped[Optional[int]] = mapped_column(
        SmallInteger,
        nullable=True,
    )
    due_month: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    monthly_due_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    first_due_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    penalty_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    penalty_days: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    principle_part: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    interest_part: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    net_payment: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    net_payable: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    broker_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    dealer_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    documentation_charge: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    broker_commission: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    loan_remarks: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    visiting_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    visiting_time: Mapped[Optional[time]] = mapped_column(
        Time,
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

    stage_history: Mapped[list["LoanApplicationStageHistory"]] = relationship(back_populates="loan_application", cascade="all, delete-orphan")
    terms_agreements: Mapped[list["LoanTermsAgreement"]] = relationship(back_populates="loan_application", cascade="all, delete-orphan")
    cancellations: Mapped[list["LoanCancellation"]] = relationship(back_populates="loan_application")

class LoanApplicationBase(BaseModel):
    """Shared user-editable domain schema for `public.loan_applications`."""

    customer_account_id: Optional[UUID] = None
    vehicle_detail_id: Optional[UUID] = None
    finance_id: Optional[UUID] = None
    application_source: str = Field(default='mobile', max_length=20)
    status: LoanApplicationStatusEnum = Field(default=LoanApplicationStatusEnum('draft'))
    entered_by: Optional[UUID] = None
    assigned_to_user_id: Optional[UUID] = None
    submitted_at: Optional[datetime] = None
    rejection_reason: Optional[str] = None
    verification_notes: Optional[str] = None
    cname: Optional[str] = Field(default=None, max_length=100)
    relative_name: Optional[str] = Field(default=None, max_length=100)
    relation_type: RelationTypeEnum = Field(default=RelationTypeEnum('S/O'))
    date_of_birth: Optional[date] = None
    gender: Optional[str] = Field(default=None, max_length=10)
    primary_mobile: Optional[str] = Field(default=None, max_length=20)
    alter_native_num: Optional[str] = Field(default=None, max_length=15)
    work_office_phone: Optional[str] = Field(default=None, max_length=20)
    work_office_address: Optional[str] = None
    occupation_type: OccupationTypeEnum = Field(default=OccupationTypeEnum('salaried'))
    occupation_other_type: Optional[str] = Field(default=None, max_length=50)
    occupation_name: Optional[str] = Field(default=None, max_length=50)
    monthly_income: Optional[Decimal] = None
    aadhar_id: Optional[str] = Field(default=None, max_length=12)
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = Field(default=None, max_length=50)
    customer_address_id: Optional[UUID] = None
    gname: Optional[str] = Field(default=None, max_length=100)
    gfname_value: Optional[str] = Field(default=None, max_length=100)
    gfname_unit: Optional[str] = Field(default=None, max_length=10)
    guardian_mobile: Optional[str] = Field(default=None, max_length=20)
    guardian_work_phone: Optional[str] = Field(default=None, max_length=20)
    guardian_work_address: Optional[str] = None
    guardian_profession: Optional[str] = Field(default=None, max_length=100)
    guardian_aadhar_id: Optional[str] = Field(default=None, max_length=12)
    guardian_other_govt_id_type: Optional[GovtIdTypeEnum] = None
    guardian_other_govt_id_number: Optional[str] = Field(default=None, max_length=50)
    guardian_remarks: Optional[str] = Field(default=None, max_length=100)
    guardian_address_id: Optional[UUID] = None
    loan_type: Optional[str] = Field(default=None, max_length=50)
    hp_date: Optional[date] = None
    payment_id: Optional[UUID] = None
    pre_booking_amount: Optional[Decimal] = None
    down_payment: Optional[Decimal] = None
    outstanding_amount: Optional[Decimal] = None
    approved_amount: Optional[Decimal] = None
    interest_rate: Optional[Decimal] = None
    tenure_months: Optional[int] = None
    due_month: Optional[int] = None
    monthly_due_amount: Optional[Decimal] = None
    first_due_date: Optional[date] = None
    penalty_amount: Optional[Decimal] = None
    penalty_days: Optional[int] = None
    principle_part: Optional[Decimal] = None
    interest_part: Optional[Decimal] = None
    net_payment: Optional[Decimal] = None
    net_payable: Optional[Decimal] = None
    broker_name: Optional[str] = Field(default=None, max_length=100)
    dealer_name: Optional[str] = Field(default=None, max_length=100)
    documentation_charge: Optional[Decimal] = None
    broker_commission: Optional[Decimal] = None
    loan_remarks: Optional[str] = None
    visiting_date: Optional[date] = None
    visiting_time: Optional[time] = None

class LoanApplicationCreate(LoanApplicationBase):
    """Create request payload for `public.loan_applications` (excludes DB-generated/server-owned fields)."""

    pass

class LoanApplicationUpdate(BaseModel):
    """Partial PATCH request payload for `public.loan_applications`."""

    customer_account_id: Optional[UUID] = None
    vehicle_detail_id: Optional[UUID] = None
    finance_id: Optional[UUID] = None
    application_source: Optional[str] = Field(default=None, max_length=20)
    status: Optional[LoanApplicationStatusEnum] = None
    entered_by: Optional[UUID] = None
    assigned_to_user_id: Optional[UUID] = None
    submitted_at: Optional[datetime] = None
    rejection_reason: Optional[str] = None
    verification_notes: Optional[str] = None
    cname: Optional[str] = Field(default=None, max_length=100)
    relative_name: Optional[str] = Field(default=None, max_length=100)
    relation_type: Optional[RelationTypeEnum] = None
    date_of_birth: Optional[date] = None
    gender: Optional[str] = Field(default=None, max_length=10)
    primary_mobile: Optional[str] = Field(default=None, max_length=20)
    alter_native_num: Optional[str] = Field(default=None, max_length=15)
    work_office_phone: Optional[str] = Field(default=None, max_length=20)
    work_office_address: Optional[str] = None
    occupation_type: Optional[OccupationTypeEnum] = None
    occupation_other_type: Optional[str] = Field(default=None, max_length=50)
    occupation_name: Optional[str] = Field(default=None, max_length=50)
    monthly_income: Optional[Decimal] = None
    aadhar_id: Optional[str] = Field(default=None, max_length=12)
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = Field(default=None, max_length=50)
    customer_address_id: Optional[UUID] = None
    gname: Optional[str] = Field(default=None, max_length=100)
    gfname_value: Optional[str] = Field(default=None, max_length=100)
    gfname_unit: Optional[str] = Field(default=None, max_length=10)
    guardian_mobile: Optional[str] = Field(default=None, max_length=20)
    guardian_work_phone: Optional[str] = Field(default=None, max_length=20)
    guardian_work_address: Optional[str] = None
    guardian_profession: Optional[str] = Field(default=None, max_length=100)
    guardian_aadhar_id: Optional[str] = Field(default=None, max_length=12)
    guardian_other_govt_id_type: Optional[GovtIdTypeEnum] = None
    guardian_other_govt_id_number: Optional[str] = Field(default=None, max_length=50)
    guardian_remarks: Optional[str] = Field(default=None, max_length=100)
    guardian_address_id: Optional[UUID] = None
    loan_type: Optional[str] = Field(default=None, max_length=50)
    hp_date: Optional[date] = None
    payment_id: Optional[UUID] = None
    pre_booking_amount: Optional[Decimal] = None
    down_payment: Optional[Decimal] = None
    outstanding_amount: Optional[Decimal] = None
    approved_amount: Optional[Decimal] = None
    interest_rate: Optional[Decimal] = None
    tenure_months: Optional[int] = None
    due_month: Optional[int] = None
    monthly_due_amount: Optional[Decimal] = None
    first_due_date: Optional[date] = None
    penalty_amount: Optional[Decimal] = None
    penalty_days: Optional[int] = None
    principle_part: Optional[Decimal] = None
    interest_part: Optional[Decimal] = None
    net_payment: Optional[Decimal] = None
    net_payable: Optional[Decimal] = None
    broker_name: Optional[str] = Field(default=None, max_length=100)
    dealer_name: Optional[str] = Field(default=None, max_length=100)
    documentation_charge: Optional[Decimal] = None
    broker_commission: Optional[Decimal] = None
    loan_remarks: Optional[str] = None
    visiting_date: Optional[date] = None
    visiting_time: Optional[time] = None

class LoanApplicationResponse(BaseModel):
    """API response DTO for `public.loan_applications`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    application_source: str
    status: LoanApplicationStatusEnum
    relation_type: RelationTypeEnum
    occupation_type: OccupationTypeEnum
    created_at: datetime
    updated_at: datetime
    customer_account_id: Optional[UUID] = None
    vehicle_detail_id: Optional[UUID] = None
    finance_id: Optional[UUID] = None
    entered_by: Optional[UUID] = None
    assigned_to_user_id: Optional[UUID] = None
    approved_by: Optional[UUID] = None
    approved_at: Optional[datetime] = None
    submitted_at: Optional[datetime] = None
    decided_at: Optional[datetime] = None
    rejection_reason: Optional[str] = None
    verification_notes: Optional[str] = None
    converted_customer_id: Optional[UUID] = None
    converted_loan_id: Optional[UUID] = None
    assigned_hplno: Optional[int] = None
    cname: Optional[str] = None
    relative_name: Optional[str] = None
    date_of_birth: Optional[date] = None
    gender: Optional[str] = None
    primary_mobile: Optional[str] = None
    alter_native_num: Optional[str] = None
    work_office_phone: Optional[str] = None
    work_office_address: Optional[str] = None
    occupation_other_type: Optional[str] = None
    occupation_name: Optional[str] = None
    monthly_income: Optional[Decimal] = None
    aadhar_id: Optional[str] = None
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = None
    customer_address_id: Optional[UUID] = None
    gname: Optional[str] = None
    gfname_value: Optional[str] = None
    gfname_unit: Optional[str] = None
    guardian_mobile: Optional[str] = None
    guardian_work_phone: Optional[str] = None
    guardian_work_address: Optional[str] = None
    guardian_profession: Optional[str] = None
    guardian_aadhar_id: Optional[str] = None
    guardian_other_govt_id_type: Optional[GovtIdTypeEnum] = None
    guardian_other_govt_id_number: Optional[str] = None
    guardian_remarks: Optional[str] = None
    guardian_address_id: Optional[UUID] = None
    loan_type: Optional[str] = None
    hp_date: Optional[date] = None
    payment_id: Optional[UUID] = None
    pre_booking_amount: Optional[Decimal] = None
    down_payment: Optional[Decimal] = None
    outstanding_amount: Optional[Decimal] = None
    approved_amount: Optional[Decimal] = None
    interest_rate: Optional[Decimal] = None
    tenure_months: Optional[int] = None
    due_month: Optional[int] = None
    monthly_due_amount: Optional[Decimal] = None
    first_due_date: Optional[date] = None
    penalty_amount: Optional[Decimal] = None
    penalty_days: Optional[int] = None
    principle_part: Optional[Decimal] = None
    interest_part: Optional[Decimal] = None
    net_payment: Optional[Decimal] = None
    net_payable: Optional[Decimal] = None
    broker_name: Optional[str] = None
    dealer_name: Optional[str] = None
    documentation_charge: Optional[Decimal] = None
    broker_commission: Optional[Decimal] = None
    loan_remarks: Optional[str] = None
    visiting_date: Optional[date] = None
    visiting_time: Optional[time] = None

# ==============================================================================
# TABLE: public.loan_application_stage_history (Source: AutoFinex_final_schema.sql:1945)
# ==============================================================================

class LoanApplicationStageHistory(Base):
    """Auto-populated audit trail of loan_applications.status transitions (via trigger).
    """

    __tablename__ = "loan_application_stage_history"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    loan_application_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loan_applications.id', ondelete='CASCADE', name='fk_lash_app'),
        nullable=False,
    )
    from_status: Mapped[Optional[LoanApplicationStatusEnum]] = mapped_column(
        SAEnum(LoanApplicationStatusEnum, name='loan_application_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=True,
    )
    to_status: Mapped[LoanApplicationStatusEnum] = mapped_column(
        SAEnum(LoanApplicationStatusEnum, name='loan_application_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    changed_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_lash_changed_by'),
        nullable=True,
    )
    remarks: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    transitioned_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    loan_application: Mapped["LoanApplication"] = relationship(back_populates="stage_history")

class LoanApplicationStageHistoryBase(BaseModel):
    """Shared user-editable domain schema for `public.loan_application_stage_history`."""

    loan_application_id: UUID
    to_status: LoanApplicationStatusEnum
    from_status: Optional[LoanApplicationStatusEnum] = None
    changed_by: Optional[UUID] = None
    remarks: Optional[str] = None

class LoanApplicationStageHistoryCreate(LoanApplicationStageHistoryBase):
    """Create request payload for `public.loan_application_stage_history` (excludes DB-generated/server-owned fields)."""

    pass

class LoanApplicationStageHistoryUpdate(BaseModel):
    """Partial PATCH request payload for `public.loan_application_stage_history`."""

    loan_application_id: Optional[UUID] = None
    from_status: Optional[LoanApplicationStatusEnum] = None
    to_status: Optional[LoanApplicationStatusEnum] = None
    changed_by: Optional[UUID] = None
    remarks: Optional[str] = None

class LoanApplicationStageHistoryResponse(BaseModel):
    """API response DTO for `public.loan_application_stage_history`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    loan_application_id: UUID
    to_status: LoanApplicationStatusEnum
    transitioned_at: datetime
    from_status: Optional[LoanApplicationStatusEnum] = None
    changed_by: Optional[UUID] = None
    remarks: Optional[str] = None

# ==============================================================================
# TABLE: public.loan_terms_agreements (Source: AutoFinex_final_schema.sql:1976)
# ==============================================================================

class LoanTermsAgreement(Base):
    """Legally auditable Terms & Conditions / digital acceptance record prior to loan conversion.
    """

    __tablename__ = "loan_terms_agreements"
    __table_args__ = (
        CheckConstraint('((loan_application_id IS NOT NULL) OR (loan_id IS NOT NULL))', name='chk_terms_target'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    loan_application_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loan_applications.id', ondelete='CASCADE', name='fk_terms_loanapp'),
        nullable=True,
    )
    loan_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='CASCADE', name='fk_terms_loan'),
        nullable=True,
    )
    terms_type: Mapped[TermsTypeEnum] = mapped_column(
        SAEnum(TermsTypeEnum, name='terms_type_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    terms_version: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )
    accepted: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('true'),
    )
    accepted_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    ip_address: Mapped[Optional[str]] = mapped_column(
        String(45),
        nullable=True,
    )
    device_info: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )

    loan_application: Mapped[Optional["LoanApplication"]] = relationship(back_populates="terms_agreements")
    loan: Mapped[Optional["Loan"]] = relationship(back_populates="terms_agreements")

class LoanTermsAgreementBase(BaseModel):
    """Shared user-editable domain schema for `public.loan_terms_agreements`."""

    terms_type: TermsTypeEnum
    terms_version: str = Field(..., max_length=20)
    loan_application_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    accepted: bool = Field(default=True)
    accepted_at: Optional[datetime] = None
    ip_address: Optional[str] = Field(default=None, max_length=45)
    device_info: Optional[str] = Field(default=None, max_length=150)

class LoanTermsAgreementCreate(LoanTermsAgreementBase):
    """Create request payload for `public.loan_terms_agreements` (excludes DB-generated/server-owned fields)."""

    pass

class LoanTermsAgreementUpdate(BaseModel):
    """Partial PATCH request payload for `public.loan_terms_agreements`."""

    loan_application_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    terms_type: Optional[TermsTypeEnum] = None
    terms_version: Optional[str] = Field(default=None, max_length=20)
    accepted: Optional[bool] = None
    accepted_at: Optional[datetime] = None
    ip_address: Optional[str] = Field(default=None, max_length=45)
    device_info: Optional[str] = Field(default=None, max_length=150)

class LoanTermsAgreementResponse(BaseModel):
    """API response DTO for `public.loan_terms_agreements`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    terms_type: TermsTypeEnum
    terms_version: str
    accepted: bool
    accepted_at: datetime
    loan_application_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    ip_address: Optional[str] = None
    device_info: Optional[str] = None

# ==============================================================================
# TABLE: public.loans (Source: AutoFinex_final_schema.sql:1735)
# ==============================================================================

class Loan(Base):
    """Active Hire-Purchase / vehicle loan contract created ONLY after approval + T&C + OTP.
    """

    __tablename__ = "loans"
    __table_args__ = (
        CheckConstraint('((processing_fee >= 0.00) AND (foreclosure_charge >= 0.00) AND (other_taxable_fees >= 0.00))', name='chk_loans_fee_heads_nonneg'),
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
        ForeignKey('public.finance_detail.id', ondelete='SET NULL', name='fk_loans_finance'),
        nullable=True,
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='CASCADE', name='fk_loans_customer'),
        nullable=False,
    )
    vehicle_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.vehicle_detail.id', ondelete='SET NULL', name='fk_loans_vehicle'),
        nullable=True,
    )
    loan_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
    hp_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    hp_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    due_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    due_month: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    interest_rate: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(5, 2),
        nullable=True,
    )
    penalty_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    penalty_days: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text('0'),
    )
    principle_part: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    interest_part: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    due_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    down_payment: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    net_payment: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    net_payable: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    pay_mode_1_amount: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    hand_loan: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    hand_loan_remarks: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    broker_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    dealer_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    documentation_charge: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    broker_commission: Mapped[Optional[Decimal]] = mapped_column(
        Numeric(15, 2),
        nullable=True,
    )
    remarks: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    disbursement_voucher_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        nullable=True,
    )
    processing_fee: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    foreclosure_charge: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    other_taxable_fees: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    fee_tax_invoice_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loan_charge_invoices.id', ondelete='SET NULL', name='fk_loans_fee_tax_invoice'),
        nullable=True,
    )

    terms_agreements: Mapped[list["LoanTermsAgreement"]] = relationship(back_populates="loan")
    delivery_checklist_items: Mapped[list["DeliveryChecklist"]] = relationship(back_populates="loan", cascade="all, delete-orphan")
    cancellations: Mapped[list["LoanCancellation"]] = relationship(back_populates="loan")
    promises_to_pay: Mapped[list["PromiseToPay"]] = relationship(back_populates="loan")

class LoanBase(BaseModel):
    """Shared user-editable domain schema for `public.loans`."""

    customer_id: UUID
    loan_type: str = Field(..., max_length=50)
    finance_id: Optional[UUID] = None
    vehicle_id: Optional[UUID] = None
    hp_amount: Optional[Decimal] = None
    hp_date: Optional[date] = None
    due_date: Optional[date] = None
    due_month: Optional[int] = None
    interest_rate: Optional[Decimal] = None
    penalty_amount: Optional[Decimal] = None
    penalty_days: int = Field(default=0)
    principle_part: Optional[Decimal] = None
    interest_part: Optional[Decimal] = None
    due_amount: Optional[Decimal] = None
    down_payment: Optional[Decimal] = None
    net_payment: Optional[Decimal] = None
    net_payable: Optional[Decimal] = None
    pay_mode_1_amount: Optional[Decimal] = None
    hand_loan: Optional[Decimal] = None
    hand_loan_remarks: Optional[str] = None
    broker_name: Optional[str] = Field(default=None, max_length=100)
    dealer_name: Optional[str] = Field(default=None, max_length=100)
    documentation_charge: Optional[Decimal] = None
    broker_commission: Optional[Decimal] = None
    remarks: Optional[str] = None
    disbursement_voucher_id: Optional[UUID] = None
    processing_fee: Decimal = Field(default=Decimal('0.00'))
    foreclosure_charge: Decimal = Field(default=Decimal('0.00'))
    other_taxable_fees: Decimal = Field(default=Decimal('0.00'))
    fee_tax_invoice_id: Optional[UUID] = None

class LoanCreate(LoanBase):
    """Create request payload for `public.loans` (excludes DB-generated/server-owned fields)."""

    pass

class LoanUpdate(BaseModel):
    """Partial PATCH request payload for `public.loans`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    vehicle_id: Optional[UUID] = None
    loan_type: Optional[str] = Field(default=None, max_length=50)
    hp_amount: Optional[Decimal] = None
    hp_date: Optional[date] = None
    due_date: Optional[date] = None
    due_month: Optional[int] = None
    interest_rate: Optional[Decimal] = None
    penalty_amount: Optional[Decimal] = None
    penalty_days: Optional[int] = None
    principle_part: Optional[Decimal] = None
    interest_part: Optional[Decimal] = None
    due_amount: Optional[Decimal] = None
    down_payment: Optional[Decimal] = None
    net_payment: Optional[Decimal] = None
    net_payable: Optional[Decimal] = None
    pay_mode_1_amount: Optional[Decimal] = None
    hand_loan: Optional[Decimal] = None
    hand_loan_remarks: Optional[str] = None
    broker_name: Optional[str] = Field(default=None, max_length=100)
    dealer_name: Optional[str] = Field(default=None, max_length=100)
    documentation_charge: Optional[Decimal] = None
    broker_commission: Optional[Decimal] = None
    remarks: Optional[str] = None
    disbursement_voucher_id: Optional[UUID] = None
    processing_fee: Optional[Decimal] = None
    foreclosure_charge: Optional[Decimal] = None
    other_taxable_fees: Optional[Decimal] = None
    fee_tax_invoice_id: Optional[UUID] = None

class LoanResponse(BaseModel):
    """API response DTO for `public.loans`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    customer_id: UUID
    loan_type: str
    penalty_days: int
    processing_fee: Decimal
    foreclosure_charge: Decimal
    other_taxable_fees: Decimal
    finance_id: Optional[UUID] = None
    vehicle_id: Optional[UUID] = None
    hp_amount: Optional[Decimal] = None
    hp_date: Optional[date] = None
    due_date: Optional[date] = None
    due_month: Optional[int] = None
    interest_rate: Optional[Decimal] = None
    penalty_amount: Optional[Decimal] = None
    principle_part: Optional[Decimal] = None
    interest_part: Optional[Decimal] = None
    due_amount: Optional[Decimal] = None
    down_payment: Optional[Decimal] = None
    net_payment: Optional[Decimal] = None
    net_payable: Optional[Decimal] = None
    pay_mode_1_amount: Optional[Decimal] = None
    hand_loan: Optional[Decimal] = None
    hand_loan_remarks: Optional[str] = None
    broker_name: Optional[str] = None
    dealer_name: Optional[str] = None
    documentation_charge: Optional[Decimal] = None
    broker_commission: Optional[Decimal] = None
    remarks: Optional[str] = None
    disbursement_voucher_id: Optional[UUID] = None
    fee_tax_invoice_id: Optional[UUID] = None

# ==============================================================================
# TABLE: public.delivery_checklist (Source: AutoFinex_final_schema.sql:1824)
# ==============================================================================

class DeliveryChecklist(Base):
    """Post-approval vehicle handover verification checklist items per loan.
    """

    __tablename__ = "delivery_checklist"
    __table_args__ = (
        UniqueConstraint('loan_id', 'item', name='delivery_checklist_loan_id_item_key'),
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
        ForeignKey('public.loans.id', ondelete='CASCADE', name='fk_checklist_loan'),
        nullable=False,
    )
    item: Mapped[ChecklistItemEnum] = mapped_column(
        SAEnum(ChecklistItemEnum, name='checklist_item_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    is_completed: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    completed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    notes: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )

    loan: Mapped["Loan"] = relationship(back_populates="delivery_checklist_items")

class DeliveryChecklistBase(BaseModel):
    """Shared user-editable domain schema for `public.delivery_checklist`."""

    loan_id: UUID
    item: ChecklistItemEnum
    is_completed: bool = Field(default=False)
    completed_at: Optional[datetime] = None
    notes: Optional[str] = Field(default=None, max_length=255)

class DeliveryChecklistCreate(DeliveryChecklistBase):
    """Create request payload for `public.delivery_checklist` (excludes DB-generated/server-owned fields)."""

    pass

class DeliveryChecklistUpdate(BaseModel):
    """Partial PATCH request payload for `public.delivery_checklist`."""

    loan_id: Optional[UUID] = None
    item: Optional[ChecklistItemEnum] = None
    is_completed: Optional[bool] = None
    completed_at: Optional[datetime] = None
    notes: Optional[str] = Field(default=None, max_length=255)

class DeliveryChecklistResponse(BaseModel):
    """API response DTO for `public.delivery_checklist`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    loan_id: UUID
    item: ChecklistItemEnum
    is_completed: bool
    completed_at: Optional[datetime] = None
    notes: Optional[str] = None

# ==============================================================================
# TABLE: public.documents (Source: AutoFinex_final_schema.sql:1836)
# ==============================================================================

class Document(Base):
    """Physical vehicle/loan document custody status (RC, insurance, NOC, duplicate key).
    """

    __tablename__ = "documents"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    customer_account_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customer_accounts.id', ondelete='CASCADE', name='fk_doc_account'),
        nullable=True,
    )
    loan_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='CASCADE', name='fk_doc_loan'),
        nullable=True,
    )
    doc_type: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )
    status: Mapped[DocStatusEnum] = mapped_column(
        SAEnum(DocStatusEnum, name='doc_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'not_issued'::doc_status_enum"),
    )
    file_url: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    issued_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

class DocumentBase(BaseModel):
    """Shared user-editable domain schema for `public.documents`."""

    doc_type: str = Field(..., max_length=100)
    customer_account_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    status: DocStatusEnum = Field(default=DocStatusEnum('not_issued'))
    file_url: Optional[str] = Field(default=None, max_length=500)
    issued_at: Optional[datetime] = None

class DocumentCreate(DocumentBase):
    """Create request payload for `public.documents` (excludes DB-generated/server-owned fields)."""

    pass

class DocumentUpdate(BaseModel):
    """Partial PATCH request payload for `public.documents`."""

    customer_account_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    doc_type: Optional[str] = Field(default=None, max_length=100)
    status: Optional[DocStatusEnum] = None
    file_url: Optional[str] = Field(default=None, max_length=500)
    issued_at: Optional[datetime] = None

class DocumentResponse(BaseModel):
    """API response DTO for `public.documents`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    doc_type: str
    status: DocStatusEnum
    created_at: datetime
    customer_account_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    file_url: Optional[str] = None
    issued_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.loan_cancellations (Source: AutoFinex_final_schema.sql:1958)
# ==============================================================================

class LoanCancellation(Base):
    """Customer/finance loan application or active loan cancellation & refund tracking.
    """

    __tablename__ = "loan_cancellations"
    __table_args__ = (
        CheckConstraint('((loan_application_id IS NOT NULL) OR (loan_id IS NOT NULL))', name='chk_cancel_target'),
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    loan_application_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loan_applications.id', ondelete='CASCADE', name='fk_cancel_loanapp'),
        nullable=True,
    )
    loan_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='CASCADE', name='fk_cancel_loan'),
        nullable=True,
    )
    reason: Mapped[CancellationReasonEnum] = mapped_column(
        SAEnum(CancellationReasonEnum, name='cancellation_reason_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    additional_details: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    status: Mapped[CancellationStatusEnum] = mapped_column(
        SAEnum(CancellationStatusEnum, name='cancellation_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'requested'::cancellation_status_enum"),
    )
    reservation_fee_refund: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
        server_default=text('0'),
    )
    cancellation_fee: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False,
        server_default=text('0'),
    )
    refund_method: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    requested_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )
    processed_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=False),
        nullable=True,
    )

    loan_application: Mapped[Optional["LoanApplication"]] = relationship(back_populates="cancellations")
    loan: Mapped[Optional["Loan"]] = relationship(back_populates="cancellations")

class LoanCancellationBase(BaseModel):
    """Shared user-editable domain schema for `public.loan_cancellations`."""

    reason: CancellationReasonEnum
    reservation_fee_refund: Decimal
    cancellation_fee: Decimal
    loan_application_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    additional_details: Optional[str] = None
    status: CancellationStatusEnum = Field(default=CancellationStatusEnum('requested'))
    refund_method: Optional[str] = Field(default=None, max_length=50)
    requested_at: Optional[datetime] = None
    processed_at: Optional[datetime] = None

class LoanCancellationCreate(LoanCancellationBase):
    """Create request payload for `public.loan_cancellations` (excludes DB-generated/server-owned fields)."""

    pass

class LoanCancellationUpdate(BaseModel):
    """Partial PATCH request payload for `public.loan_cancellations`."""

    loan_application_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    reason: Optional[CancellationReasonEnum] = None
    additional_details: Optional[str] = None
    status: Optional[CancellationStatusEnum] = None
    reservation_fee_refund: Optional[Decimal] = None
    cancellation_fee: Optional[Decimal] = None
    refund_method: Optional[str] = Field(default=None, max_length=50)
    requested_at: Optional[datetime] = None
    processed_at: Optional[datetime] = None

class LoanCancellationResponse(BaseModel):
    """API response DTO for `public.loan_cancellations`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    reason: CancellationReasonEnum
    status: CancellationStatusEnum
    reservation_fee_refund: Decimal
    cancellation_fee: Decimal
    requested_at: datetime
    loan_application_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    additional_details: Optional[str] = None
    refund_method: Optional[str] = None
    processed_at: Optional[datetime] = None

# ==============================================================================
# TABLE: public.promise_to_pay (Source: AutoFinex_final_schema.sql:2131)
# ==============================================================================

class PromiseToPay(Base):
    """Borrower EMI repayment commitments (tracked across app, field agents, and Voice AI).
    """

    __tablename__ = "promise_to_pay"
    __table_args__ = (
        CheckConstraint('(promised_amount > (0)::numeric)', name='promise_to_pay_promised_amount_check'),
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
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_ptp_finance'),
        nullable=False,
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='CASCADE', name='fk_ptp_customer'),
        nullable=False,
    )
    loan_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='SET NULL', name='fk_ptp_loan'),
        nullable=True,
    )
    user_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_ptp_agent'),
        nullable=True,
    )
    promised_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
    )
    promised_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    ptp_status: Mapped[PtpStatusEnum] = mapped_column(
        SAEnum(PtpStatusEnum, name='ptp_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'pending'::ptp_status_enum"),
    )
    broken_count: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
        server_default=text('0'),
    )
    reason: Mapped[Optional[str]] = mapped_column(
        String(255),
        nullable=True,
    )
    note: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    is_superseded: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    last_follow_up_date: Mapped[Optional[datetime]] = mapped_column(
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
    call_log_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.ai_telecalling_call_logs.id', ondelete='SET NULL', name='promise_to_pay_call_log_id_fkey'),
        nullable=True,
    )
    promised_time_text: Mapped[Optional[str]] = mapped_column(
        String(80),
        nullable=True,
    )
    is_partial_payment: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        server_default=text('false'),
    )
    baseline_paid_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    verified_paid_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    verified_payment_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.payments.id', ondelete='SET NULL', name='promise_to_pay_verified_payment_id_fkey'),
        nullable=True,
    )
    verified_at: Mapped[Optional[datetime]] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )
    policy_version: Mapped[Optional[int]] = mapped_column(
        Integer,
        nullable=True,
    )
    idempotency_key: Mapped[Optional[str]] = mapped_column(
        String(120),
        nullable=True,
    )

    loan: Mapped[Optional["Loan"]] = relationship(back_populates="promises_to_pay")
    follow_ups: Mapped[list["PtpFollowUp"]] = relationship(back_populates="ptp", cascade="all, delete-orphan")

class PromiseToPayBase(BaseModel):
    """Shared user-editable domain schema for `public.promise_to_pay`."""

    finance_id: UUID
    customer_id: UUID
    promised_amount: Decimal
    promised_date: date
    loan_id: Optional[UUID] = None
    user_id: Optional[UUID] = None
    ptp_status: PtpStatusEnum = Field(default=PtpStatusEnum('pending'))
    reason: Optional[str] = Field(default=None, max_length=255)
    note: Optional[str] = None
    is_superseded: bool = Field(default=False)
    last_follow_up_date: Optional[datetime] = None
    call_log_id: Optional[UUID] = None
    promised_time_text: Optional[str] = Field(default=None, max_length=80)
    is_partial_payment: bool = Field(default=False)
    baseline_paid_amount: Decimal = Field(default=Decimal('0.00'))
    policy_version: Optional[int] = None
    idempotency_key: Optional[str] = Field(default=None, max_length=120)

class PromiseToPayCreate(PromiseToPayBase):
    """Create request payload for `public.promise_to_pay` (excludes DB-generated/server-owned fields)."""

    pass

class PromiseToPayUpdate(BaseModel):
    """Partial PATCH request payload for `public.promise_to_pay`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    user_id: Optional[UUID] = None
    promised_amount: Optional[Decimal] = None
    promised_date: Optional[date] = None
    ptp_status: Optional[PtpStatusEnum] = None
    reason: Optional[str] = Field(default=None, max_length=255)
    note: Optional[str] = None
    is_superseded: Optional[bool] = None
    last_follow_up_date: Optional[datetime] = None
    call_log_id: Optional[UUID] = None
    promised_time_text: Optional[str] = Field(default=None, max_length=80)
    is_partial_payment: Optional[bool] = None
    baseline_paid_amount: Optional[Decimal] = None
    policy_version: Optional[int] = None
    idempotency_key: Optional[str] = Field(default=None, max_length=120)

class PromiseToPayResponse(BaseModel):
    """API response DTO for `public.promise_to_pay`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    customer_id: UUID
    promised_amount: Decimal
    promised_date: date
    ptp_status: PtpStatusEnum
    broken_count: int
    is_superseded: bool
    created_at: datetime
    updated_at: datetime
    is_partial_payment: bool
    baseline_paid_amount: Decimal
    verified_paid_amount: Decimal
    loan_id: Optional[UUID] = None
    user_id: Optional[UUID] = None
    reason: Optional[str] = None
    note: Optional[str] = None
    last_follow_up_date: Optional[datetime] = None
    call_log_id: Optional[UUID] = None
    promised_time_text: Optional[str] = None
    verified_payment_id: Optional[UUID] = None
    verified_at: Optional[datetime] = None
    policy_version: Optional[int] = None
    idempotency_key: Optional[str] = None

# ==============================================================================
# TABLE: public.ptp_follow_ups (Source: AutoFinex_final_schema.sql:2183)
# ==============================================================================

class PtpFollowUp(Base):
    """Follow-up call/visit log entries tied to a Promise-to-Pay commitment.
    """

    __tablename__ = "ptp_follow_ups"
    __table_args__ = (
        {"schema": "public"},
    )

    id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        primary_key=True,
        nullable=False,
        server_default=text('uuidv7()'),
    )
    ptp_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.promise_to_pay.id', ondelete='CASCADE', name='fk_pfu_ptp'),
        nullable=False,
    )
    user_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='CASCADE', name='fk_pfu_user'),
        nullable=False,
    )
    call_status: Mapped[PtpCallStatusEnum] = mapped_column(
        SAEnum(PtpCallStatusEnum, name='ptp_call_status_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
    )
    notes: Mapped[str] = mapped_column(
        Text,
        nullable=False,
    )
    next_follow_up_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=False),
        nullable=False,
        server_default=text('CURRENT_TIMESTAMP'),
    )

    ptp: Mapped["PromiseToPay"] = relationship(back_populates="follow_ups")

class PtpFollowUpBase(BaseModel):
    """Shared user-editable domain schema for `public.ptp_follow_ups`."""

    ptp_id: UUID
    user_id: UUID
    call_status: PtpCallStatusEnum
    notes: str
    next_follow_up_date: Optional[date] = None

class PtpFollowUpCreate(PtpFollowUpBase):
    """Create request payload for `public.ptp_follow_ups` (excludes DB-generated/server-owned fields)."""

    pass

class PtpFollowUpUpdate(BaseModel):
    """Partial PATCH request payload for `public.ptp_follow_ups`."""

    ptp_id: Optional[UUID] = None
    user_id: Optional[UUID] = None
    call_status: Optional[PtpCallStatusEnum] = None
    notes: Optional[str] = None
    next_follow_up_date: Optional[date] = None

class PtpFollowUpResponse(BaseModel):
    """API response DTO for `public.ptp_follow_ups`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    ptp_id: UUID
    user_id: UUID
    call_status: PtpCallStatusEnum
    notes: str
    created_at: datetime
    next_follow_up_date: Optional[date] = None

# ==============================================================================
# TABLE: public.binding_loan_ledgers (Source: AutoFinex_final_schema.sql:1547)
# ==============================================================================

class BindingLoanLedger(Base):
    """Non-EMI / Monthly-Interest (MI) binding loan ledger contracts.
    """

    __tablename__ = "binding_loan_ledgers"
    __table_args__ = (
        UniqueConstraint('finance_id', 'loan_no', name='uq_binding_loan_ledgers_finance_no'),
        CheckConstraint('((loan_no > 0) AND (principal_amount > (0)::numeric) AND (annual_interest_rate >= (0)::numeric) AND (monthly_interest_rate >= (0)::numeric) AND (agreed_monthly_interest >= (0)::numeric) AND (documentation_charge >= (0)::numeric) AND (broker_commission >= (0)::numeric))', name='chk_binding_loans_amounts'),
        CheckConstraint("((status)::text = ANY ((ARRAY['active'::character varying, 'closed'::character varying, 'seized'::character varying, 'cancelled'::character varying])::text[]))", name='chk_binding_loans_status'),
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
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_binding_loans_finance'),
        nullable=False,
    )
    loan_no: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    customer_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='SET NULL', name='fk_binding_loans_customer'),
        nullable=True,
    )
    party_name: Mapped[str] = mapped_column(
        String(150),
        nullable=False,
    )
    father_name: Mapped[Optional[str]] = mapped_column(
        String(150),
        nullable=True,
    )
    phone_no: Mapped[Optional[str]] = mapped_column(
        String(20),
        nullable=True,
    )
    govt_id_number: Mapped[Optional[str]] = mapped_column(
        String(50),
        nullable=True,
    )
    address_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.addresses.id', ondelete='SET NULL', name='fk_binding_loans_address'),
        nullable=True,
    )
    bank_account_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.bank_accounts.id', ondelete='SET NULL', name='fk_binding_loans_bank_account'),
        nullable=True,
    )
    principal_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
    )
    annual_interest_rate: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    monthly_interest_rate: Mapped[Decimal] = mapped_column(
        Numeric(5, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    agreed_monthly_interest: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    loan_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    payment_mode: Mapped[PayModeEnum] = mapped_column(
        SAEnum(PayModeEnum, name='pay_mode_enum', values_callable=lambda obj: [e.value for e in obj], create_type=False),
        nullable=False,
        server_default=text("'cash'::pay_mode_enum"),
    )
    payment_ledger_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.acc_ledgers.id', ondelete='SET NULL', name='fk_binding_loans_pay_ledger'),
        nullable=True,
    )
    documentation_charge: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    broker_commission: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    broker_name: Mapped[Optional[str]] = mapped_column(
        String(100),
        nullable=True,
    )
    pro_note_file_path: Mapped[Optional[str]] = mapped_column(
        String(500),
        nullable=True,
    )
    party_ledger_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.acc_ledgers.id', ondelete='SET NULL', name='fk_binding_loans_party_ledger'),
        nullable=True,
    )
    voucher_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.acc_vouchers.id', ondelete='SET NULL', name='fk_binding_loans_voucher'),
        nullable=True,
    )
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default=text("'active'::character varying"),
    )
    created_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_binding_loans_created_by'),
        nullable=True,
    )
    updated_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_binding_loans_updated_by'),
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

class BindingLoanLedgerBase(BaseModel):
    """Shared user-editable domain schema for `public.binding_loan_ledgers`."""

    finance_id: UUID
    party_name: str = Field(..., max_length=150)
    principal_amount: Decimal
    loan_date: date
    customer_id: Optional[UUID] = None
    father_name: Optional[str] = Field(default=None, max_length=150)
    phone_no: Optional[str] = Field(default=None, max_length=20)
    govt_id_number: Optional[str] = Field(default=None, max_length=50)
    address_id: Optional[UUID] = None
    bank_account_id: Optional[UUID] = None
    annual_interest_rate: Decimal = Field(default=Decimal('0.00'))
    monthly_interest_rate: Decimal = Field(default=Decimal('0.00'))
    agreed_monthly_interest: Decimal = Field(default=Decimal('0.00'))
    payment_mode: PayModeEnum = Field(default=PayModeEnum('cash'))
    payment_ledger_id: Optional[UUID] = None
    documentation_charge: Decimal = Field(default=Decimal('0.00'))
    broker_commission: Decimal = Field(default=Decimal('0.00'))
    broker_name: Optional[str] = Field(default=None, max_length=100)
    pro_note_file_path: Optional[str] = Field(default=None, max_length=500)
    party_ledger_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    status: str = Field(default='active', max_length=20)
    created_by: Optional[UUID] = None
    updated_by: Optional[UUID] = None

class BindingLoanLedgerCreate(BindingLoanLedgerBase):
    """Create request payload for `public.binding_loan_ledgers` (excludes DB-generated/server-owned fields)."""

    pass

class BindingLoanLedgerUpdate(BaseModel):
    """Partial PATCH request payload for `public.binding_loan_ledgers`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    party_name: Optional[str] = Field(default=None, max_length=150)
    father_name: Optional[str] = Field(default=None, max_length=150)
    phone_no: Optional[str] = Field(default=None, max_length=20)
    govt_id_number: Optional[str] = Field(default=None, max_length=50)
    address_id: Optional[UUID] = None
    bank_account_id: Optional[UUID] = None
    principal_amount: Optional[Decimal] = None
    annual_interest_rate: Optional[Decimal] = None
    monthly_interest_rate: Optional[Decimal] = None
    agreed_monthly_interest: Optional[Decimal] = None
    loan_date: Optional[date] = None
    payment_mode: Optional[PayModeEnum] = None
    payment_ledger_id: Optional[UUID] = None
    documentation_charge: Optional[Decimal] = None
    broker_commission: Optional[Decimal] = None
    broker_name: Optional[str] = Field(default=None, max_length=100)
    pro_note_file_path: Optional[str] = Field(default=None, max_length=500)
    party_ledger_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    status: Optional[str] = Field(default=None, max_length=20)
    created_by: Optional[UUID] = None
    updated_by: Optional[UUID] = None

class BindingLoanLedgerResponse(BaseModel):
    """API response DTO for `public.binding_loan_ledgers`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    loan_no: int
    party_name: str
    principal_amount: Decimal
    annual_interest_rate: Decimal
    monthly_interest_rate: Decimal
    agreed_monthly_interest: Decimal
    loan_date: date
    payment_mode: PayModeEnum
    documentation_charge: Decimal
    broker_commission: Decimal
    status: str
    created_at: datetime
    updated_at: datetime
    customer_id: Optional[UUID] = None
    father_name: Optional[str] = None
    phone_no: Optional[str] = None
    govt_id_number: Optional[str] = None
    address_id: Optional[UUID] = None
    bank_account_id: Optional[UUID] = None
    payment_ledger_id: Optional[UUID] = None
    broker_name: Optional[str] = None
    pro_note_file_path: Optional[str] = None
    party_ledger_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    created_by: Optional[UUID] = None
    updated_by: Optional[UUID] = None

# ==============================================================================
# TABLE: public.bad_debt_records (Source: AutoFinex_final_schema.sql:1792)
# ==============================================================================

class BadDebtRecord(Base):
    """Write-off and NPA recovery ledger records for defaulted loans.
    """

    __tablename__ = "bad_debt_records"
    __table_args__ = (
        CheckConstraint('((frozen_principal_amount >= (0)::numeric) AND (write_off_amount > (0)::numeric))', name='chk_bad_debt_amounts'),
        CheckConstraint('(recovered_amount >= (0)::numeric)', name='chk_bad_debt_recovered_amount'),
        CheckConstraint('((recovered_date IS NULL) OR (recovered_date >= entry_date))', name='chk_bad_debt_recovered_date'),
        CheckConstraint("((status)::text = ANY ((ARRAY['legal'::character varying, 'police_case'::character varying, 'write_off'::character varying, 'recovered'::character varying, 'cancelled'::character varying])::text[]))", name='chk_bad_debt_status'),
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
        ForeignKey('public.finance_detail.id', ondelete='CASCADE', name='fk_bad_debt_finance'),
        nullable=False,
    )
    customer_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.customers.id', ondelete='RESTRICT', name='fk_bad_debt_customer'),
        nullable=False,
    )
    loan_id: Mapped[UUID] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.loans.id', ondelete='RESTRICT', name='fk_bad_debt_loan'),
        nullable=False,
    )
    entry_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
    )
    frozen_principal_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    write_off_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
    )
    recovered_date: Mapped[Optional[date]] = mapped_column(
        Date,
        nullable=True,
    )
    recovered_amount: Mapped[Decimal] = mapped_column(
        Numeric(15, 2),
        nullable=False,
        server_default=text('0.00'),
    )
    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        server_default=text("'write_off'::character varying"),
    )
    remark: Mapped[Optional[str]] = mapped_column(
        Text,
        nullable=True,
    )
    credit_ledger_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.acc_ledgers.id', ondelete='SET NULL', name='fk_bad_debt_credit_ledger'),
        nullable=True,
    )
    voucher_id: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.acc_vouchers.id', ondelete='SET NULL', name='fk_bad_debt_voucher'),
        nullable=True,
    )
    approved_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_bad_debt_approved_by'),
        nullable=True,
    )
    created_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_bad_debt_created_by'),
        nullable=True,
    )
    updated_by: Mapped[Optional[UUID]] = mapped_column(
        PG_UUID(as_uuid=True),
        ForeignKey('public.users.id', ondelete='SET NULL', name='fk_bad_debt_updated_by'),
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

class BadDebtRecordBase(BaseModel):
    """Shared user-editable domain schema for `public.bad_debt_records`."""

    finance_id: UUID
    customer_id: UUID
    loan_id: UUID
    entry_date: date
    write_off_amount: Decimal
    frozen_principal_amount: Decimal = Field(default=Decimal('0.00'))
    recovered_date: Optional[date] = None
    recovered_amount: Decimal = Field(default=Decimal('0.00'))
    status: str = Field(default='write_off', max_length=20)
    remark: Optional[str] = None
    credit_ledger_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    approved_by: Optional[UUID] = None
    created_by: Optional[UUID] = None
    updated_by: Optional[UUID] = None

class BadDebtRecordCreate(BadDebtRecordBase):
    """Create request payload for `public.bad_debt_records` (excludes DB-generated/server-owned fields)."""

    pass

class BadDebtRecordUpdate(BaseModel):
    """Partial PATCH request payload for `public.bad_debt_records`."""

    finance_id: Optional[UUID] = None
    customer_id: Optional[UUID] = None
    loan_id: Optional[UUID] = None
    entry_date: Optional[date] = None
    frozen_principal_amount: Optional[Decimal] = None
    write_off_amount: Optional[Decimal] = None
    recovered_date: Optional[date] = None
    recovered_amount: Optional[Decimal] = None
    status: Optional[str] = Field(default=None, max_length=20)
    remark: Optional[str] = None
    credit_ledger_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    approved_by: Optional[UUID] = None
    created_by: Optional[UUID] = None
    updated_by: Optional[UUID] = None

class BadDebtRecordResponse(BaseModel):
    """API response DTO for `public.bad_debt_records`."""

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    customer_id: UUID
    loan_id: UUID
    entry_date: date
    frozen_principal_amount: Decimal
    write_off_amount: Decimal
    recovered_amount: Decimal
    status: str
    created_at: datetime
    updated_at: datetime
    recovered_date: Optional[date] = None
    remark: Optional[str] = None
    credit_ledger_id: Optional[UUID] = None
    voucher_id: Optional[UUID] = None
    approved_by: Optional[UUID] = None
    created_by: Optional[UUID] = None
    updated_by: Optional[UUID] = None

# ==============================================================================
# CUSTOMER APP WORKFLOW DTOs (Hosted Marketplace, 4-Step Loan Form, Ledger Summary)
# ==============================================================================


class HostedVehicleMarketplaceCard(BaseModel):
    """Public Flipkart/Amazon-style marketplace vehicle listing joining `vehicle_detail` + `vehicle_info`.

    STRICT VISIBILITY RULE: Backend queries MUST filter `vehicle_detail.status = 'hosted'`
    AND verify `finance_detail.is_active = 1` AND `has_feature(owner_id, 'customer_app')`.
    """

    model_config = ConfigDict(from_attributes=True)

    id: UUID
    finance_id: UUID
    vehicle_info_id: Optional[UUID] = None
    brand: Optional[str] = None
    model_name: Optional[str] = None
    make_year: Optional[int] = None
    variant: Optional[str] = None
    body_type: Optional[BodyTypeEnum] = None
    fuel_type: Optional[FuelTypeEnum] = None
    transmission: Optional[TransmissionEnum] = None
    mileage: Optional[str] = None
    vehicle_modal: Optional[str] = None
    color: Optional[str] = None
    trip_driven: Optional[int] = None
    num_owner: Optional[int] = None
    selling_price: Optional[Decimal] = None
    final_price: Decimal
    emi_from: Optional[Decimal] = None
    minimum_down_payment: Optional[Decimal] = None
    deal_type: DealTypeEnum
    status: VehicleStatusEnum = VehicleStatusEnum.HOSTED
    primary_media_url: Optional[str] = None
    assurance_badges: list[str] = Field(default_factory=list)


class LoanApplicationStep1Personal(BaseModel):
    """Step 1 — Personal & Income Details (maps 1:1 to `public.loan_applications` + photo in `kyc_documents`)."""

    cname: str = Field(..., max_length=100)
    relation_type: RelationTypeEnum = RelationTypeEnum.S_O
    relative_name: Optional[str] = Field(default=None, max_length=100)
    primary_mobile: str = Field(..., max_length=20)
    alter_native_num: Optional[str] = Field(default=None, max_length=15)
    date_of_birth: Optional[date] = None
    gender: Optional[str] = Field(default=None, max_length=10)
    aadhar_id: Optional[str] = Field(default=None, max_length=12, description="Optional per finance KYC config")
    other_govt_id_type: Optional[GovtIdTypeEnum] = None
    other_govt_id_number: Optional[str] = Field(default=None, max_length=50)
    photo_file_path: Optional[str] = Field(default=None, max_length=500, description="Saved in kyc_documents as document_type='customer_photo'")
    occupation_type: OccupationTypeEnum = OccupationTypeEnum.SALARIED
    occupation_name: Optional[str] = Field(default=None, max_length=50)
    occupation_other_type: Optional[str] = Field(default=None, max_length=50)
    monthly_income: Optional[Decimal] = Field(default=None, ge=Decimal("0"))
    work_office_phone: Optional[str] = Field(default=None, max_length=20)
    work_office_address: Optional[str] = None


class LoanApplicationStep2AddressLocation(BaseModel):
    """Step 2 — Full Address & Live GPS Location (creates a fresh tenant-isolated row in `public.addresses`)."""

    house_no: Optional[str] = Field(default=None, max_length=50)
    street: Optional[str] = Field(default=None, max_length=150)
    street_name: Optional[str] = Field(default=None, max_length=150)
    village: Optional[str] = Field(default=None, max_length=100)
    land_mark: Optional[str] = Field(default=None, max_length=150)
    address: Optional[str] = None
    city: Optional[str] = Field(default=None, max_length=100)
    district: Optional[str] = Field(default=None, max_length=100)
    state: Optional[str] = Field(default=None, max_length=100)
    pincode: Optional[str] = Field(default=None, max_length=10)
    latitude: Decimal = Field(..., ge=Decimal("-90"), le=Decimal("90"))
    longitude: Decimal = Field(..., ge=Decimal("-180"), le=Decimal("180"))


class LoanApplicationStep3VehicleLoan(BaseModel):
    """Step 3 — Selected Hosted Vehicle & Loan Request Details."""

    finance_id: UUID
    vehicle_detail_id: UUID
    outstanding_amount: Decimal = Field(..., gt=Decimal("0"), description="Requested loan amount")
    down_payment: Optional[Decimal] = Field(default=None, ge=Decimal("0"))
    tenure_months: int = Field(..., gt=0, le=120)
    due_month: Optional[int] = Field(default=None, ge=1, le=31, description="Preferred monthly due day (1..31)")


class LoanApplicationStep4PaymentVerification(BaseModel):
    """Step 4 — Initial Payment, Terms & Conditions, Digital Signature & OTP Verification."""

    pre_booking_amount: Optional[Decimal] = Field(default=None, ge=Decimal("0"))
    payment_id: Optional[UUID] = Field(default=None, description="Optional mobile_down_payment.id reference")
    terms_type: TermsTypeEnum = TermsTypeEnum.PRE_BOOKING
    terms_version: str = Field(..., max_length=20)
    accepted: bool = True
    signature_file_path: str = Field(..., max_length=500, description="Saved in kyc_documents with document_type='signature'")
    otp_code: str = Field(..., min_length=4, max_length=8)
    device_info: Optional[str] = Field(default=None, max_length=150)


class LoanApplicationAcceptAndConvertRequest(BaseModel):
    """Desktop -> Mobile Zero Re-Entry Approval & Conversion Payload.

    STRICT CONVERSION RULE: Conversion into `customers` + `loans` (via `fn_allocate_next_hplno`)
    is permitted ONLY after Finance Company approves AND customer T&C + OTP confirmation is verified.
    """

    loan_application_id: UUID
    approved_amount: Decimal = Field(..., gt=Decimal("0"))
    interest_rate: Decimal = Field(..., ge=Decimal("0"))
    tenure_months: int = Field(..., gt=0, le=120)
    monthly_due_amount: Decimal = Field(..., gt=Decimal("0"))
    hp_date: date
    first_due_date: date
    manual_hplno: Optional[int] = Field(default=None, ge=1)


class LoanLedgerSummaryResponse(BaseModel):
    """Exact 26-column output mapping for `public.fn_calculate_loan_ledger_summary(...)`."""

    finance_id: UUID
    customer_id: UUID
    loan_id: UUID
    hplno: int
    loan_status: LoanStatusEnum
    anchor_date: Optional[date] = None
    installment_amount: Decimal
    total_installments: int
    total_contractual_due: Decimal
    valid_emi_paid: Decimal
    total_penalty_paid: Decimal
    total_amount_paid: Decimal
    matured_installments: int
    installments_covered: int
    partial_shortfall_amount: Decimal
    pending_emi_count: int
    current_overdue_emi_amount: Decimal
    remaining_scheduled_emi_amount: Decimal
    outstanding_principal: Decimal
    outstanding_interest: Decimal
    outstanding_penalty_amount: Decimal
    total_outstanding_loan_balance: Decimal
    remaining_amount_payable: Decimal
    earliest_unpaid_due_date: Optional[date] = None
    next_emi_due_date: Optional[date] = None
    days_overdue: int


__all__ = [
    'VehicleInfo',
    'VehicleInfoBase',
    'VehicleInfoCreate',
    'VehicleInfoUpdate',
    'VehicleInfoResponse',
    'VehicleDetail',
    'VehicleDetailBase',
    'VehicleDetailCreate',
    'VehicleDetailUpdate',
    'VehicleDetailResponse',
    'VehicleMedia',
    'VehicleMediaBase',
    'VehicleMediaCreate',
    'VehicleMediaUpdate',
    'VehicleMediaResponse',
    'VehicleAssured',
    'VehicleAssuredBase',
    'VehicleAssuredCreate',
    'VehicleAssuredUpdate',
    'VehicleAssuredResponse',
    'LoanApplication',
    'LoanApplicationBase',
    'LoanApplicationCreate',
    'LoanApplicationUpdate',
    'LoanApplicationResponse',
    'LoanApplicationStageHistory',
    'LoanApplicationStageHistoryBase',
    'LoanApplicationStageHistoryCreate',
    'LoanApplicationStageHistoryUpdate',
    'LoanApplicationStageHistoryResponse',
    'LoanTermsAgreement',
    'LoanTermsAgreementBase',
    'LoanTermsAgreementCreate',
    'LoanTermsAgreementUpdate',
    'LoanTermsAgreementResponse',
    'Loan',
    'LoanBase',
    'LoanCreate',
    'LoanUpdate',
    'LoanResponse',
    'DeliveryChecklist',
    'DeliveryChecklistBase',
    'DeliveryChecklistCreate',
    'DeliveryChecklistUpdate',
    'DeliveryChecklistResponse',
    'Document',
    'DocumentBase',
    'DocumentCreate',
    'DocumentUpdate',
    'DocumentResponse',
    'LoanCancellation',
    'LoanCancellationBase',
    'LoanCancellationCreate',
    'LoanCancellationUpdate',
    'LoanCancellationResponse',
    'PromiseToPay',
    'PromiseToPayBase',
    'PromiseToPayCreate',
    'PromiseToPayUpdate',
    'PromiseToPayResponse',
    'PtpFollowUp',
    'PtpFollowUpBase',
    'PtpFollowUpCreate',
    'PtpFollowUpUpdate',
    'PtpFollowUpResponse',
    'BindingLoanLedger',
    'BindingLoanLedgerBase',
    'BindingLoanLedgerCreate',
    'BindingLoanLedgerUpdate',
    'BindingLoanLedgerResponse',
    'BadDebtRecord',
    'BadDebtRecordBase',
    'BadDebtRecordCreate',
    'BadDebtRecordUpdate',
    'BadDebtRecordResponse',
    'HostedVehicleMarketplaceCard',
    'LoanApplicationStep1Personal',
    'LoanApplicationStep2AddressLocation',
    'LoanApplicationStep3VehicleLoan',
    'LoanApplicationStep4PaymentVerification',
    'LoanApplicationAcceptAndConvertRequest',
    'LoanLedgerSummaryResponse',
]
