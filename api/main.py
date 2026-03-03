from fastapi import FastAPI
from pricer.pricer import BSM_call,BSM_put
from api.models import OptionRequest,OptionType
from api.validators import calculate_expiry

app = FastAPI(title="BSM pricing")

@app.get("/")
def root():
    return {"health":"connected"}

@app.post("/v1/price")
def prices(option:OptionRequest)->dict:
    T = calculate_expiry(option.expiry_date)
    
    if option.option_type == OptionType.call:
        return {"call_price":BSM_call(option.S,option.K,T,option.r,option.sigma)}
    
    elif option.option_type==OptionType.put:
        return {"put_price":BSM_put(option.S,option.K,T,option.r,option.sigma)}
    
    else:
        return {"call_price":BSM_call(option.S,option.K,T,option.r,option.sigma),
            "put_price":BSM_put(option.S,option.K,T,option.r,option.sigma)
            }








