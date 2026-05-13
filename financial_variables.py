from dataclasses import dataclass

@dataclass
class FinancialData:
    # Revenue Projections
    projected_revenue_year1: float
    projected_revenue_year2: float
    projected_revenue_year3: float
    price_per_unit: float
    units_sold_per_month: float

    # Cost Structure
    fixed_costs_monthly: float
    variable_cost_per_unit: float
    salaries_monthly: float
    rent_monthly: float
    marketing_budget_monthly: float

    # Initial Investment
    equipment_cost: float
    legal_registration_cost: float
    technology_cost: float
    other_startup_costs: float

    # Funding & Capital
    own_capital: float
    loan_amount: float
    investor_funding: float

    # Customer Economics
    customer_acquisition_cost: float
    lifetime_value: float
    churn_rate: float

    # Market
    total_market_size: float
    target_segment_size: float
    expected_market_share: float

    # Runway & Survival
    cash_reserves: float
    projected_cash_inflow: float
    projected_cash_outflow: float
    total_debt: float
    total_equity: float
    months: int