from pydantic import BaseModel, Field
from typing import Optional
from datetime import date
from enum import Enum
from api.exceptions import InvalidInputError

class OptionType(str,Enum):
    call = "call"
    put = "put"
    both = "both"

class OptionRequest(BaseModel):
    S: float = Field(gt=0,description="stock price")
    K: float = Field(gt=0,description="strike")
    expiry_date: date 
    r: float = Field(description="interest rate")
    sigma: float = Field(gt=0,description="volatility")
    option_type: OptionType

class Prices(BaseModel):
    call:Optional[float]=None
    put:Optional[float]=None
    
class Inputs(BaseModel):
    S:float
    K:float
    r:float
    expiry_date:date
    sigma: float
    option_type:OptionType

class ResponseData(BaseModel):
    prices:Prices
    inputs: Inputs

class SuccessResponse(BaseModel):
    status:str =  "success"
    data: ResponseData

class ErrorDetail(BaseModel):
    message: str = "error"
    field: Optional[str]=None

class ErrorResponse(BaseModel):
    status:str = "error"
    error:ErrorDetail
    

    


# request: S: float,required, >0 K: float,required, >0 expiry_date: string, required, >0, in expiry date format and then internal calculation r: float,required, any finite value sigma: float, required, >0 option_type: string, required, enum: ["call","put","both"]
# response 200: status: "success" data: { prices: { call: float or null, put: float or null }, inputs: { S:float, K:float, expiry_date: string, r: float, sigma: float, option_type: string } } }
# response 422: status: "error", error: { code: invalid input, message: string, field: string, received: any}}
# response 500: status: "error", error: { code: internal server error, message: string, request_id: id_number}}



