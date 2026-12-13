<?php
declare(strict_types=1);

use Liftvane\Bucket;
use PHPUnit\Framework\TestCase;

// M0-05 sample: replaced by MurmurHash3 bucketing and the shared vectors in spec/ (M2).
final class BucketTest extends TestCase
{
    public function testStableAndInRange(): void
    {
        $b = Bucket::of('visitor-1', 100);
        $this->assertSame($b, Bucket::of('visitor-1', 100));
        $this->assertGreaterThanOrEqual(0, $b);
        $this->assertLessThan(100, $b);
    }
}
