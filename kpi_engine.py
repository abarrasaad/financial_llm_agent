from financial_variables import FinancialData

class KPIEngine:
    def __init__(self, data: FinancialData):
        self.data = data

    # --- KPI Calculations ---

    def total_startup_cost(self):
        return (self.data.equipment_cost + self.data.legal_registration_cost +
                self.data.technology_cost + self.data.other_startup_costs)

    def total_funding(self):
        return self.data.own_capital + self.data.loan_amount + self.data.investor_funding

    def monthly_revenue(self):
        return self.data.price_per_unit * self.data.units_sold_per_month

    def monthly_costs(self):
        return (self.data.fixed_costs_monthly + self.data.salaries_monthly +
                self.data.rent_monthly + self.data.marketing_budget_monthly +
                (self.data.variable_cost_per_unit * self.data.units_sold_per_month))

    def gross_profit_margin(self):
        revenue = self.monthly_revenue()
        if revenue == 0:
            return None
        cogs = self.data.variable_cost_per_unit * self.data.units_sold_per_month
        return ((revenue - cogs) / revenue) * 100

    def net_profit_margin(self):
        revenue = self.data.projected_revenue_year1
        if revenue == 0:
            return None
        return (self.data.projected_revenue_year1 - self.monthly_costs() * 12) / revenue * 100

    def burn_rate(self):
        if self.data.months == 0:
            return None
        return self.data.projected_cash_outflow / self.data.months

    def runway_months(self):
        burn = self.burn_rate()
        if burn is None or burn == 0:
            return None
        return self.data.cash_reserves / burn

    def break_even_units(self):
        contribution_margin = self.data.price_per_unit - self.data.variable_cost_per_unit
        if contribution_margin == 0:
            return None
        fixed = (self.data.fixed_costs_monthly + self.data.salaries_monthly +
                 self.data.rent_monthly + self.data.marketing_budget_monthly)
        return fixed / contribution_margin

    def break_even_revenue(self):
        units = self.break_even_units()
        if units is None:
            return None
        return units * self.data.price_per_unit

    def roi(self):
        cost = self.total_startup_cost()
        if cost == 0:
            return None
        gain = self.data.projected_revenue_year1 - self.monthly_costs() * 12
        return (gain / cost) * 100

    def ltv_cac_ratio(self):
        if self.data.customer_acquisition_cost == 0:
            return None
        return self.data.lifetime_value / self.data.customer_acquisition_cost

    def market_penetration_rate(self):
        if self.data.total_market_size == 0:
            return None
        return (self.data.target_segment_size / self.data.total_market_size) * 100

    def debt_to_equity(self):
        if self.data.total_equity == 0:
            return None
        return self.data.total_debt / self.data.total_equity

    def cash_flow(self):
        return self.data.projected_cash_inflow - self.data.projected_cash_outflow

    # --- Status Interpretations ---

    def _get_status(self, value, thresholds):
        if value is None:
            return "N/A"
        for limit, label in thresholds:
            if value < limit:
                return label
        return thresholds[-1][1]

    def gross_profit_margin_status(self):
        return self._get_status(self.gross_profit_margin(), [
            (20, "faible"), (40, "correct"), (float('inf'), "très bon")
        ])

    def net_profit_margin_status(self):
        return self._get_status(self.net_profit_margin(), [
            (0, "pertes"), (5, "faible"), (15, "bon"), (float('inf'), "très bon")
        ])

    def burn_rate_status(self):
        return self._get_status(self.burn_rate(), [
            (10000, "faible consommation"), (50000, "normal startup"),
            (200000, "élevé"), (float('inf'), "très risqué")
        ])

    def runway_status(self):
        return self._get_status(self.runway_months(), [
            (3, "critique"), (6, "risqué"), (12, "acceptable"), (float('inf'), "solide")
        ])

    def roi_status(self):
        return self._get_status(self.roi(), [
            (0, "perte"), (10, "faible"), (20, "bon"), (50, "très bon"), (float('inf'), "excellent")
        ])

    def ltv_cac_ratio_status(self):
        return self._get_status(self.ltv_cac_ratio(), [
            (1, "non viable"), (3, "acceptable"), (5, "bon"), (float('inf'), "excellent")
        ])

    def debt_to_equity_status(self):
        return self._get_status(self.debt_to_equity(), [
            (0.5, "très faible dette"), (1, "sain"), (2, "acceptable"), (float('inf'), "dette élevée")
        ])

    def cash_flow_status(self):
        return self._get_status(self.cash_flow(), [
            (0, "négatif"), (20000, "faible"), (100000, "stable"), (float('inf'), "très bon")
        ])

    # --- Helpers ---

    def get_all_kpis(self):
        return {
            "total_startup_cost": self.total_startup_cost(),
            "total_funding": self.total_funding(),
            "monthly_revenue": self.monthly_revenue(),
            "monthly_costs": self.monthly_costs(),
            "gross_profit_margin": self.gross_profit_margin(),
            "net_profit_margin": self.net_profit_margin(),
            "burn_rate": self.burn_rate(),
            "runway_months": self.runway_months(),
            "break_even_units": self.break_even_units(),
            "break_even_revenue": self.break_even_revenue(),
            "roi": self.roi(),
            "ltv_cac_ratio": self.ltv_cac_ratio(),
            "market_penetration_rate": self.market_penetration_rate(),
            "debt_to_equity": self.debt_to_equity(),
            "cash_flow": self.cash_flow(),
        }

    def get_all_statuses(self):
        return {
            "gross_profit_margin": self.gross_profit_margin_status(),
            "net_profit_margin": self.net_profit_margin_status(),
            "burn_rate": self.burn_rate_status(),
            "runway": self.runway_status(),
            "roi": self.roi_status(),
            "ltv_cac_ratio": self.ltv_cac_ratio_status(),
            "debt_to_equity": self.debt_to_equity_status(),
            "cash_flow": self.cash_flow_status(),
        }