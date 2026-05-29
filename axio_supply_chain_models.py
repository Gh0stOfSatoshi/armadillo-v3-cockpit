from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime

class SupplierProfile(BaseModel):
    supplier_id: str = Field(..., description="Unique alphanumeric hash generated from corporate registration credentials and origin indexes.")
    company_name: str = Field(..., description="Official corporate entity name matching trade repository filings.")
    country_of_origin: str = Field(..., description="Geographic processing base matching manufacturing output centers.")
    verification_status: str = Field(..., description="Trade layer evaluation index: 'Verified Gold', 'Trade Assurance', or 'Audited On-Site'.")
    historical_fulfillment_rate: float = Field(..., description="Floating percentage metric tracking historic timeline deliveries [0.00 to 1.00].")
    
class MaterialListing(BaseModel):
    listing_url: str = Field(..., description="Direct target string source indicator tracking back to vendor catalog registries.")
    material_category: str = Field(..., description="Restricted categorization lookup: Must match exactly 'Polycarbonate_Pellets' or 'Technical_Elastomer'.")
    grade: str = Field(..., description="Technical composition index: e.g., 'Injection Molding Impact Grade' or 'EPU-Carbon Digital Light Synthesis Compatible'.")
    price_per_kg_usd: float = Field(..., description="Normalized dollar rate adjusted to standard base pricing values per metric kilogram unit.")
    min_order_quantity_kg: int = Field(..., description="Minimum operational intake constraint mandatory for supply run initialization.")
    
    # ---------------------------------------------------------
    # OPERATIONAL COST DEFENSE LOGIC
    # ---------------------------------------------------------
    @validator('price_per_kg_usd')
    def enforce_cost_ceiling(cls, v, values):
        category = values.get('material_category')
        # Algorithmic gate hardwired to defend the absolute $44 target helmet COGS
        if category == 'Polycarbonate_Pellets' and v > 4.50:
            raise ValueError(f"Intake Violation: Raw Polycarbonate spot price (${v:.2f}/kg) exceeds standard structural allocation layer ceiling of $4.50/kg. Dropping asset trajectory.")
        if category == 'Technical_Elastomer' and v > 12.00:
            raise ValueError(f"Intake Violation: Core Metamaterial base price (${v:.2f}/kg) exceeds allocated auxetic lattice core budgeting of $12.00/kg. Dropping asset trajectory.")
        return v

class ArbitrageOpportunity(BaseModel):
    opportunity_id: str = Field(..., description="Standard unique composite ID string indexing specific material-supplier pairs.")
    timestamp: datetime = Field(default_factory=datetime.utcnow, description="Standard chronological event log indicating accurate ingestion metadata records.")
    supplier: SupplierProfile
    material: MaterialListing
    projected_unit_cogs_impact: float = Field(..., description="Algorithmic unit projection tracing raw material mass conversion rates directly back to per-helmet production cost layout values.")
    is_margin_compliant: bool = Field(..., description="Automated boolean state flag checking that unit cost metrics preserve the mandatory global 70%+ profit baseline grid layout parameters.")

    @validator('is_margin_compliant', always=True)
    def calculate_compliance(cls, v, values):
        # Hardware logic engine: standard conversion weights assert ~1.5kg Carapace volume and ~0.5kg Auxetic cell core composition matrices
        material_data = values.get('material')
        if not material_data:
            return False
        
        # Calculate unit weight margins
        if material_data.material_category == 'Polycarbonate_Pellets':
            raw_calc = material_data.price_per_kg_usd * 1.5
            return raw_calc <= 14.50  # Enforce outer shell ceiling limits
        elif material_data.material_category == 'Technical_Elastomer':
            raw_calc = material_data.price_per_kg_usd * 0.5
            return raw_calc <= 22.00  # Enforce core liner cell ceiling limits
        return False
