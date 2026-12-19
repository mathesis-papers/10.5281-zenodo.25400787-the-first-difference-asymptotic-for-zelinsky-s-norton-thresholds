"""Check consecutive prime-product thresholds on a fixed finite domain."""

from math import isqrt


def primes_through(limit):
    candidates = bytearray(b'\x01') * (limit + 1)
    candidates[:2] = b'\x00\x00'
    for divisor in range(2, isqrt(limit) + 1):
        if candidates[divisor]:
            start = divisor * divisor
            candidates[start::divisor] = b'\x00' * ((limit - start) // divisor + 1)
    return [index for index, prime in enumerate(candidates) if prime]


def threshold(primes, start, target_num, target_den):
    numerator = denominator = 1
    for end in range(start, len(primes)):
        prime = primes[end]
        below = numerator * target_den <= denominator * target_num
        numerator *= prime
        denominator *= prime - 1
        if numerator * target_den > denominator * target_num:
            if not below:
                raise ArithmeticError('Preceding product exceeds target')
            return end - start + 1, end
    raise ArithmeticError('No threshold crossing within the sieve domain')


def main():
    primes = primes_through(100_000)
    for target_num, target_den, count in [(3, 2, 40), (2, 1, 40), (3, 1, 12)]:
        bounds = [threshold(primes, start, target_num, target_den)
                  for start in range(count + 1)]
        differences = [right[0] - left[0] for left, right in zip(bounds, bounds[1:])]
        if any(right[1] <= left[1] for left, right in zip(bounds, bounds[1:])):
            raise ArithmeticError('Endpoints not strictly increasing')
        print(f'alpha={target_num}/{target_den}; thresholds n=1..{count + 1}; '
              f'first differences n=1..{count}; largest crossing prime={primes[bounds[-1][1]]}')
        print('first differences:', ', '.join(map(str, differences)))

    lengths = (2, 3, 7, 15, 27, 41, 62, 85, 115, 150)
    terminal_primes = (3, 7, 23, 61, 127, 199, 337, 479, 677, 937)
    crossings = [threshold(primes, start, 2, 1) for start in range(len(lengths))]
    if tuple(length for length, endpoint in crossings) != lengths:
        raise ArithmeticError('Threshold lengths do not match A001276')
    if tuple(primes[endpoint] for length, endpoint in crossings) != terminal_primes:
        raise ArithmeticError('Terminal primes do not match A001275')
    print('alpha=2; starting primes n=1..10:', ', '.join(map(str, primes[:10])))
    print('alpha=2; threshold lengths n=1..10:', ', '.join(map(str, lengths)))
    print('alpha=2; terminal primes n=1..10:', ', '.join(map(str, terminal_primes)))

    for index, expected, lengths in [(43, 0, (3900, 4112, 4324)),
                                     (47, -2, (4775, 5016, 5255))]:
        actual = tuple(threshold(primes, start, 2, 1)[0]
                       for start in range(index - 2, index + 1))
        second = actual[2] + actual[0] - 2 * actual[1]
        if actual != lengths or second != expected:
            raise ArithmeticError('Second-difference certificate does not match')
        print(f'alpha=2; n={index}; consecutive thresholds={actual}; f_2(n)={second}')
    later_gap = primes[46] - primes[45]
    earlier_gap = primes[30] - primes[29]
    if (later_gap, earlier_gap) != (12, 14):
        raise ArithmeticError('Prime-gap certificate does not match')
    print(f'p_47-p_46={later_gap}; p_31-p_30={earlier_gap}')


if __name__ == '__main__':
    main()
