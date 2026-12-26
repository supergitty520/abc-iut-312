// Small-prime search for the images of points under a 3-isogeny.
// At good p the denominator has a pole if and only if the sum is in the
// three-point kernel. Compute the image of the given sum by the
// usual projective addition laws. Input primes are <= 1,950,000,000.
#include <cstdint>
#include <iostream>
#include <array>
#include <vector>
#include <string>
#include <cmath>
#include <algorithm>
using s64=std::int64_t;
using u32=std::uint32_t;
using u64=std::uint64_t;
constexpr int rank_count=17;
using coeffs=std::array<int,rank_count>;
using wide=__int128;
using coords=std::array<std::array<wide,3>,rank_count>;
static u32 p;
inline u32 mul(u32 a,u32 b) {return u64(a)*b%p;}
inline u32 sq(u32 a) {return mul(a,a);}
inline u32 add(u32 a,u32 b) {u32 c=a+b;return c<p?c:c-p;}
inline u32 sub(u32 a,u32 b) {return a>=b?a-b:a+p-b;}
inline u32 twice(u32 a){return add(a,a);}
inline u32 reduce(wide x){return (x%p+p)%p;}
struct PT {
    u32 x,y,z;
    void dbl(){
        if(!z||!y){z=0;return;}
        u32 m=mul(3,sq(x)),y2=sq(y),s=mul(4,mul(x,y2)),a=sub(sq(m),twice(s));
        u32 b=sub(mul(m,sub(s,a)),mul(8,sq(y2)));
        z=twice(mul(z,y));x=a;y=b;
    }
    void plus(u32 u,u32 v){
        if(!z){x=u;y=v;z=1;return;}
        u32 q=sq(z),h=sub(mul(u,q),x),r=sub(mul(mul(v,z),q),y);
        if(h==0){if(r==0)dbl();else z=0;return;}
        u32 hh=sq(h),hhh=mul(hh,h),w=mul(x,hh);
        u32 a=sub(sub(sq(r),hhh),twice(w));
        y=sub(mul(r,sub(w,a)),mul(y,hhh));x=a;z=mul(z,h);
    }
};
struct Sum {
    std::vector<int> actions;
    Sum(const coeffs& x){
        for(int t=30;t>=0;--t){
            if(!actions.empty())actions.push_back(0);
            for(int k=0;k<rank_count;++k) if((std::abs(x[k])>>t)&1) actions.push_back(x[k]>0?k+1:-k-1);
        }
    }
    bool pole(const PT *values)const{
        PT a{0,0,0};
        for(auto k:actions){
            if(!k) a.dbl();
            else{
                const auto& b=values[std::abs(k)-1];
                if(b.z)a.plus(b.x,k>0?b.y:sub(0,b.y));
            }
        }
        return !a.z||!a.x;
    }
};
int main(){
    int n, cap;
    u32 lower, upper;
    if(!(std::cin>>n>>lower>>upper>>cap)||lower<5||upper>1950000000||lower>upper||n<1||cap<1)return 2;
    coords P;
    for(auto &z:P) for(auto &u:z){
        std::string line;
        if(!(std::cin>>line)||line.size()>32)return 3;
        u=0;
        for(char v:line) if(v>='0'&&v<='9')u=u*10+(v-'0');else if(v!='-')return 3;
        if(line[0]=='-')u=-u;
    }
    std::vector<Sum> sums;
    std::vector<int> active;
    std::vector<std::vector<u32>> hits(n);
    for(int i=0;i<n;++i){
        coeffs row;
        for(auto& t:row)if(!(std::cin>>t)||std::abs(t)>10000000)return 4;
        sums.emplace_back(row);active.push_back(i);
    }
    std::vector<bool> sieve(upper+1);
    u64 tested=0,primes=0;
    for(p=2;p<=upper;++p){
        if(sieve[p])continue;
        if(u64(p)*p<=upper)for(u32 j=p*p;j<=upper;j+=p)sieve[j]=true;
        if(p<lower)continue;
        ++primes;
        PT values[rank_count];
        for(int k=0;k<rank_count;++k){
            u32 d=reduce(P[k][2]),inv=1;
            if(d==0){values[k]={0,1,0};continue;}
            if(d!=1)for(u32 j=p-2;j;j>>=1){if(j&1)inv=mul(inv,d);d=sq(d);}
            values[k]={mul(reduce(P[k][0]),sq(inv)),mul(reduce(P[k][1]),mul(inv,sq(inv))),1};
        }
        tested+=active.size();
        int kept=0;
        for(auto i:active){
            if(sums[i].pole(values)){
                hits[i].push_back(p);
                if(int(hits[i].size())==cap)continue;
            }
            active[kept++]=i;
        }
        active.resize(kept);
        if(active.empty())break;
    }
    for(int j=0;j<n;++j){
        std::cout<<j;
        for(auto h:hits[j])std::cout<<' '<<h;
        std::cout<<'\n';
    }
    std::cerr<<"upper "<<upper<<" primes "<<primes<<" evaluations "<<tested<<" survivors "<<active.size()<<'\n';
}
