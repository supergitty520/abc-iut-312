// Exhaustive small abc triples with c < limit. No external input files.
// c++ -std=c++17 -O3 abc_enumerate.cpp -o abc_enumerate
#include <algorithm>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <string>
#include <unordered_map>
#include <utility>
#include <vector>

using number = std::uint32_t;
using wide = std::uint64_t;
using pair_type = std::pair<number, number>;

// Sieve n/rad(n) by the extra prime powers, starting at p^2.
// Save memory by storing only values >255 in the additional map.
class Radicals {
    std::vector<std::uint8_t> repeated;
    std::unordered_map<number, number> large;
public:
    explicit Radicals(number limit): repeated(limit, 1) {
        std::vector<bool> composite(15000, false);
        for (wide p=2; p*p < limit; ++p) {
            if (composite[p]) continue;
            for (wide j=p*p; j < composite.size(); j+=p) composite[j]=true;
            for (wide q=p*p; q < limit; q*=p) {
                for (number j=static_cast<number>(q); j < limit; j+=q) {
                    if (repeated[j] == 0) large.at(j)*=p;
                    else if (repeated[j]*p > 255) {
                        large[j]=repeated[j]*p;
                        repeated[j]=0;
                    } else repeated[j]*=p;
                }
            }
        }
    }
    inline number operator()(number n) const {
        const number d=repeated[n];
        return n/(d ? d : large.at(n));
    }
};

int main(int argc, char **argv) {
    if (argc!=2) return 2;
    const auto input = std::stoull(argv[1]);
    if (input < 3 || input > 200000000) return 2;
    const number limit=static_cast<number>(input);
    Radicals rad(limit);
    std::vector<pair_type> small;
    for (number n=1; n<limit; ++n) {
        number r=rad(n);
        if (wide(r)*r < limit) small.push_back({r,n});
    }
    std::sort(small.begin(), small.end());
    std::vector<pair_type> triples;
    wide pairs=0;
    for (auto it=small.begin(); it!=small.end(); ++it) {
        const auto [x,u]=*it;
        if (wide(x)*x*x >= limit) break;
        for (auto jt=it+1; jt!=small.end(); ++jt) {
            const auto [y,v]=*jt;
            wide xy=wide(x)*y;
            if (xy*y >= limit) break;
            ++pairs;
            if (x>1 && std::gcd(x,y)!=1) continue;
            const number lo=std::min(u,v), hi=std::max(u,v);
            if (hi+lo < limit && xy*y < hi+lo) {
                number z=rad(hi+lo);
                if (y < z && xy*z < hi+lo) triples.emplace_back(hi+lo,lo);
            }
            if (xy*y < hi) {
                number z=rad(hi-lo);
                if (y < z && xy*z < hi) triples.emplace_back(hi,std::min(lo,hi-lo));
            }
        }
    }
    std::sort(triples.begin(),triples.end());
    if (std::adjacent_find(triples.begin(),triples.end())!=triples.end()) return 3;
    std::cerr << "limit " << limit << ", small inputs " << small.size()
              << ", pairs " << pairs << ", triples " << triples.size() << '\n';
    for (const auto& t: triples) std::cout << t.first << ' ' << t.second << '\n';
}
