import argparse
from fractions import Fraction
import json
from math import gcd, isqrt


THRESHOLDS = [(1, 1), (3, 2), (2, 1), (5, 2), (3, 1), (5, 1)]


def require(condition, statement, **context):
    if not condition:
        raise AssertionError(json.dumps({"statement": statement, **context}, sort_keys=True))


def divisor_lists(limit):
    divisors = [[] for _ in range(limit + 1)]
    for divisor in range(1, limit + 1):
        for multiple in range(divisor, limit + 1, divisor):
            divisors[multiple].append(divisor)
    return divisors


def split_blocks(divisors, numerator, denominator):
    blocks = []
    for divisor in divisors:
        if not blocks or denominator * divisor > numerator * blocks[-1][-1]:
            blocks.append([])
        blocks[-1].append(divisor)
    return blocks


def dense(divisors, numerator, denominator):
    return all(denominator * following <= numerator * previous
               for previous, following in zip(divisors, divisors[1:]))


def prime_divisors(number):
    candidate = 2
    while candidate * candidate <= number:
        if number % candidate == 0:
            yield candidate
            while number % candidate == 0:
                number //= candidate
        candidate += 1
    if number > 1:
        yield number


def verify(limit):
    divisors = divisor_lists(limit)
    blocks_checked = 0
    fibres_checked = 0
    for numerator, denominator in THRESHOLDS:
        density = [False] + [dense(divisors[number], numerator, denominator)
                             for number in range(1, limit + 1)]
        for number in range(1, limit + 1):
            blocks = split_blocks(divisors[number], numerator, denominator)
            lengths = [len(block) for block in blocks]
            factor = max(divisor for divisor in divisors[number] if density[divisor])
            complement = number // factor
            factor_count = len(divisors[factor])
            block_index = {divisor: index for index, block in enumerate(blocks) for divisor in block}
            context = {"n": number, "threshold": str(Fraction(numerator, denominator))}
            require(blocks[0] == divisors[factor], "first block is the dense divisor set", **context)
            require(lengths[0] == lengths[-1] == min(lengths) == factor_count,
                    "endpoint minimum", **context)
            require(lengths == lengths[::-1], "palindrome", **context)
            require(all(length % factor_count == 0 for length in lengths),
                    "dense-factor divisibility", **context)
            require(sum(lengths) == len(divisors[number]), "divisor partition", **context)
            require(gcd(*lengths) == factor_count, "greatest common divisor of lengths", **context)
            require(len(blocks) <= len(divisors[complement]), "block count bound", **context)
            central_pair = any(divisor * divisor <= number and
                               denominator * number <= numerator * divisor * divisor
                               for divisor in divisors[number])
            require((len(blocks) % 2 == 1) == central_pair, "central-pair parity criterion", **context)
            require(all(denominator * prime > numerator * factor for prime in prime_divisors(complement)),
                    "rough complement", **context)
            fibre_union = set()
            for multiplier in divisors[complement]:
                fibre = {multiplier * divisor for divisor in divisors[factor]}
                require(len(fibre) == factor_count, "fibre cardinality", **context)
                require(not fibre_union.intersection(fibre), "disjoint fibres", **context)
                require(all(divisor in block_index for divisor in fibre), "fibre divisors", **context)
                require(len({block_index[divisor] for divisor in fibre}) == 1,
                        "complete fibre in one block", **context)
                fibre_union.update(fibre)
                fibres_checked += 1
            require(fibre_union == set(divisors[number]), "full fibre partition", **context)
            for power in range(3):
                factor_sum = sum(divisor ** power for divisor in divisors[factor])
                for index, block in enumerate(blocks):
                    multipliers = [multiplier for multiplier in divisors[complement]
                                   if block_index[multiplier] == index]
                    require(sum(divisor ** power for divisor in block) ==
                            factor_sum * sum(multiplier ** power for multiplier in multipliers),
                            "weighted fibre factorization", power=power, **context)
                    require(sum(divisor ** power for divisor in block) >= factor_sum,
                            "first weighted minimum", power=power, **context)
            if numerator == 2 * denominator:
                exponent = 0
                odd_part = number
                while odd_part % 2 == 0:
                    exponent += 1
                    odd_part //= 2
                odd_counts = [sum(divisor % 2 for divisor in block) for block in blocks]
                require(all(length == (exponent + 1) * count for length, count in zip(lengths, odd_counts)),
                        "binary-fibre row identity", **context)
                require(all(sum(block) == (2 ** (exponent + 1) - 1) * sum(divisor for divisor in block if divisor % 2)
                            for block in blocks), "binary-fibre sum identity", **context)
                require(min(lengths) == (exponent + 1) * min(odd_counts), "minimum binary identity", **context)
                require(max(lengths) == (exponent + 1) * max(odd_counts), "maximum binary identity", **context)
                pair_count = 1 + sum(following % 2 == 1 and following >= 2 * previous
                                     for previous, following in zip(divisors[number], divisors[number][1:]))
                require(pair_count == len(blocks), "divisor-pair block count", **context)
                retained = [divisor for divisor in divisors[number] if divisor % 2 and
                            not any(previous < divisor < 2 * previous for previous in divisors[number])]
                require(retained == [block[0] for block in blocks], "A379288 block starts", **context)
                close_pair = any(following < 2 * previous for previous, following in
                                 zip(divisors[number], divisors[number][1:]))
                require(close_pair == (len(divisors[odd_part]) > len(blocks)),
                        "A005279 odd-count equivalence", **context)
                require(min(odd_counts) == factor_count // (exponent + 1),
                        "odd endpoint minimum formula", **context)
                if isqrt(number) ** 2 == number:
                    require(len(blocks) % 2 == 1, "square parity", **context)
                hexagonal_index = (1 + isqrt(1 + 8 * number)) // 4
                if hexagonal_index * (2 * hexagonal_index - 1) == number:
                    require(len(blocks) % 2 == 1, "hexagonal parity", **context)
            blocks_checked += len(blocks)
    require(split_blocks(divisors[1], 2, 1) == [[1]], "singleton endpoint")
    require(split_blocks(divisors[2], 2, 1) == [[1, 2]], "threshold equality retained")
    require([len(block) for block in split_blocks(divisors[15], 2, 1)] == [1, 2, 1],
            "interior nonminimum example")
    require(split_blocks(divisors[70], 2, 1) == [[1, 2], [5, 7, 10, 14], [35, 70]], "n=70 example")
    return {"status": "pass", "range": {"first": 1, "last": limit},
            "thresholds": [str(Fraction(*threshold)) for threshold in THRESHOLDS],
            "integer_threshold_cases": limit * len(THRESHOLDS),
            "blocks_checked": blocks_checked, "fibres_checked": fibres_checked,
            "scope": "Finite exact-arithmetic checks of complete dense-factor fibres, endpoint minima, divisibility, gcd, block-count bounds, weighted sums for powers 0, 1, 2, binary identities, block starts, strictly close divisors and central-pair parity."}


def main():
    parser = argparse.ArgumentParser(description="Finite exact-arithmetic checks for dense divisor blocks.")
    parser.add_argument("--limit", type=int, default=10000)
    arguments = parser.parse_args()
    if not 70 <= arguments.limit <= 100000:
        parser.error("limit must lie between 70 and 100000")
    print(json.dumps(verify(arguments.limit), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
