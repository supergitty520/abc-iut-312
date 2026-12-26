// Read rational_cases.py's exact ranges. Write r,s,t with 5*W <= 1.
// W and its local factors are defined in RATIONAL.md.
// Use an integer verification and correction after the sqrt approximation.
#include <array>
#include <cstdint>
#include <iostream>
#include <cmath>
#include <numeric>
#include <vector>

using word=std::uint64_t;
using row=std::array<word,3>;
constexpr word max_bound = 1000000000000000000ULL;
constexpr unsigned max_y = 200000;
std::array<bool,256> square8{};
std::array<bool,63*65> square_odd{};
std::vector<unsigned> primes;

bool square(word n) {
    if (!square8[n%256] || !square_odd[n%square_odd.size()]) return false;
    word a=static_cast<word>(std::sqrt(static_cast<double>(n)));
    while (a*a>n) --a;
    while ((a+1)*(a+1)<=n) ++a;
    return a*a==n;
}

bool residual(word s, unsigned limit) {
    // s is positive. The product of primes >=5 occurring to odd exponent
    // must be <= limit. Any part above the trial range must be a square.
    s >>= __builtin_ctzll(s);
    while (s%3==0) s/=3;
    for (const auto p : primes) {
        if (p>limit) break;
        if (s%p) continue;
        bool odd=false;
        do {s/=p; odd=!odd;} while (s%p==0);
        if (odd) limit/=p;
    }
    return square(s);
}

int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);
    for (word i=0;i<square8.size();++i) square8[i*i%square8.size()]=true;
    for (word i=0;i<square_odd.size();++i) square_odd[i*i%square_odd.size()]=true;
    std::vector<bool> composite(max_y+1);
    for (word p=2;p<=max_y;++p) {
        if (composite[p]) continue;
        if (p>=5) primes.push_back(p);
        for (word j=p*p;j<=max_y;j+=p) composite[j]=true;
    }
    word bound,t,r0,zmax,ylim;
    if (!(std::cin>>bound) || bound<1 || bound>max_bound) return 2;
    word processed=0, ranges=0;
    std::vector<row> candidates;
    while (std::cin>>t>>r0>>zmax>>ylim) {
        if (t==0) {
            if (r0 || zmax!=ranges || ylim!=processed) return 3;
            std::cerr << "verified ranges " << ranges << " z " << processed
                      << " candidates " << candidates.size() << '\n';
            for (const auto& r:candidates)
                std::cout << r[0] << ' ' << r[1] << ' ' << r[2] << '\n';
            return 0;
        }
        if (t>bound || r0<1 || r0>bound || ylim<1 || ylim>max_y ||
            zmax<1 || zmax>1000000 || r0>bound/(zmax*zmax*zmax)) return 4;
        ++ranges;
        processed+=zmax;
        const unsigned y = static_cast<unsigned>(ylim);
        // Early exclusions only: the final gcd is always checked.
        const word step=(t%2==0 ? 2 : 1);
        for (word z=1; z<=zmax; z+=step) {
            if (t%3==0 && z%3==0) continue;
            const word r=r0*z*z*z;
            const word s1=r+t, s2=r<t?t-r:r-t;
            if (s1<=bound && residual(s1,y) && std::gcd(r,t)==1)
                candidates.push_back({r,s1,t});
            if (s2 && residual(s2,y) && std::gcd(r,t)==1)
                candidates.push_back({r,s2,t});
        }
    }
    return 5;
}
