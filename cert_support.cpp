// Independent verification of the prime support of a Mordell point.
// Homogeneous plane coordinates x=X/Z, y=Y/Z. This does not use
// point_sieve.cpp (which uses Jacobian coordinates and unsigned bits).
// g++ or clang++ with unsigned __int128, C++17.
#include <array>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>
#include <algorithm>

using u32=std::uint32_t;
using u64=std::uint64_t;
using u128=unsigned __int128;
using s128=__int128;
constexpr int n=17;
constexpr u32 block=1u<<20;
static u32 p;
inline u32 prod(u32 a,u32 b){return (u64(a)*b)%p;}
inline u32 sum(u32 a,u32 b){return a+b>=p?a+b-p:a+b;}
inline u32 diff(u32 a,u32 b){return a>=b?a-b:a+p-b;}
inline u32 times2(u32 a){return sum(a,a);}
inline u32 reduce(s128 v){return (v%p+p)%p;}
inline u32 cube(u32 a){return prod(prod(a,a),a);}
inline u32 sq(u32 a){return prod(a,a);}

struct Point{
    u32 x=0,y=1,z=0;
    // H,R describe the slope R/H. t is x2*Z.
    void line(u32 h,u32 r,u32 t){
        u32 h2=sq(h);
        u32 h3=prod(h,h2);
        u32 a=diff(prod(sq(r),z),prod(h2,sum(x,t)));
        y=diff(prod(r,diff(prod(h2,x),a)),prod(h3,y));
        x=prod(h,a);
        z=prod(h3,z);
    }
    void twice(){
        if(!z||!y){ *this=Point();return; }
        u32 s=sq(x);
        line(times2(prod(y,z)),sum(s,times2(s)),x);
    }
    void add(u32 u,u32 v){
        if(!z){ x=u;y=v;z=1;return; }
        u32 t=prod(u,z),h=diff(t,x),r=diff(prod(v,z),y);
        if(h){line(h,r,t);return;}
        if(!r)twice();
        else *this=Point();
    }
    bool valid(u32 B)const{
        return prod(sq(y),z)==sum(cube(x),prod(B,cube(z))) && (x||y||z);
    }
};
s128 read_int(){
    std::string s;
    if(!(std::cin>>s)||s.empty()||s.size()>36)std::exit(5);
    s128 a=0;
    for(std::size_t i=(s[0]=='-');i<s.size();++i){
        if(s[i]<'0'||s[i]>'9')std::exit(6);
        a=a*10+(s[i]-'0');
    }
    return s[0]=='-'?-a:a;
}
int main(){
    u32 lo,hi;
    if(!(std::cin>>lo>>hi)||lo<5||hi<lo||hi>2000000000u)return 2;
    const s128 B=read_int();
    std::array<s128,n> A,C;
    for(int i=0;i<n;++i){A[i]=read_int();C[i]=read_int();}
    std::array<std::vector<int>,32> columns;
    for(int i=0;i<n;++i){
        int k;
        if(!(std::cin>>k)||k>100000000||k< -100000000)return 3;
        int t=0;
        while(k){
            if(k%2){
                int d=2-((k%4+4)%4);
                columns.at(t).push_back((i+1)*d);
                k-=d;
            }
            k/=2;
            ++t;
        }
    }
    std::vector<u32> small;
    for(u32 r=2;r*r<=hi;++r){
        bool prime=true;
        for(auto q:small){if(q*q>r)break;if(r%q==0){prime=false;break;}}
        if(prime)small.push_back(r);
    }
    u64 count=0;
    std::array<u32,n> X,Y;
    for(u32 L=lo;L<=hi;L+=block){
        u32 U=std::min(L+block-1,hi);
        std::vector<unsigned char> candidate(U-L+1,1);
        for(u32 q:small){
            if(q*q>U)break;
            for(u32 t=std::max(q*q,((L+q-1)/q)*q);t<=U;t+=q)candidate[t-L]=0;
        }
        for(p=L;p<=U;++p)if(candidate[p-L]){
            ++count;
            for(int i=0;i<n;++i){X[i]=reduce(A[i]);Y[i]=reduce(C[i]);}
            Point R;
            for(auto j=columns.rbegin();j!=columns.rend();++j){
                R.twice();
                for(int item:*j){
                    int k=std::abs(item)-1;
                    R.add(X[k],item>0?Y[k]:diff(0,Y[k]));
                }
            }
            if(!R.valid(reduce(B))){std::cerr<<"invalid "<<p<<'\n';return 4;}
            if(!R.z){std::cerr<<"divisor "<<p<<'\n';return 1;}
        }
        if((L-lo)/block%128==127)std::cerr<<"through "<<U<<", "<<count<<" primes\n";
    }
    std::cout<<count<<'\n';
}
