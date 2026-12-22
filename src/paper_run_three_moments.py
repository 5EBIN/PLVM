# Moment re-run used for the SSRN v2 paper (Section V.B-C, Table 3).
# Recovered from the original chat (run_three_moments_v2.py). It was never saved into the notebook.
import numpy as np
np.random.seed(42)
N_SIM=50_000; USD_CR_TO_B=7450; N_BASE=0.72
def plambda(N,S,H,C,K,Pi): return (N*0.35+S*0.20+H*0.10+C*0.20+K*0.15+Pi*0.30)/1.30
def M_network(N): return 1+0.4*(N/N_BASE)**1.4
def M_mix(Hs,Hm,m=0.08):
    Pe=np.clip(0.25+Hs*1.8,0.1,0.7); return np.clip(1+Pe*Hs*(Hm/m-1),1.0,2.5)
def M_multiple(mu_p,mu_b=13): return 1+0.3*(mu_p/mu_b-1)
def dcf(br,g1,tg,wacc,sm,tm,tps):
    rev=br; pv=0.0
    for t in range(1,11):
        g_t=g1+(tg-g1)*(t-1)/9; rev=rev*(1+g_t)
        m_t=sm+(tm-sm)*(t/10)
        if m_t>0: pv+=rev*m_t*0.75*0.35/(1+wacc)**t
    return pv+rev*tps/(1+wacc)**10
def run_mc(V_DCF,fp,mup_mean=28,mup_std=6,p_fail=0.08,ns=0.25):
    def bs(k,n): return np.random.beta(*fp[k],n)
    N_d=bs('N',N_SIM); S_d=bs('S',N_SIM); H_d=bs('H',N_SIM)
    C_d=bs('C',N_SIM); K_d=np.random.beta(1.5,10,N_SIM); Pi_d=bs('Pi',N_SIM)
    Hs_d=np.clip(bs('Hs',N_SIM),0.001,0.35); Hm_d=np.random.beta(6,3,N_SIM)
    mup_d=np.clip(np.random.normal(mup_mean,mup_std,N_SIM),12,50)
    Pl=plambda(N_d,S_d,H_d,C_d,K_d,Pi_d)
    Mt=M_network(N_d)*M_mix(Hs_d,Hm_d)*M_multiple(mup_d)
    V=np.maximum(V_DCF*(1+np.clip(Pl,0,1)*(Mt-1))*(1+np.random.normal(0,0.15*ns,N_SIM)),0)
    fail=np.random.binomial(1,p_fail,N_SIM).astype(bool); V[fail]=0
    return V/USD_CR_TO_B, ~fail
fp_m1={'N':(11.33,5.47),'S':(16.97,23.92),'H':(3.58,18.17),'C':(17.78,10.90),'Pi':(13.17,5.73),'Hs':(2.1,55.0)}
V_DCF_M1=dcf(1_800,0.50,0.06,0.105,-0.10,0.15,5.0)
V_m1,nf1=run_mc(V_DCF_M1,fp_m1,28,6,0.08,0.25)
fp_m2={'N':(12.5,5.2),'S':(16.97,23.92),'H':(4.0,17.0),'C':(17.78,10.90),'Pi':(14.5,5.5),'Hs':(2.8,50.0)}
V_DCF_M2=dcf(1_800,0.52,0.06,0.105,-0.09,0.15,5.2)
V_m2,nf2=run_mc(V_DCF_M2,fp_m2,28,6,0.07,0.30)
fp_m3={'N':(16.0,4.5),'S':(18.0,20.0),'H':(7.5,11.0),'C':(19.0,9.0),'Pi':(17.0,4.8),'Hs':(4.5,22.0)}
V_DCF_M3=dcf(7_079,0.35,0.07,0.115,-0.12,0.15,5.0)   # FY23 base: not public in Aug 2022 (look-ahead)
V_m3,nf3=run_mc(V_DCF_M3,fp_m3,30,7,0.10,0.40)
for lbl,V,nf,vd,mkt in [('IPO Jul-2021',V_m1,nf1,V_DCF_M1,8.5),('Post-IPO Oct-2021',V_m2,nf2,V_DCF_M2,12.8),('Post-Blinkit Aug-2022',V_m3,nf3,V_DCF_M3,4.5)]:
    print(f"{lbl:<22} DCF ${vd/USD_CR_TO_B:.1f}B  EV ${V.mean():.1f}B  P10 ${np.percentile(V[nf],10):.1f}B  P90 ${np.percentile(V[nf],90):.1f}B  mkt ${mkt}B  P(V>mkt)={(V>mkt).mean():.0%}")
