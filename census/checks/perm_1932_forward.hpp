#pragma once

#include <gmpxx.h>
#include <map>
#include <vector>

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
