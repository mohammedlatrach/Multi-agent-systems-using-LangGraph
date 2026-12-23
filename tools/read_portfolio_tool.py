import json

from langchain_core.tools import tool

def load_investments_from_json_file(portfolio_path: str) -> list:
    with open(portfolio_path, encoding="utf-8") as portfolio_file:
        return json.load(portfolio_file)

def calculate_total_amount_invested(investments: list) -> float:
    total_amount_invested = 0
    for investment in investments:
        total_amount_invested = total_amount_invested + investment["total_invested"]
    return total_amount_invested

def calculate_amount_invested_per_sector(investments: list) -> dict:
    amount_invested_per_sector = {}
    for investment in investments:
        sector = investment["sector"]
        if sector not in amount_invested_per_sector:
            amount_invested_per_sector[sector] = 0
        amount_invested_per_sector[sector] = amount_invested_per_sector[sector] + investment["total_invested"]
    return amount_invested_per_sector

def calculate_amount_invested_per_company(investments: list) -> dict:
    amount_invested_per_company = {}
    for investment in investments:
        company_symbol = investment["symbol"]
        if company_symbol not in amount_invested_per_company:
            amount_invested_per_company[company_symbol] = 0
        amount_invested_per_company[company_symbol] = amount_invested_per_company[company_symbol] + investment["total_invested"]
    return amount_invested_per_company

def count_investments(investments: list) -> int:
    return len(investments)

def find_largest_investment(investments: list) -> dict:
    largest_investment = investments[0]
    for investment in investments:
        if investment["total_invested"] > largest_investment["total_invested"]:
            largest_investment = investment
    return largest_investment

def convert_amounts_to_percentages(amounts: dict, total_amount_invested: float) -> dict:
    percentages = {}
    for name, amount in amounts.items():
        percentages[name] = round(100 * amount / total_amount_invested, 2)
    return percentages

@tool
def read_portfolio(portfolio_path: str) -> str:
    """Read a portfolio JSON file and return the number of investments,
    the total amount invested, the largest investment, and the share
    of each sector and each company in percent."""
    try:
        investments = load_investments_from_json_file(portfolio_path)
    except FileNotFoundError:
        return f"Error: the file {portfolio_path} was not found."
    except json.JSONDecodeError:
        return f"Error: the file {portfolio_path} is not valid JSON."

    total_amount_invested = calculate_total_amount_invested(investments)
    amount_per_sector = calculate_amount_invested_per_sector(investments)
    amount_per_company = calculate_amount_invested_per_company(investments)

    portfolio_summary = {
        "investments": investments,
        "number_of_investments": count_investments(investments),
        "total_amount_invested": round(total_amount_invested, 2),
        "largest_investment": find_largest_investment(investments),
        "sector_weights_percent": convert_amounts_to_percentages(amount_per_sector, total_amount_invested),
        "company_weights_percent": convert_amounts_to_percentages(amount_per_company, total_amount_invested),
    }
    return json.dumps(portfolio_summary)