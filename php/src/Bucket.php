<?php
// SPDX-License-Identifier: MIT
// Sample only: replaced by MurmurHash3 bucketing (Foundation Spec) in M2.
declare(strict_types=1);

namespace Liftvane;

final class Bucket
{
    public static function of(string $visitor, int $n): int
    {
        $h = 0x811c9dc5;
        foreach (unpack('C*', $visitor) as $byte) {
            $h ^= $byte;
            $h = ($h * 0x01000193) & 0xffffffff;
        }
        return $h % $n;
    }
}
