// Verify a forward 1932 orbit by reversing its batches and counting pass windows
// from the recovered digits. Build as for perm_1932_pass_doublings.cpp.
#include "perm_1932_forward.hpp"
#include <algorithm>
#include <array>
#include <cstdint>
#include <deque>
#include <iostream>
#include <map>
#include <stdexcept>
#include <string>
#include <vector>

using Count = std::int64_t;
constexpr unsigned horizon = 128;

Count bits(const mpz_class& x) {
    return mpz_sizeinbase(x.get_mpz_t(), 2);
}

class InverseOrbit {
    std::map<unsigned, mpz_class> powers;
public:
    // Append the forward branch digits in reverse order. The return value is
    // the number of binary digits consumed by the inverse steps.
    unsigned rewind(mpz_class& y, unsigned n, std::vector<unsigned char>& digits) {
        mpz_class high;
        if (bits(y) > 2*n) {
            mpz_fdiv_q_2exp(high.get_mpz_t(), y.get_mpz_t(), 2*n);
            mpz_fdiv_r_2exp(y.get_mpz_t(), y.get_mpz_t(), 2*n);
        }

        unsigned used = 0;
        if (n <= 20) {
            // Start below 2^(2n) and increase by at most 3/2 per step.
            static_assert(sizeof(unsigned long) >= 8);
            unsigned long low = y.get_ui();
            for (unsigned i = 0; i < n; ++i) {
                if (low % 2 == 0) {
                    digits.push_back(0);
                    low = 3*(low/2);
                    ++used;
                } else {
                    const unsigned digit = low % 4 == 1 ? 1 : 2;
                    digits.push_back(digit);
                    low = 3*(low/4) + digit;
                    used += 2;
                }
            }
            y = low;
        } else {
            used = rewind(y, n/2, digits);
            used += rewind(y, n-n/2, digits);
        }

        // The subtracted high part was divisible by 2^(2n), so follows
        // exactly the same inverse branches and acquires factor 3^n/2^used.
        if (high != 0) {
            auto [power, fresh] = powers.try_emplace(n);
            if (fresh) mpz_ui_pow_ui(power->second.get_mpz_t(), 3, n);
            high <<= 2*n-used;
            y += power->second * high;
        }
        return used;
    }
};

struct BranchCounts {
    int first = -1, last = -1;
    Count changes = 0, falls = 0;
    void add(int digit) {
        if (first == -1) first = digit;
        if (last != -1 && last != digit) ++changes;
        last = digit;
        falls += digit == 0;
    }
};

class PassAudit {
    struct Point { Count index, score; };
    std::deque<Point> minima;
    std::array<Count, horizon + 1> history{};
    Count steps = 0, score = 0, balance = 0, checkpoint = 10000;
public:
    Count positions = 0, passes = 0, least_balance = 0;
    BranchCounts branches;
    void add(unsigned digit) {
        branches.add(digit);
        ++steps;
        score += digit == 0 ? 5 : -3;
        history[steps % history.size()] = score;
        // The window [steps-127, steps] must have every score strictly
        // larger than the one at steps-128. Equal values do not pass.
        while (!minima.empty() && minima.front().index <= steps-horizon) minima.pop_front();
        while (!minima.empty() && minima.back().score >= score) minima.pop_back();
        minima.push_back({steps, score});
        if (steps < horizon) return;
        const bool pass = minima.front().score > history[(steps-horizon) % history.size()];
        ++positions;
        passes += pass;
        balance += 8-125*pass;
        least_balance = std::min(least_balance, balance);
        if (positions == checkpoint) {
            std::cout << "prefix " << positions << " passes " << passes << std::endl;
            checkpoint *= 2;
        }
    }
};

int main(int argc, char** argv) {
    const std::string arg = argc == 2 ? argv[1] : "18";
    if (argc > 2 || arg.empty() || arg.size() > 2 ||
        arg.find_first_not_of("0123456789") != std::string::npos || std::stoi(arg) > 18) {
        std::cerr << "Usage: perm8_audit [doublings from 10,000, 0..18]\n";
        return 2;
    }
    const Count n = Count(10000) << std::stoi(arg);
    const Count m = n + horizon - 1;
    Orbit forward;
    InverseOrbit inverse;
    PassAudit audit;
    mpz_class x = 8;
    std::vector<unsigned char> falls, reversed;
    Count done = 0;
    while (done < m) {
        // For length > 1 the starting height has at least length+5 bits.
        // Since T(z) >= z/2, every intermediate value then exceeds 8.
        // In one-step batches we check the exact endpoint below.
        const Count safe_length = std::max<Count>(1, bits(x)-5);
        const unsigned length = std::min({m-done, safe_length, Count(1) << 23});
        const mpz_class start = x;
        falls.clear();
        reversed.clear();
        forward.advance(x, length, falls);
        mpz_class recovered = x;
        inverse.rewind(recovered, length, reversed);
        if (recovered != start || reversed.size() != length || falls.size() != length)
            throw std::runtime_error("inverse batch failed to recover its start or length");
        if (x <= 8) throw std::runtime_error("forward segment reached 8 or below");
        for (unsigned i = 0; i < length; ++i) {
            const unsigned digit = reversed[length-1-i];
            if (falls[i] != (digit == 0)) throw std::runtime_error("fall-mask disagreement");
            audit.add(digit);
        }
        done += length;
    }
    if (audit.positions != n) throw std::runtime_error("wrong number of completed windows");
    const Count forward_bits = bits(x);
    std::cout << "forward steps " << m << " endpoint bits " << forward_bits
              << " falls " << audit.branches.falls << " changes " << audit.branches.changes
              << "\nminimum prefix balance (including empty) " << audit.least_balance
              << std::endl;

    // Independently rebuild the negative-time arm. An inverse step is <= 2z,
    // so its bit length can increase by at most one per step.
    const Count back = std::min(n, Count(150000000));
    Count max_back_bits = bits(mpz_class(8));
    BranchCounts past;
    x = 8;
    for (Count j = 0; j < back;) {
        const unsigned length = std::min<Count>(1 << 19, back-j);
        max_back_bits = std::max(max_back_bits, bits(x)+length);
        reversed.clear();
        inverse.rewind(x, length, reversed);
        for (unsigned digit : reversed) past.add(digit);
        j += length;
    }
    std::cout << "backward steps " << back << " endpoint bits " << bits(x)
              << " falls " << past.falls << " changes " << past.changes
              << " all bit lengths at most " << max_back_bits << '\n';
    const Count pass_bound = 1 + 125*(n-audit.passes)/117;
    std::cout << "period lower bound from passes " << pass_bound << '\n';
    if (forward_bits > max_back_bits) {
        // No equality x_m = x_{-j}, 0 <= j <= back. The missing t steps
        // on a putative lap obey x_{-back} >= (2/3)^t x_m.
        const Count gap = forward_bits-1-bits(x);
        const Count length_bound = m + back + 200*gap/117 + 1;
        const Count changes = past.changes + audit.branches.changes
                            + (past.first != audit.branches.first);
        std::cout << "two-sided period lower bound " << length_bound
                  << "\nconstant-branch runs at least " << changes << '\n';
    }
    return 0;
}
