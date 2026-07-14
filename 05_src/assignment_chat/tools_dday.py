from langchain.tools import tool
from datetime import date, datetime

@tool
def get_d_day(event_date: str = None) -> str:
    """
    Calculates how many days are left until, or have passed since, an event date.
    Returns today's date if no event_date is given.
    event_date: a date in DD/MM/YYYY format.
    """
    today = date.today()
    if not event_date:
        return f"Today's date is {today}."

    event = datetime.strptime(event_date, "%d/%m/%Y").date()
    diff = (event - today).days

    if diff > 0:
        return f"{event} is {diff} days from today."
    elif diff < 0:
        return f"{event} was {abs(diff)} days ago."
    return f"Today is {event}."