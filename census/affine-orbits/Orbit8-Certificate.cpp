// g++ -O3 -std=c++17 Orbit8-Certificate.cpp -o check8 && ./check8
// Uses header-only Boost.Multiprecision. Keep assertions enabled.
#include <cassert>
#include <boost/multiprecision/cpp_int.hpp>
#ifdef NDEBUG
#error Compile with assertions enabled
#endif
#include<cstdio>
#include<cstdint>
#include<cstdlib>
#include<algorithm>
using u=uint64_t;
using z=int64_t;
u F(u x){return x%3==0?2*(x/3):(4*x+(x%3==1?-1:1))/3;}
u B(u x){return x%2?(3*x+2)/4:x+x/2;}
constexpr z H=10000000000000000LL;
constexpr u M=1000000000;
void small(){
 z all=0,worst=0,w8=0,all2=0,e8=0;
 u number=0,alln=0,wstart=0,head=0,tail=0;
 // Even n with 3n/2 > M. Odd n have B(n) <= M.
 for(u n=2*(M/3+1);n<=M;n+=2){
  z e=0,hi=0,lo=0;
  bool eight=false;
  u len=0;
  for(u x=n;x<=M;x=F(x)){
    if(x==8){eight=true;head=len;e8=e;}
    len++;
    if(x%3!=0)e+=(x%3==1?-1:1)*(H/(z)(4*x));
    hi=std::max(hi,e);lo=std::min(lo,e);
  }
  alln+=len;number++;
  if(eight){tail=len-head;w8=std::max(hi,-lo);all+=std::abs(e8)+std::abs(e-e8);printf("center %lu %lu %ld %ld %ld %ld\n",head,tail,e8,e,lo,hi);}
  else{
   all+=std::abs(e);
   if(worst<std::max(hi,-lo)){worst=std::max(hi,-lo);wstart=n;}
  }
  all2+=std::abs(e);
 }
 printf("M %lu visited %lu paths %lu all %ld all2 %ld worst %ld at %lu center %ld\n",M,alln,number,all,all2,worst,wstart,w8);
 assert(head==343 && tail==321 && alln==M-20 && number==166666667);
 assert(all==5037534641603880LL && worst==434983487905143LL);
}
#include <cstdio>
#include <cstdint>
#include <algorithm>

using I=__int128;
using Z=int64_t;
constexpr int d=11;
constexpr Z R=1LL<<(2*(d-1)), W=4*d*R, S=1000000000;
constexpr Z tau_num=3,tau_den=100000; // t=M*tau=0.00003
struct Term {Z r,w;};
Term p[d]; Z words=0; I ans=0; I mass=0;
Z ceildiv(I x,I y){assert(x>=0&&y>0);return (x+y-1)/y;}
Z logup(I x,I y){ // upper bound for S*ln(x/y)
 assert(x>=y&&y>0);
 Z b=0;
 while(x>=2*y){y*=2;b+=693148;}
 Z t=ceildiv((x-y)*1000000,x+y);
 return 1000*b+2000*t+ceildiv(3*I(t)*t*t,4000000000LL);
}
void step(int i,Z r){
 if(i<d){
  p[i]={r,0};step(i+1,3*r/2);
  p[i]={r,r};step(i+1,3*r/4);
  p[i]={r,-r};step(i+1,3*r/4);
  return;
 }
 Term a[d];std::copy(p,p+d,a);std::sort(a,a+d,[](Term u,Term v){return u.r<v.r;});
 Z w=0;words++;
 for(int j=0;j<d;j++){
   w+=a[j].w;
   Z A=w>=0?w:-w;
   if(j+1==d)mass+=A;
   // On y=n/M in [r_j/R,r_next/R] the integrand is (A/(Wy)-t)_+.
   // Common denominator for interval endpoints is R*4*d*tau_num
   Z l=a[j].r*4*d*tau_num;
   Z h=A*tau_den;
   if(j+1<d)h=std::min(h,a[j+1].r*4*d*tau_num);
   if(h<=l)continue;
   Z hlog=logup(h,l);
   // Upper bound in units 1/(S*W)
   ans+=I(A)*hlog - I(S)*(h-l)/tau_den;
 }
}
void large(){step(0,R);Z b=ceildiv(ans,I(W)*words);
 printf("words %ld, upper integral * 1e9: %ld\n",words,b);
 printf("Full-block mean coefficient times 1e9, rounded up: %ld\n",ceildiv(mass*S,I(W)*words));
 assert(words==177147 && b<387000000 && mass*1000<I(58)*W*words);
}

void short_check(){
 using boost::multiprecision::cpp_int;
 cpp_int f=8,b=8;
 int discrepancy=0;
 for(int k=1;k<=343;++k){
   const int r=(f%3).convert_to<int>();
   const int s=(b%2).convert_to<int>();
   discrepancy+=(r!=0)-s;
   if(r==0)f=2*f/3;
   else f=(4*f+(r==1?-1:1))/3;
   if(s==0)b=3*b/2;
   else b=(3*b+2)/4;
   assert(f!=8 && b!=8 && discrepancy>0);
 }
 bool seen[40]={};
 for(u root : {1U,2U,4U,8U,14U}){
   u x=root;
   for(int i=0;i<12;i++)x=B(x);
   for(int i=-12;i<=13;i++){
     if(x<40 && (root!=14 || i>=-5))seen[x]=true;
     x=F(x);
   }
 }
 for(int i=1;i<40;i++)assert(seen[i]);
 puts("Short orbits and coverage of 1..39 verified.");
 // Rigorous scalar comparisons. Bound exp(a/b) from above using
 // 40 terms of the series and a geometric majorant for the tail.
 auto exp_less=[](int a,int b,int num,int den){
   cpp_int top=1,bot=1,power=1;
   for(int i=1;i<=40;i++){
     power*=a;top=top*b*i+power;bot*=b*i;
   }
   assert((top*(41*b-a)+power*a)*den<bot*(41*b-a)*num);
 };
 exp_less(1112,1000,196,64);
 exp_less(1112+58*18,1000,560,64);
 // exp(18)>50,000,000 because exp(1)>27/10.
 cpp_int v=1,w=50000000;
 for(int i=0;i<18;i++){v*=27;w*=10;}
 assert(v>w);
 // exp(0.693148)>2 by a partial sum.
 cpp_int top=1,bot=1,power=1;
 for(int i=1;i<=15;i++){
   power*=693148;top=top*1000000*i+power;bot*=1000000*i;
 }
 assert(top>2*bot);
}
int main(){short_check();large();small();puts("All checks passed.");}
