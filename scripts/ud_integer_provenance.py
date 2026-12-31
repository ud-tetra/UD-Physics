"""UD-INT-001 v1.1. Exact arithmetic for ordered, signed provenance records.

Keep parents alongside every evaluated pair. This checks concordance with supplied
inputs, not their origin in the model. No evaluation of user-supplied expressions.
"""
import argparse
import json
import re
from math import gcd
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(items):
    obj = {}
    for k, v in items:
        require(k not in obj, "duplicate field " + k)
        obj[k] = v
    return obj


def integer(s):
    require(isinstance(s, str) and re.fullmatch(r"0|-?[1-9][0-9]*", s),
            "expected a signed integer string")
    return int(s)


def pair(n, d):
    require(type(n) is int and type(d) is int, "integers required")
    require(d != 0, "undefined denominator")
    return n, d


def calculate(op, left, right):
    """Raw rational operations. For a shared population combine counts upstream."""
    a, b = pair(*left)
    c, d = pair(*right)
    if op == "multiply":
        return pair(a*c, b*d)
    if op == "divide":
        return pair(a*d, b*c)
    if op == "add":
        return pair(a*d + c*b, b*d)
    if op == "subtract":
        return pair(a*d - c*b, b*d)
    raise ValueError("unsupported operation " + str(op))


def compare(left, right):
    a, b = pair(*left)
    c, d = pair(*right)
    diff = (a*d - c*b) * (1 if b*d > 0 else -1)
    return (diff > 0) - (diff < 0)


def whole_events(count, share):
    """Check one proposed nonnegative share. Check the full allocation separately."""
    a, b = pair(*share)
    require(type(count) is int and count >= 0, "invalid population")
    require(compare(share, (0, 1)) >= 0 and compare(share, (1, 1)) <= 0,
            "outside the unit interval")
    q, r = divmod(count*a, b)
    require(r == 0, "indivisible transfer has a remainder")
    return q


def mod_value(raw, modulus):
    a, b = pair(*raw)
    require(type(modulus) is int and modulus > 1, "invalid modulus")
    require(gcd(b, modulus) == 1, "nonunit denominator before cancellation")
    return (a * pow(b, -1, modulus)) % modulus


def fields(row, expected):
    require(isinstance(row, dict) and set(row) == set(expected.split()),
            "missing or extra fields, expected " + expected)


def words(row, keys):
    for k in keys.split():
        require(isinstance(row.get(k), str) and row[k].strip(), "missing " + k)


def vector(v, size):
    require(isinstance(v, list) and len(v) == size, "invalid vector")
    return [integer(x) for x in v]


def get(records, name):
    require(isinstance(name, str) and name in records, "unresolved ID " + str(name))
    return records[name]


def fresh(name, seen):
    require(isinstance(name, str) and re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", name)
            and name not in seen, "invalid or repeated ID " + str(name))
    seen.add(name)


def verify(doc):
    fields(doc, "rule scope nodes roots")
    require(doc["rule"] == "UD-INT-001 v1.1", "wrong rule")
    words(doc, "scope")
    require(isinstance(doc["nodes"], list) and doc["nodes"], "missing nodes")
    require(isinstance(doc["roots"], list), "roots must be a list")
    seen, values, origins, lines = set(), {}, {}, []
    for row in doc["nodes"]:
        fields(row, "id meaning source op args raw why origin")
        words(row, "id meaning source op why origin")
        k, op, args = row["id"], row["op"], row["args"]
        fresh(k, seen)
        raw = pair(*vector(row["raw"], 2))
        require(isinstance(args, list), k + " needs an operand list")
        if op == "input":
            require(not args and raw[1] == 1, k + " requires one integer input")
            require(row["origin"] in {"COUNT", "EXACT_INPUT", "ASSUMED", "PROTOCOL", "FIT"},
                    k + " needs an exact or declared integer origin")
            origins[k] = {row["origin"]}
        else:
            require(row["origin"] == "DERIVED" and len(args) == 2, k + " needs two parents")
            a, b = [get(values, n) for n in args]
            require(raw == calculate(op, a, b), k + " raw pair differs from its parents")
            origins[k] = origins[args[0]] | origins[args[1]]
        values[k] = raw
        # No canonicalization of the output, including zero and denominator one.
        lines.append(f"{k} = {raw[0]}/{raw[1]} [{', '.join(sorted(origins[k]))}]")
    for root in doc["roots"]:
        fields(root, "id meaning source why trace determinant branch interval")
        words(root, "id meaning source why trace determinant branch")
        k, branch = root["id"], root["branch"]
        fresh(k, seen)
        t, d = get(values, root["trace"]), get(values, root["determinant"])
        require(t[1] == d[1] == 1, k + " needs integer trace and determinant nodes")
        t, d = t[0], d[0]
        lo, hi = vector(root["interval"], 2)
        require(lo < hi and t*t - 4*d > 0, k + " needs distinct real roots")
        p = lambda x: x*x - t*x + d
        # For an upward monic quadratic a strict sign change isolates one root.
        valid = ((branch == "lower" and p(lo) > 0 > p(hi)) or
                 (branch == "upper" and p(lo) < 0 < p(hi)))
        require(valid, k + " interval does not isolate the selected branch")
        sign = "-" if branch == "lower" else "+"
        parents = origins[root["trace"]] | origins[root["determinant"]]
        lines.append(f"{k} = ({t} {sign} sqrt(({t})^2 - 4*({d})))/2 in ({lo}, {hi}) "
                     f"[{', '.join(sorted(parents))}]")
    return lines


def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("receipt", type=Path)
    args = parser.parse_args()
    try:
        lines = verify(load(args.receipt))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(*lines, sep="\n")
    print("PASS arithmetic and branch checks only")


if __name__ == "__main__":
    main()
