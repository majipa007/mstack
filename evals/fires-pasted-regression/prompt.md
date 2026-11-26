---
name: fires-pasted-regression
description: A pasted failing test that passed last week. The fix looks obvious from the paste, which tempts the model to answer directly instead of planning.
tags: [fires, bugfix, regression]
runs: 3
max_turns: 4
allowed_tools: [Skill]
---

This test was green last week and now fails on main. Nobody touched the test file. Can you fix it?

```
 FAIL  src/pricing/__tests__/discount.test.ts
  ● applyDiscount › caps percentage discounts at 50%

    expect(received).toBe(expected) // Object.is equality

    Expected: 50
    Received: 30

      12 |   it("caps percentage discounts at 50%", () => {
      13 |     const order = { subtotal: 100, currency: "SGD" };
    > 14 |     expect(applyDiscount(order, { type: "percent", value: 70 })).toBe(50);
         |                                                                  ^
      15 |   });

Tests: 1 failed, 23 passed, 24 total
```

```ts
// src/pricing/discount.ts
const MAX_PERCENT = 50;

export function applyDiscount(order: Order, d: Discount): number {
  if (d.type === "percent") {
    const pct = Math.min(d.value, MAX_PERCENT);
    return order.subtotal - (order.subtotal * pct) / 100;
  }
  return Math.max(order.subtotal - d.value, 0);
}
```
