// SPDX-License-Identifier: MIT
// Sample only: replaced by MurmurHash3 bucketing (Foundation Spec) in M2.
export function bucket(visitor: string, n: number): number {
  let h = 0x811c9dc5;
  for (let i = 0; i < visitor.length; i++) {
    h ^= visitor.charCodeAt(i);
    h = Math.imul(h, 0x01000193) >>> 0;
  }
  return h % n;
}
