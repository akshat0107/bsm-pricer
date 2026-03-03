import pytest
import numpy as np
from pricer.pricer import BSM_call,BSM_put

class TestValdidation:
    def test_negative_spot_raises(self):
        S,K,T,r,sigma = -100,100,1,0.05,0.2

        with pytest.raises(ValueError):
            BSM_call(S,K,T,r,sigma)

    def test_negative_sigma_raises(self):
        S,K,T,r,sigma = 100,100,1,0.05,-0.2

        with pytest.raises(ValueError):
            BSM_call(S,K,T,r,sigma)

    def test_negative_time_raises(self):
        S,K,T,r,sigma = 100,100,-1,0.05,0.2

        with pytest.raises(ValueError):
            BSM_call(S,K,T,r,sigma)


    def test_nan_input_raises(self):
        S,K,T,r,sigma = float('nan'),100,1,0.05,0.2

        with pytest.raises(ValueError):
            BSM_call(S,K,T,r,sigma)

    
    def test_inf_input_raises(self):
        S,K,T,r,sigma = float('inf'),100,1,0.05,0.2

        with pytest.raises(ValueError):
            BSM_call(S,K,T,r,sigma)

class TestBoundary:
    def test_call_at_expiry_itm(self):
        S,K,T,r,sigma = 100,90,0,0.05,0.2

        price = BSM_call(S,K,T,r,sigma)

        assert price == pytest.approx(10.0,rel=1e-4)

    def test_call_at_expiry_otm(self):
        S,K,T,r,sigma = 90,100,0,0.05,0.2

        price = BSM_call(S,K,T,r,sigma)

        assert price == pytest.approx(0.0,rel=1e-4)

    def test_call_zero_spot(self):
        S,K,T,r,sigma = 0,90,0,0.05,0.2

        price = BSM_call(S,K,T,r,sigma)

        assert price == pytest.approx(0.0,rel=1e-4)

    
    def test_put_at_expiry_otm(self):
        S,K,T,r,sigma = 100,90,0,0.05,0.2

        price = BSM_put(S,K,T,r,sigma)

        assert price == pytest.approx(0.0,rel=1e-4)

    
    def test_put_at_expiry_itm(self):
        S,K,T,r,sigma = 10,90,0,0.05,0.2

        price = BSM_put(S,K,T,r,sigma)

        assert price == pytest.approx(80.0,rel=1e-4)


class TestProperties:
    @pytest.mark.parametrize("S,K,T,r,sigma",[(100,100,1,0.05,0.2),(100,90,1,0.05,0.2),(100,110,1,0.05,0.2)])
    def test_put_call_parity(self,S,K,T,r,sigma):

        call = BSM_call(S,K,T,r,sigma)
        put = BSM_put(S,K,T,r,sigma)

        assert call-put == pytest.approx(S-K*np.exp(-r*T),rel=1e-4)

    @pytest.mark.parametrize("K,T,r,sigma",[(100,1,0.05,0.2),(100,0.1,0.05,0.2),(100,1,0.05,0.5),(100,2,0.01,0.15)])
    def test_call_monotonicity_in_spot(self,K,T,r,sigma):
        S_low,S_atm,S_high = K*0.7,K,K*1.3

        call_low = BSM_call(S_low,K,T,r,sigma)
        call_atm = BSM_call(S_atm,K,T,r,sigma)
        call_high = BSM_call(S_high,K,T,r,sigma)

        assert call_low<call_atm<call_high

    @pytest.mark.parametrize("K,T,r,sigma",[(100,1,0.05,0.2),(100,0.1,0.05,0.2),(100,1,0.05,0.5),(100,2,0.01,0.15)])
    def test_put_monotonicity_in_spot(self,K,T,r,sigma):
        S_low,S_atm,S_high = K*0.7,K,K*1.3

        put_low = BSM_put(S_low,K,T,r,sigma)
        put_atm = BSM_put(S_atm,K,T,r,sigma)
        put_high = BSM_put(S_high,K,T,r,sigma)

        assert put_low>put_atm>put_high


    
