// PLVM Monte Carlo engine. Deterministic: sample i uses its own RNG stream,
// so results are identical for any thread count.
#include <cmath>
#include <cstdint>
#include <algorithm>
#ifdef _OPENMP
#include <omp.h>
#endif
struct Rng {
  uint64_t s[2];
  static uint64_t sm(uint64_t& x){ uint64_t z=(x+=0x9E3779B97F4A7C15ULL);
    z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
  Rng(uint64_t seed,uint64_t i){ uint64_t x=seed^(i*0xD1B54A32D192ED03ULL); s[0]=sm(x); s[1]=sm(x);}
  uint64_t next(){ uint64_t a=s[0],b=s[1],r=a+b; b^=a; s[0]=((a<<24)|(a>>40))^b^(b<<16); s[1]=(b<<37)|(b>>27); return r;}
  double u(){ return ((next()>>11)+0.5)*(1.0/9007199254740992.0);}
  bool has=false; double spare=0;
  double norm(){ // Marsaglia polar, caches the second value
    if(has){has=false;return spare;}
    double x,y,q; do{ x=2*u()-1; y=2*u()-1; q=x*x+y*y; }while(q>=1||q==0);
    double f=std::sqrt(-2*std::log(q)/q); spare=y*f; has=true; return x*f; }
  double gamma(double a){ // Marsaglia-Tsang
    if(a<1){ return gamma(a+1)*std::pow(u(),1.0/a);}
    double d=a-1.0/3, c=1/std::sqrt(9*d);
    for(;;){ double x=norm(), v=1+c*x; if(v<=0) continue; v=v*v*v; double w=u();
      double x2=x*x; if(w<1-0.0331*x2*x2) return d*v;          // squeeze: skips log ~98% of the time
      if(std::log(w)<0.5*x2+d*(1-v+std::log(v))) return d*v; } }
  double beta(double a,double b){ double x=gamma(a),y=gamma(b); return x/(x+y);}
};
static inline double clip(double x,double lo,double hi){return std::min(hi,std::max(lo,x));}
extern "C" {
// bp: 16 doubles = (a,b) for N,S,H,C,K,Pi,Hs,Hm
// mp: mup_mean, mup_sd, p_fail, noise_sd, hs_max, N_base, m
int plvm_mc(double V_dcf,const double* bp,const double* mp,long n,uint64_t seed,double* out,int threads){
  #ifdef _OPENMP
  if(threads>0) omp_set_num_threads(threads);
  #endif
  const double mu_m=mp[0],mu_s=mp[1],pf=mp[2],ns=mp[3],hsmax=mp[4],Nb=mp[5],m=mp[6];
  #pragma omp parallel for schedule(static)
  for(long i=0;i<n;i++){
    Rng r(seed,(uint64_t)i);
    double N=r.beta(bp[0],bp[1]),S=r.beta(bp[2],bp[3]),H=r.beta(bp[4],bp[5]),
           C=r.beta(bp[6],bp[7]),K=r.beta(bp[8],bp[9]),Pi=r.beta(bp[10],bp[11]);
    double Hs=clip(r.beta(bp[12],bp[13]),0.001,hsmax), Hm=r.beta(bp[14],bp[15]);
    double mup=clip(mu_m+mu_s*r.norm(),12,55), eps=r.norm(), fail=r.u();
    double Pl=clip((N*0.35+S*0.20+H*0.10+C*0.20+K*0.15+Pi*0.30)/1.30,0,1);
    double Mn=1+0.4*std::pow(N/Nb,1.4);
    double Pe=clip(0.25+1.8*Hs,0.1,0.7);
    double Mx=clip(1+Pe*Hs*(Hm/m-1),1.0,2.5);
    double Mm=1+0.3*(mup/13.0-1);
    double V=V_dcf*(1+Pl*(Mn*Mx*Mm-1))*(1+ns*eps);
    out[i]= fail<pf ? 0.0 : std::max(V,0.0);
  }
  return 0;
}}
