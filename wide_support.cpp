// Reduction of a fixed rational combination of points on a Mordell curve.
// The image under the rational three-isogeny has a pole exactly when
// the source point reduces to infinity or x=0. This file handles primes
// greater than 10000 not dividing the common denominator or the constant.
// C++17. No external library needed. Field arithmetic uses radix 2^64.
#include <array>
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <string>
#include <cstdlib>
#include <limits>
#include <chrono>
using U=std::uint64_t;
using W=unsigned __int128;
using S=__int128;
using u32=std::uint32_t;
constexpr int N=17;
constexpr U block=1ULL<<21;
constexpr U maximum=150000000000ULL;
S readnum(){
    std::string s; if(!(std::cin>>s)||s.empty()||s.size()>38)std::exit(8);
    S a=0;
    for(std::size_t j=s[0]=='-';j<s.size();++j){
        if(s[j]<'0'||s[j]>'9')std::exit(9);
        a=10*a+(s[j]-'0');
    }
    return s[0]=='-'?-a:a;
}
struct Mod {
    U p,neg,r,r2,r3;
    inline U fix(U a)const{return a>=p?a-p:a;}
    inline U add(U a,U b)const{return fix(a+b);}
    inline U sub(U a,U b)const{return fix(a+p-b);}
    inline U red(W a)const{
        U v=U(a)*neg;
        return fix(U((a+W(v)*p)>>64));
    }
    inline U mul(U a,U b)const{return red(W(a)*b);}
    inline U sq(U a)const{return mul(a,a);}
    inline U dbl(U a)const{return add(a,a);}
    explicit Mod(U q):p(q){
        U u=p;
        // p*p = 1 mod 8. Five iterations give at least 64 correct bits.
        for(int i=0;i<5;++i)u*=2-p*u;
        neg=0-u;
        r=(W(1)<<64)%p;
        r2=W(r)*r%p;
        r3=W(r)*r2%p;
    }
    inline U from(S s)const{
        W t=W(s<0?-s:s);
        // Each of the two products is strictly less than p*2^64.
        U w=add(red(W(U(t))*r2),red((t>>64)*r3));
        return s<0?sub(0,w):w;
    }
};
struct Point{
    U x=0,y=0,z=0;
    inline void twice(const Mod& m){
        if(!z||!y){z=0;return;}
        U a=m.sq(x),s=m.add(m.dbl(a),a),t=m.sq(y);
        U v=m.dbl(m.dbl(m.mul(x,t))),xx=m.sub(m.sq(s),m.dbl(v));
        U yy=m.sub(m.mul(s,m.sub(v,xx)),m.dbl(m.dbl(m.dbl(m.sq(t)))));
        z=m.dbl(m.mul(y,z)); x=xx;y=yy;
    }
    inline void plus(const Mod& m,U u,U v){
        if(!z){x=u;y=v;z=m.r;return;}
        U zz=m.sq(z),h=m.sub(m.mul(zz,u),x);
        U r=m.sub(m.mul(m.mul(v,z),zz),y);
        if(!h){if(!r)twice(m);else z=0;return;}
        U hh=m.sq(h),hhh=m.mul(h,hh),a=m.mul(x,hh);
        U xx=m.sub(m.sub(m.sq(r),hhh),m.dbl(a));
        U yy=m.sub(m.mul(r,m.sub(a,xx)),m.mul(y,hhh));
        z=m.mul(h,z);x=xx;y=yy;
    }
};
int main(){
    U lower,upper;
    if(!(std::cin>>lower>>upper)||lower<=10000||upper>maximum||upper<lower)return 2;
    std::array<S,N> X,Y;
    for(int i=0;i<N;++i){X[i]=readnum();Y[i]=readnum();}
    std::array<std::vector<int>,32> digit;
    std::array<int,N> coeff;
    for(int j=0;j<N;++j){
        int k;
        if(!(std::cin>>k)||k>10000000||k< -10000000)return 3;
        coeff[j]=k;
        int i=0;
        while(k){
            if(k%2){
                int d=2-((k%4+4)%4);
                digit.at(i).push_back(d*(j+1));
                k-=d;
            }
            k/=2;++i;
        }
    }
    std::vector<int> action;
    std::array<int,N> test{};
    for(auto it=digit.rbegin();it!=digit.rend();++it){
        if(!action.empty())action.push_back(0);
        for(auto& w:test)w*=2;
        for(int d:*it){
            test[std::abs(d)-1]+=d>0?1:-1;
            action.push_back(d);
        }
    }
    if(test!=coeff||action.empty())return 4;
    std::vector<u32> small;
    for(U q=3;q*q<=upper;q+=2){
        bool prime=true;
        for(U s:small){if(s*s>q)break;if(q%s==0){prime=false;break;}}
        if(prime)small.push_back(u32(q));
    }
    U count=0;
    unsigned int groups=0;
    const auto start=std::chrono::steady_clock::now();
    std::vector<unsigned char> ok(block/2);
    for(U L=lower|1;L<=upper;L+=block){
        U high=std::min(upper,L+block-1);
        std::fill(ok.begin(),ok.end(),1);
        for(U q:small){
            if(q*q>high)break;
            U a=std::max(q*q,(L+q-1)/q*q);
            if(!(a&1))a+=q;
            for(U i=(a-L)/2;i<block/2;i+=q)ok[i]=0;
        }
        for(U p=L;p<=high;p+=2){
            if(!ok[(p-L)/2])continue;
            ++count;
            Mod m(p);
            std::array<U,N> x,y;
            for(int i=0;i<N;++i){x[i]=m.from(X[i]);y[i]=m.from(Y[i]);}
            Point a;
            for(int d:action){
                if(!d)a.twice(m);
                else{
                    int k=std::abs(d)-1;
                    a.plus(m,x[k],d>0?y[k]:m.sub(0,y[k]));
                }
            }
            if(!a.z||!a.x){
                std::cout<<"HIT "<<p<<' '<<count<<' '<<(a.z?"x":"z")<<std::endl;
                return 1;
            }
        }
        ++groups;
        if(groups%512==0||high>=upper-1){
            auto elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-start);
            std::cerr<<"through "<<high<<" primes "<<count<<" seconds "<<elapsed.count()<<'\n';
        }
    }
    std::cout<<"PASS "<<lower<<' '<<upper<<' '<<count<<std::endl;
}
