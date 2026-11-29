// Exact pass counts for the 1932 orbit of 8.
// g++ -O3 -std=c++17 perm_1932_pass_doublings.cpp -lgmpxx -lgmp -o /tmp/perm8
// /tmp/perm8 16   # end at 10,000 * 2^16
#include <gmpxx.h>
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <map>
#include <string>
#include <vector>

using Count = std::int64_t;
constexpr unsigned horizon = 128;
constexpr unsigned group = 10000;
constexpr unsigned batch = 128 * group;

class Orbit {
    std::map<unsigned, mpz_class> powers;
public:
    // Emit the exact fall mask and update x to T^n(x). The return value is
    // the exponent in the multiplier numerator of these n branches.
    unsigned advance(mpz_class& x, unsigned n, std::vector<unsigned char>& falls) {
        auto [power, inserted] = powers.try_emplace(n);
        if (inserted) mpz_ui_pow_ui(power->second.get_mpz_t(), 3, n);
        mpz_class quotient;
        if (x >= power->second) {
            mpz_class remainder;
            mpz_tdiv_qr(quotient.get_mpz_t(), remainder.get_mpz_t(),
                        x.get_mpz_t(), power->second.get_mpz_t());
            x.swap(remainder);
        }

        unsigned exponent = 0;
        if (n <= 24) {
            static_assert(sizeof(unsigned long) >= 8, "64-bit unsigned long required");
            unsigned long v = x.get_ui();  // v < 3^n; all n images stay below 4^n.
            for (unsigned i = 0; i < n; ++i) {
                const unsigned digit = v % 3;
                falls.push_back(digit == 0);
                if (digit == 0) {
                    v = 2 * (v / 3);
                    ++exponent;
                } else {
                    v = 4 * (v / 3) + (digit == 1 ? 1 : 3);
                    exponent += 2;
                }
            }
            x = v;
        } else {
            exponent = advance(x, n / 2, falls);
            exponent += advance(x, n - n / 2, falls);
        }

        // T^n(3^n*q+r) = 2^exponent*q + T^n(r).
        if (quotient != 0) {
            mpz_mul_2exp(quotient.get_mpz_t(), quotient.get_mpz_t(), exponent);
            x += quotient;
        }
        return exponent;
    }
};

bool passes(const unsigned char* falls) {
    int score = 0;
    for (unsigned j = 0; j < horizon; ++j) {
        score += falls[j] ? 5 : -3;
        if (score <= 0) return false;
    }
    return true;
}

int main(int argc, char** argv) {
    const std::string arg = argc == 2 ? argv[1] : "16";
    if (argc > 2 || arg.size() > 2 || arg.empty() ||
        arg.find_first_not_of("0123456789") != std::string::npos ||
        std::stoi(arg) > 18) {
        std::cerr << "Usage: perm8 [doublings from 10,000, 0..18]\n";
        return 2;
    }
    const Count limit = Count(group) << std::stoi(arg);
    Orbit orbit;
    mpz_class x = 8;
    std::vector<unsigned char> falls;
    falls.reserve(batch + horizon - 1);
    orbit.advance(x, horizon - 1, falls);
    Count done = 0, total = 0, last_total = 0, checkpoint = group;
    Count peak_count = 0, peak_length = 1, group_passes = 0;
    Count adjacent_pairs = 0, group_square_sum = 0;
    bool last_pass = false;
    std::array<Count, group> prefix_history{};
    Count largest_window = 0, window_end = 0, max_prior_balance = 0;
    Count smallest_margin = std::numeric_limits<Count>::max();
    std::vector<unsigned> group_counts;
    std::cout << "prefix passes added\n";
    while (done < limit) {
        const unsigned length = std::min<Count>(batch, limit - done);
        orbit.advance(x, length, falls);
        for (unsigned i = 0; i < length; ++i) {
            const bool pass = passes(falls.data() + i);
            adjacent_pairs += pass && last_pass;
            last_pass = pass;
            total += pass;
            group_passes += pass;
            ++done;
            Count& slot = prefix_history[done % group];
            const Count prior_total = slot;
            slot = total;
            if (done >= group) {
                const Count recent = total - prior_total;
                if (recent > largest_window) {
                    largest_window = recent;
                    window_end = done;
                }
                // For [a,b), the cutoff holds iff balance(b) >= balance(a).
                max_prior_balance = std::max(max_prior_balance, 8*(done-group)-125*prior_total);
                smallest_margin = std::min(smallest_margin, 8*done-125*total-max_prior_balance);
            }
            if (done >= group && total * peak_length > peak_count * done) {
                peak_count = total;
                peak_length = done;
            }
            if (done % group == 0) {
                group_counts.push_back(group_passes);
                group_square_sum += group_passes * group_passes;
                group_passes = 0;
            }
            if (done == checkpoint) {
                std::cout << done << ' ' << total << ' ' << total-last_total << std::endl;
                last_total = total;
                checkpoint *= 2;
            }
        }
        falls.erase(falls.begin(), falls.begin() + length);
    }
    std::sort(group_counts.begin(), group_counts.end());
    std::cout << "peak since 10000: " << peak_count << '/' << peak_length
              << "\naligned 10000-position blocks (min, p05, median, p95, max):";
    for (unsigned p : {0U, 5U, 50U, 95U, 100U}) {
        const size_t rank = std::max<size_t>(1, (p*group_counts.size()+99)/100);
        std::cout << ' ' << group_counts[rank-1];
    }
    std::cout << "\nsum of squared block counts: " << group_square_sum
              << "\nmaximum sliding 10000-position count and first exclusive end: "
              << largest_window << ' ' << window_end
              << "\nleast 8*length-125*passes on intervals of length >=10000: " << smallest_margin
              << "\nconsecutive passing pairs: " << adjacent_pairs << '/' << total-last_pass
              << '\n';
    return 0;
}
