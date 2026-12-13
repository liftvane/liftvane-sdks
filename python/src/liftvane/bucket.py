# SPDX-License-Identifier: MIT
# Sample only: replaced by MurmurHash3 bucketing (Foundation Spec) in M2.


def bucket(visitor: str, n: int) -> int:
    h = 0x811C9DC5
    for byte in visitor.encode():
        h ^= byte
        h = (h * 0x01000193) & 0xFFFFFFFF
    return h % n
