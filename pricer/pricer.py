import numpy as np
from scipy.stats import norm
import functools

def validate_inputs(func):
    
    @functools.wraps(func)
    def wrapper(S:float,K:float,T:float,r:float,sigma:float):

        if any(not np.isfinite(i) for i in [S,K,T,r,sigma]):
            raise ValueError("Infinite inputs not possible")
        
        if any(i<0 for i in [S,K,T,sigma]):
            raise ValueError("Inputs cannot be negative")
        
        if func==BSM_call:
            if S==0:
                return 0

            if sigma==0:
                return max(0,S-K*np.exp(-r*T))
            
            if T==0:
                return max(0,S-K)
            
        if func==BSM_put:
            if S==0:
                return K*np.exp(-r*T)

            if sigma==0:
                return max(0,K*np.exp(-r*T)-S)
            
            if T==0:
                return max(0,K-S)

        price = func(S,K,T,r,sigma)

        return price
    
    return wrapper

    

def calculate_d1(S:float,K:float,T:float,r:float,sigma:float)->float:

    d1 = (np.log(S/K)+(r+0.5*sigma**2)*T)/(sigma*np.sqrt(T))
    return d1

def calculate_d1_d2(S:float,K:float,T:float,r:float,sigma:float)->float:

    d1 = calculate_d1(S,K,T,r,sigma)
    d2 = d1 - (sigma*np.sqrt(T))

    return d1,d2

@validate_inputs
def BSM_call(S:float,K:float,T:float,r:float,sigma:float)->float:
  
    d1,d2 = calculate_d1_d2(S,K,T,r,sigma)

    N_d1 = norm.cdf(d1)
    N_d2 = norm.cdf(d2)

    return S*N_d1 - K*np.exp(-r*T) * N_d2

@validate_inputs
def BSM_put(S:float,K:float,T:float,r:float,sigma:float)->float:

    d1,d2 = calculate_d1_d2(S,K,T,r,sigma)

    N_d1 = norm.cdf(-d1)
    N_d2 = norm.cdf(-d2)

    return K*np.exp(-r*T) * N_d2 - S * N_d1






