// Run via perm_1932_kernel_sieve.py, which certifies the bounds used here.
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>

using Word = std::uint64_t;
using Wide = unsigned __int128;
using Signed = std::int64_t;

constexpr Word gap_limit = 1'000'000'000'000'000ULL;
constexpr Word split = Word{1} << 27;
constexpr Word x_limit = Word{1} << 57;
constexpr Word p = 53'715'833, q = 85'137'581, p_inverse = 17'087'915;
constexpr Word slope_floor = 56'941'470;  // floor(2^54 (p - q log_3 2))
static_assert((p * p_inverse) % q == 1);

Wide power(Wide base, Word exponent) {
    Wide result = 1;
    while (exponent) {
        if (exponent & 1) result *= base;
        base *= base;
        exponent >>= 1;
    }
    return result;
}

// All unsigned products in the modular tests wrap modulo 2^64 or 2^128.
struct LogBaseNine {
    std::array<Word, 61> factors{};
    LogBaseNine() {
        factors[0] = 9;
        for (unsigned j = 1; j < factors.size(); ++j)
            factors[j] = factors[j - 1] * factors[j - 1];
    }
    // Return the least z for which residue * 9^z equals 1 modulo 2^64.
    Word cancelling_exponent(Word residue) const {
        assert((residue & 7) == 1);
        Word z = 0;
        for (unsigned j = 0; j < factors.size(); ++j) {
            if ((residue >> (j + 3)) & 1) {
                residue *= factors[j];
                z |= Word{1} << j;
            }
        }
        assert(residue == 1);
        return z;
    }
};

Word small_kernel_candidates() {
    const LogBaseNine logarithm;
    Word inputs = 0, candidates = 0;
    for (Word u = 1; u <= split / 4; u += 2) {
        if (u % 3 == 0) continue;
        ++inputs;
        const bool minus = u % 3 == 1;
        const Word y = minus ? 4 * u - 1 : 4 * u + 1;
        Word residue = minus ? 3 * y : Word{0} - 3 * y;
        if ((residue & 7) != 1) continue;
        const Word ell = 2 * logarithm.cancelling_exponent(residue) + 1;
        if (ell >= gap_limit) continue;
        const Wide target = minus ? Wide{1} : ~Wide{0};
        if (power(3, ell) * y == target) {
            ++candidates;
            std::cout << "Small candidate u=" << u << " l=" << ell << '\n';
        }
    }
    std::cout << "Small range: " << inputs << " kernels, " << candidates
              << " candidates after modulus 2^128.\n";
    return candidates;
}

// Byte tables evaluate 3^(-ell) modulo 2^128 in at most seven multiplications.
struct InversePowers {
    std::array<std::array<Wide, 256>, 7> table{};
    InversePowers() {
        Wide base = (~Wide{0} / 3) * 2 + 1;
        for (auto& row : table) {
            row[0] = 1;
            for (unsigned i = 1; i < row.size(); ++i) row[i] = row[i-1] * base;
            base = row.back() * base;
        }
    }
    Wide operator()(Word ell) const {
        Wide result = 1;
        for (const auto& row : table) {
            result *= row[ell & 255];
            ell >>= 8;
        }
        return result;
    }
};

Word large_kernel_candidates() {
    const InversePowers inverse_power;
    Word pairs = 0, candidates = 0;
    for (Word base = 0; base < gap_limit; base += q) {
        const Signed center = static_cast<Signed>((Wide{base} * slope_floor) >> 54);
        for (Signed h = center - 2; h <= center + 4; ++h) {
            const Word remainder = static_cast<Word>(h + static_cast<Signed>(q)) % q;
            const Word k = base + remainder * p_inverse % q;
            if (k < 128 || k >= gap_limit || !(k & 1)) continue;
            const __int128 numerator = static_cast<__int128>(p) * k - h;
            const Word ell = static_cast<Word>(numerator / q);
            if (!ell || !(ell & 1) || ell > k) continue;
            ++pairs;
            const Wide residue = 1 + inverse_power(ell);
            for (Wide x : {residue, Wide{0} - residue}) {
                if (x > split && x < x_limit) {
                    ++candidates;
                    std::cout << "Large candidate X=" << static_cast<Word>(x)
                              << " k=" << k << " l=" << ell << '\n';
                }
            }
        }
    }
    std::cout << "Large range: " << pairs << " exponent pairs tested, "
              << candidates << " candidates after modulus 2^128.\n";
    return candidates;
}

void check_arithmetic() {
    const LogBaseNine logarithm;
    const InversePowers inverse_power;
    for (Word ell : std::array<Word, 6>{1, 3, 127, 129, 53715833, gap_limit - 1}) {
        const Wide inverse = inverse_power(ell);
        assert(power(3, ell) * inverse == 1);
        // Plant a solution to the small-kernel congruence with known exponent.
        assert(logarithm.cancelling_exponent(static_cast<Word>(3 * inverse))
               == (ell - 1) / 2);
    }
    // Exercise block recovery on known close odd/odd approximants, including
    // one near the upper end of the gap range.
    for (auto pair : {std::array<Word, 2>{q, p}, {766512153894657, 483615324366283}}) {
        const Word k = pair[0], ell = pair[1], base = k - k % q;
        const Signed center = static_cast<Signed>((Wide{base} * slope_floor) >> 54);
        const Signed h = static_cast<Signed>(static_cast<__int128>(p) * k
                                             - static_cast<__int128>(q) * ell);
        assert(h >= center - 2 && h <= center + 4);
        assert(base + (static_cast<Word>(h + static_cast<Signed>(q)) % q)
                      * p_inverse % q == k);
    }
}

int main() {
    check_arithmetic();
    const Word small = small_kernel_candidates();
    const Word large = large_kernel_candidates();
    return (small || large) ? 1 : 0;
}
