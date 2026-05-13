from financial_variables import FinancialData

class KPIEngine:
    def __init__(self, data: FinancialData):
        self.data = data

    def gross_profit_margin(self):
        if self.data.revenue_current == 0:
            return None
        return ((self.data.revenue_current - self.data.cost_of_goods_sold) /  self.data.revenue_current) * 100
    
    def net_profit_margin(self):
        if self.data.revenue_current == 0:
            return None
        return (self.data.net_profit / self.data.revenue_current) * 100

    def operation_profit_margin(self):
        if self.data.revenue_current == 0:
            return None
        return (self.data.operating_income / self.data.revenue_current) * 100
    
    def current_ratio(self):
        if self.data.current_liabilities == 0:
            return None
        return (self.data.current_assets / self.data.current_liabilities)
    
    def quick_ratio(self):
        if self.data.current_liabilities == 0:
            return None
        return (self.data.current_assets - self.data.inventory) / self.data.current_liabilities
    
    def working_capital(self):
        return (self.data.current_assets - self.data.current_liabilities)
    
    def debt_to_equity(self):
        if self.data.total_equity == 0:
            return None
        return (self.data.total_debt / self.data.total_equity)
    
    def return_on_investment(self):
        if self.data.investment_cost == 0:
            return None
        return ((self.data.investment_gain - self.data.investment_cost) / self.data.investment_cost) * 100
    
    def ebitda(self):
        return self.data.net_profit + self.data.interest + self.data.taxes + self.data.depreciation_amortization
    
    def cash_flow(self):
        return self.data.cash_inflow - self.data.cash_outflow
    
    def account_receivable_turnover(self):
        if self.data.average_receivables == 0:
            return None
        return self.data.credit_sales / self.data.average_receivables
    
    def inventory_turnover(self):
        if self.data.average_inventory == 0:
            return None
        return self.data.cost_of_goods_sold / self.data.average_inventory
    
    def cash_conversion_cycle(self):
        return self.data.days_inventory + self.data.days_receivable - self.data.days_payable
    
    def revenue_growth_rate(self):
        if self.data.revenue_previous == 0:
            return None
        return ((self.data.revenue_current - self.data.revenue_previous) / self.data.revenue_previous) * 100
    
    def burn_rate(self):
        if self.data.months == 0:
            return None
        return self.data.cash_outflow / self.data.months
    
    def gross_profit_margin_status(self):
        return self._get_status(self.gross_profit_margin(), [
            (20, "faible"), (40, "correct"), (float('inf'), "très bon")
        ])

    def net_profit_margin_status(self):
        return self._get_status(self.net_profit_margin(), [
            (0, "pertes"), (5, "faible"), (15, "bon"), (float('inf'), "très bon")
        ])

    def operation_profit_margin_status(self):
        return self._get_status(self.operation_profit_margin(), [
            (5, "faible"), (15, "correct"), (25, "bon"), (float('inf'), "excellent")
        ])

    def current_ratio_status(self):
        return self._get_status(self.current_ratio(), [
            (1, "risque financier"), (1.5, "acceptable"), (3, "sain"), (float('inf'), "trop de liquidités inutilisées")
        ])

    def quick_ratio_status(self):
        return self._get_status(self.quick_ratio(), [
            (1, "difficulté possible"), (1.5, "stable"), (2, "bon"), (float('inf'), "liquidité très élevée")
        ])

    def working_capital_status(self):
        return self._get_status(self.working_capital(), [
            (0, "problème financier"), (50000, "faible réserve"), (500000, "sain"), (float('inf'), "forte stabilité")
        ])

    def debt_to_equity_status(self):
        return self._get_status(self.debt_to_equity(), [
            (0.5, "très faible dette"), (1, "sain"), (2, "acceptable"), (float('inf'), "dette élevée")
        ])

    def return_on_investment_status(self):
        return self._get_status(self.return_on_investment(), [
            (0, "perte"), (10, "faible retour"), (20, "bon"), (50, "très bon"), (float('inf'), "excellent")
        ])

    def ebitda_status(self):
        return self._get_status(self.ebitda(), [
            (5, "faible performance"), (15, "correct"), (30, "bon"), (float('inf'), "excellent")
        ])

    def cash_flow_status(self):
        return self._get_status(self.cash_flow(), [
            (0, "perte de cash"), (20000, "faible stabilité"), (100000, "stable"), (float('inf'), "très bonne trésorerie")
        ])

    def account_receivable_turnover_status(self):
        return self._get_status(self.account_receivable_turnover(), [
            (4, "clients paient lentement"), (8, "normal"), (12, "bon"), (float('inf'), "très rapide")
        ])

    def inventory_turnover_status(self):
        return self._get_status(self.inventory_turnover(), [
            (2, "stock lent"), (5, "normal"), (10, "bon"), (float('inf'), "rotation très rapide")
        ])

    def cash_conversion_cycle_status(self):
        return self._get_status(self.cash_conversion_cycle(), [
            (0, "excellent"), (30, "très bon"), (60, "acceptable"), (float('inf'), "cash bloqué longtemps")
        ])

    def revenue_growth_rate_status(self):
        return self._get_status(self.revenue_growth_rate(), [
            (0, "baisse du revenu"), (10, "croissance lente"), (25, "bonne croissance"), (50, "forte croissance"), (float('inf'), "hypercroissance")
        ])

    def burn_rate_status(self):
        return self._get_status(self.burn_rate(), [
            (10000, "faible consommation"), (50000, "normal startup"), (200000, "élevé"), (float('inf'), "très risqué sans revenus solides")
        ])

    def get_all_statuses(self):
        return {
            "gross_profit_margin": self.gross_profit_margin_status(),
            "net_profit_margin": self.net_profit_margin_status(),
            "operation_profit_margin": self.operation_profit_margin_status(),
            "current_ratio": self.current_ratio_status(),
            "quick_ratio": self.quick_ratio_status(),
            "working_capital": self.working_capital_status(),
            "debt_to_equity": self.debt_to_equity_status(),
            "return_on_investment": self.return_on_investment_status(),
            "ebitda": self.ebitda_status(),
            "cash_flow": self.cash_flow_status(),
            "account_receivable_turnover": self.account_receivable_turnover_status(),
            "inventory_turnover": self.inventory_turnover_status(),
            "cash_conversion_cycle": self.cash_conversion_cycle_status(),
            "revenue_growth_rate": self.revenue_growth_rate_status(),
            "burn_rate": self.burn_rate_status(),
        }    
        
    def _get_status(self, value, thresholds):
        if value is None:
            return "N/A"
        for limit, label in thresholds:
            if value < limit:
                return label
        return thresholds[-1][1]
    
    def get_all_kpis(self):
        return {
            "gross_profit_margin": self.gross_profit_margin(),
            "net_profit_margin": self.net_profit_margin(),
            "operation_profit_margin": self.operation_profit_margin(),
            "current_ratio": self.current_ratio(),
            "quick_ratio": self.quick_ratio(),
            "working_capital": self.working_capital(),
            "debt_to_equity": self.debt_to_equity(),
            "return_on_investment": self.return_on_investment(),
            "ebitda": self.ebitda(),
            "cash_flow": self.cash_flow(),
            "account_receivable_turnover": self.account_receivable_turnover(),
            "inventory_turnover": self.inventory_turnover(),
            "cash_conversion_cycle": self.cash_conversion_cycle(),
            "revenue_growth_rate": self.revenue_growth_rate(),
            "burn_rate": self.burn_rate(),
        }