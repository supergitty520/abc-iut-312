// Cross-check for raw_support.py. No common field or point code with
// wide_support.cpp. Ordinary residues with reciprocal-based reduction,
// homogeneous plane coordinates and unsigned binary expansions.
// Input is a prime interval, 17 weighted triples x y z, and 17 integers.
#include <algorithm>
#include <array>
#include <chrono>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string>
#include <vector>

using U=std::uint64_t;
using W=unsigned __int128;
using S=__int128;
constexpr int N=17;

static S read_int(){
    std::string input;
    if(!(std::cin>>input)||input.empty()||input.size()>34)std::exit(3);
    bool minus=input[0]=='-';
    S out=0;
    for(unsigned int j=minus;j<input.size();++j){
        if(input[j]<'0'||input[j]>'9')std::exit(3);
        out=out*10+input[j]-'0';
    }
    return minus?-out:out;
}
struct Ring{
    const U p,rec;
    const unsigned shift;
    explicit Ring(U m,unsigned j):p(m),rec(U((W(1)<<(64+j))/m)+1),shift(j){}
    inline U add(U a,U b)const{return a+b>=p?a+b-p:a+b;}
    inline U sub(U a,U b)const{return a>=b?a-b:a+p-b;}
    inline U mul(U a,U b)const{
        // rec = ceil(2^(64+shift)/p) with 2^shift < p < 2^(shift+1).
        // The loss from shifting w down is <p. The excess from rounding
        // rec up is <2p/2^64 in the quotient. Correct in either direction.
        W w=W(a)*b;
        U q=U((W(U(w>>shift))*rec)>>64);
        U v=U(w)-q*p;
        if(v>=p){
            if(v>=2*p)return v+p; // negative residue wrapped in uint64_t
            return v-p;
        }
        return v;
    }
    inline U sq(U a)const{return mul(a,a);}
    inline U times2(U a)const{return add(a,a);}
    inline U from(S a)const{
        W b=W(a<0?-a:a);
        U c=U(b%p);
        return a<0&&c?p-c:c;
    }
};

struct Coordinates{
    U x=0,y=1,z=0; // affine coordinates are (x/z,y/z)
    inline void combine(const Ring& m,U h,U t,U other){
        U h2=m.sq(h),h3=m.mul(h,h2);
        U a=m.sub(m.mul(z,m.sq(t)),m.mul(h2,m.add(x,other)));
        U b=m.sub(m.mul(t,m.sub(m.mul(h2,x),a)),m.mul(y,h3));
        x=m.mul(a,h);y=b;z=m.mul(h3,z);
    }
    inline void twice(const Ring& m){
        if(!y||!z){*this=Coordinates();return;}
        U x2=m.sq(x);
        combine(m,m.times2(m.mul(y,z)),m.add(m.times2(x2),x2),x);
    }
    inline void plus(const Ring& m,U a,U b){
        if(!z){x=a;y=b;z=1;return;}
        U ax=m.mul(a,z),h=m.sub(ax,x),t=m.sub(m.mul(b,z),y);
        if(h)combine(m,h,t,ax);
        else if(!t)twice(m);
        else *this=Coordinates();
    }
};

struct InputPoint{
    S a,b;
    U d;
    std::vector<U> coeff;
    void read(){
        a=read_int();b=read_int();d=U(read_int());
        if(d==0||d>1000)std::exit(4);
        coeff.resize(d);
        for(U r=0;r<d;++r)for(U i=0;i<d;++i)if((r*i+1)%d==0){coeff[r]=i;break;}
    }
    void fill(const Ring& m,U& x,U& y)const{
        x=m.from(a);
        y=m.from(b);
        if(d!=1){
            U inverse=(coeff[m.p%d]*m.p+1)/d;
            U t=m.sq(inverse);
            x=m.mul(x,t);
            y=m.mul(m.mul(y,t),inverse);
        }
    }
};

int main(){
    U low,high;
    if(!(std::cin>>low>>high)||low<1001||high<low||high>150000000000ULL)return 1;
    std::array<InputPoint,N> input;
    for(auto& pt:input)pt.read();
    std::array<int,N> scalar;
    for(int k=0;k<N;++k){
        if(!(std::cin>>scalar[k])||scalar[k]<-100000||scalar[k]>100000)return 2;
        if(scalar[k]<0){scalar[k]*=-1;input[k].b=-input[k].b;}
    }
    std::vector<int> ops;
    for(int bit=17;bit>=0;--bit){
        if(!ops.empty())ops.push_back(N);
        for(int k=0;k<N;++k)if((scalar[k]>>bit)&1)ops.push_back(k);
    }
    if(ops.empty())return 3;
    U lim=1;while(lim*lim<=high)++lim;
    std::vector<bool> nonprime(lim+1);
    std::vector<U> divisors;
    for(U q=2;q<=lim;++q){
        if(nonprime[q])continue;
        divisors.push_back(q);
        for(U k=q*q;k<=lim;k+=q)nonprime[k]=true;
    }
    constexpr U step=1000000;
    const auto begin=std::chrono::steady_clock::now();
    U checked=0;
    for(U L=low;L<=high;L+=step){
        U H=std::min(high+1,L+step);
        std::vector<unsigned char> excluded(H-L);
        for(U q:divisors){
            if(q*q>=H)break;
            U start=q*q>=L?q*q:L+(q-L%q)%q;
            for(U a=start;a<H;a+=q)excluded[a-L]=1;
        }
        for(U p=L;p<H;++p){
            if(excluded[p-L])continue;
            unsigned j=63-__builtin_clzll(p);
            Ring m(p,j);
            U x[N],y[N];
            for(int k=0;k<N;++k)input[k].fill(m,x[k],y[k]);
            Coordinates T;
            for(int k:ops){
                if(k==N)T.twice(m);
                else T.plus(m,x[k],y[k]);
            }
            ++checked;
            if(!T.x||!T.z){
                std::cout<<"FOUND "<<p<<' '<<(T.z?"zero":"pole")<<' '<<checked<<std::endl;
                return 10;
            }
            // Verify the projective equation at each prime, including
            // comparison to a source point with denominator one.
            U c=m.sub(m.sq(y[0]),m.mul(x[0],m.sq(x[0])));
            if(m.mul(m.sq(T.y),T.z)!=m.add(m.mul(T.x,m.sq(T.x)),m.mul(c,m.mul(T.z,m.sq(T.z))))){
                std::cout<<"Invalid point at "<<p<<std::endl;return 11;
            }
        }
        if((L-low)%1000000000==999000000||H>high){
            double elapsed=std::chrono::duration<double>(std::chrono::steady_clock::now()-begin).count();
            std::cerr<<H-1<<", checked "<<checked<<", elapsed "<<elapsed<<'\n';
        }
    }
    std::cout<<"OK "<<low<<' '<<high<<' '<<checked<<std::endl;
}
