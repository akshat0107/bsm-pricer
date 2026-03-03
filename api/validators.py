from datetime import date
from api.exceptions import InvalidInputError

def calculate_expiry(expiry_date:date)->float:
    start_date = date.today()
    expiry_date = expiry_date

    if expiry_date < start_date:
        raise InvalidInputError(
            field = "expiry_date",
            message = "expiry date must be in future",
            received = str(expiry_date)
        )
    
    return (expiry_date-start_date).days/365