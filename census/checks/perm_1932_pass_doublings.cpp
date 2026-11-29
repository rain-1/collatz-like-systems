// Exact pass counts for the 1932 orbit of 8.
// g++ -O3 -std=c++17 perm_1932_pass_doublings.cpp -lgmpxx -lgmp -o /tmp/perm8
// /tmp/perm8 16   # end at 10,000 * 2^16
#include "perm_1932_forward.hpp"
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <limits>
#include <string>
#include <vector>

using Count = std::int64_t;
constexpr unsigned horizon = 128;
constexpr unsigned group = 10000;
constexpr unsigned batch = 128 * group;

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
