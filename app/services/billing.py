from calendar import monthrange
from datetime import date

def calculate_first_billing_date(purchase_date: date, closing_day: int) -> date:
    closing = closing_date_for(purchase_date.year, purchase_date.month, closing_day)

    if purchase_date < closing:
        return closing

    if purchase_date.month == 12:
        return closing_date_for(purchase_date.year + 1, 1, closing_day)

    return closing_date_for(purchase_date.year, purchase_date.month + 1, closing_day)

def invoice_month(today: date, closing_day: int) -> date:
    if today >= closing_date_for(today.year, today.month, closing_day):
        return today.replace(day=1)
    if today.month == 1:
        return date(today.year - 1, 12, 1)
    return date(today.year, today.month - 1, 1)

def closing_date_for(year: int, month: int, closing_day: int) -> date:
    return date(year, month, min(closing_day, monthrange(year, month)[1])) 