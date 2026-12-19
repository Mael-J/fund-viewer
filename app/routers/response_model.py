from pydantic import BaseModel, Field, ConfigDict


class FundValue(BaseModel):
    """Represents the value of a fund returned by Morningstar."""
    performanceID: str
    securityID: str
    isin: str | None = None
    exchange: str | None = None
    exchangeName: str | None = None
    ticker: str | None = None
    investmentType: str
    name: str
    shortName: str | None = None
    hasReport: bool
    isPrimaryListing: bool
    exchangeCountry: str | None = None
    fundServCodes: list[str] | None = None
    baseCurrency: str | None = None


class FundListItem(BaseModel):
    """Represents an item in the fund list returned by Morningstar."""
    type: str = Field(description="Type of result, e.g. security")
    score: float = Field(description="Morningstar relevance score")
    value: FundValue


class FundName(BaseModel):
    """Represents the name and identifiers of a fund returned by Morningstar."""
    fund_name: str
    fund_code: str
    fund_isin: str

class FundNAV(BaseModel):
    """Represents the NAV and total return of a fund on a specific date."""
    nav: float
    totalReturn: float
    date: str





class AllocationDetail(BaseModel):
    netAllocation: str | None = None
    shortAllocation: str | None = None
    longAllocation: str | None = None
    longAllocationIndex: str | None = None
    longAllocationCategory: str | None = None
    targetAllocation: str | None = None


class DualViewTotal(BaseModel):
    longVal: float
    shortVal: float
    netVal: float


class DualViewData(BaseModel):
    performanceId: str

    # Market values
    marketValueStockLong: str | None = None
    marketValueStockShort: str | None = None
    marketValueStockNet: str | None = None

    marketValueBondLong: str | None = None
    marketValueBondShort: str | None = None
    marketValueBondNet: str | None = None

    marketValueCashLong: str | None = None
    marketValueCashShort: str | None = None
    marketValueCashNet: str | None = None

    marketValueDerivativeLong: str | None = None
    marketValueDerivativeShort: str | None = None
    marketValueDerivativeNet: str | None = None

    marketValueFundLong: str | None = None
    marketValueFundShort: str | None = None
    marketValueFundNet: str | None = None

    marketValueOtherLong: str | None = None
    marketValueOtherShort: str | None = None
    marketValueOtherNet: str | None = None

    # Economic exposures
    economicExposureCurrencyLong: str | None = None
    economicExposureCurrencyShort: str | None = None
    economicExposureCurrencyNet: str | None = None

    economicExposureFixedIncomeLong: str | None = None
    economicExposureFixedIncomeShort: str | None = None
    economicExposureFixedIncomeNet: str | None = None

    economicExposureEquityLong: str | None = None
    economicExposureEquityShort: str | None = None
    economicExposureEquityNet: str | None = None

    economicExposureOtherLong: str | None = None
    economicExposureOtherShort: str | None = None
    economicExposureOtherNet: str | None = None

    # Dates
    marketValueAsOf: str | None = None
    economicExposureAsOf: str | None = None
    dualViewAsOf: str | None = None

    # Totals
    marketValueTotal: DualViewTotal | None = None
    economicExposureTotal: DualViewTotal | None = None


class FundAllocationMapResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    # General information
    assetType: str | None = None
    fundName: str | None = None
    categoryName: str | None = None
    indexName: str | None = None
    countryCode: str | None = None
    securityType: str | None = None

    # Portfolio dates
    portfolioDate: str | None = None
    portfolioDateCategory: str | None = None
    portfolioDateIndex: str | None = None
    portfolioDateGlobal: str | None = None
    portfolioDateCategoryGlobal: str | None = None
    portfolioDateIndexGlobal: str | None = None

    # Asset allocation
    allocationMap: dict[str, AllocationDetail] | None = None
    globalAllocationMap: dict[str, AllocationDetail] | None = None

    # Additional information
    japanAssetAllocation: dict | None = None
    targetDate: str | None = None
    hasRegionalAssetAlloc: bool | None = None

    # Dual view
    dualViewData: DualViewData | None = None

class FundAllocationWeightingResponse(BaseModel):

    model_config = ConfigDict(extra="allow")
    
    portfolioDate: str | None = None
    masterPortfolioId: str | None = None
    largeValue: str | None = None
    largeBlend: str | None = None
    largeGrowth: str | None = None
    middleValue: str | None = None
    middleBlend: str | None = None
    middleGrowth: str | None = None
    smallValue: str | None = None
    smallBlend: str | None = None
    smallGrowth: str | None = None

class FundAnalystRatingResponse(BaseModel):
    model_config = ConfigDict(extra="allow")

    rating: str | None = None
    medalistRating: str | None = None
    medalistRatingLabel: str | None = None
    shareClassCount: int | None = None
    percent: float | None = None
    noPremiumChinaFund: bool | None = None