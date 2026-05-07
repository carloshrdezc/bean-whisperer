# Espresso Profile Knowledge Base

## Rancilio Silvia + GaggiMate Pro Specifics

### Temperature
- GaggiMate measures **boiler wall temperature** via M3 thermocouple
- Default temp offset for Silvia: **5°C** (configured in GaggiMate settings, NOT in profiles)
- Profile temperature = **desired brew water temperature** (offset applied automatically)
- PID values: 112.315, 0.658, 1436.887
- Boiler refill plugin recommended (heating element sits in water)

### Pressure System
- GaggiMate Pro has pressure transducer for closed-loop pressure control
- Stock Silvia vibratory pump; pressure profiling via PWM dimmer control
- Max practical pressure: ~12 bar (stock OPV)

## Temperature Guidelines by Roast Level

| Roast Level | Brew Temp (°C) | Notes |
|-------------|---------------|-------|
| Light | 94-96 | Higher temp extracts more from dense beans |
| Medium-Light | 92-94 | Sweet spot for specialty single origins |
| Medium | 90-93 | Most versatile range |
| Medium-Dark | 88-91 | Lower to avoid bitterness |
| Dark | 85-89 | Much lower; oils extract fast |

## Dose & Ratio Guidelines

### 18g Basket
- Dose: 17-18g
- Espresso (1:2): 34-36g out
- Ristretto (1:1.5): 25-27g out
- Lungo (1:2.5): 42-45g out
- Best for: Standard shots, most beans

### 20g Basket  
- Dose: 19-20g
- Espresso (1:2): 38-40g out
- Ristretto (1:1.5): 28-30g out
- Lungo (1:2.5): 47-50g out
- Best for: Lighter roasts needing more extraction, milk drinks

### Basket Recommendation Logic
- **Light roasts / fruity single origins** → 20g (more coffee = more extraction surface)
- **Medium roasts / balanced blends** → 18g (standard, forgiving)
- **Dark roasts / espresso blends** → 18g (less coffee = less over-extraction risk)
- **Milk drinks (latte/cap)** → 20g (needs punch to cut through milk)

## Pre-infusion Strategies

### Bloom Pre-infusion (light/medium roasts)
1. Fill phase: flow 5ml/s, 3-4s (wet the puck)
2. Soak/bloom: pump off (valve open), 5-8s (let CO2 degas)
3. Gentle ramp to brew pressure

### Pressure Pre-infusion (medium/dark roasts)
1. Fill at 2-3 bar, 3-5s
2. Brief pause or immediate ramp to 9 bar

### Long Pre-infusion (very light roasts)
1. Low flow 2ml/s, 5-8s
2. Extended soak 8-15s
3. Slow ramp to 6-7 bar (lower peak pressure)

## Pressure Profile Strategies

### Flat 9 Bar (classic, all roasts)
- Ramp to 9 bar → hold → cut at target weight
- Simple, predictable, good starting point

### Declining Pressure (medium-dark, dark)
- Ramp to 9 bar → hold briefly → decline to 5-6 bar
- Reduces channeling late in shot, smoother cup

### Blooming Espresso (light, medium-light)
- Pre-infuse → bloom (no pressure) → ramp to 6-7 bar
- Extended contact time, higher extraction without harshness

### Lever-style (all roasts, especially medium)
- Quick ramp to 8-9 bar → gradual natural decline
- Mimics spring lever machines (Cremina profile)
- Produces thick, syrupy body

### Turbo Shot (light roasts, experimental)
- Very high flow (4-5ml/s), lower pressure (4-6 bar)
- Grind coarser, 15-20s total shot time
- High extraction, tea-like clarity

## Processing Method Considerations

| Processing | Flavor Profile | Profile Approach |
|-----------|---------------|-----------------|
| Washed | Clean, bright, acidic | Higher temp, bloom PI, moderate pressure |
| Natural | Fruity, sweet, heavy body | Lower temp, shorter PI, flat or declining |
| Honey | Sweet, medium body | Medium temp, standard PI, declining |
| Anaerobic | Intense, funky, fruit-forward | Lower temp, gentle flow PI, avoid over-extraction |

## Origin Tendencies

| Region | Typical Character | Profile Lean |
|--------|------------------|-------------|
| Ethiopia | Floral, fruity, bright | Bloom PI, higher temp, lower pressure |
| Colombia | Balanced, caramel, nutty | Standard, medium temp |
| Brazil | Chocolatey, nutty, low acid | Flat 9 bar, lower temp |
| Kenya | Bright, berry, wine-like | Bloom PI, higher temp |
| Sumatra | Earthy, heavy, low acid | Short PI, lower temp, declining |
| Guatemala | Chocolate, spice, balanced | Standard to declining |
| Costa Rica | Honey, bright, clean | Bloom PI, medium-high temp |

## How Espresso Machines Actually Work (Mechanics)

Understanding the physics helps explain why pressure targets are guidelines, not rules.

### Water Debit — The Real Constant

A pump's actual job is to achieve its **water debit** (ml/s flow rate), not a target pressure:
- Rotary pumps (high-end commercial): ~8ml/s
- Vibratory pumps (most home machines including Silvia): ~4-5ml/s
- The pump tries to push its max water debit at all times
- The OPV (over-pressure valve) only activates when pressure EXCEEDS the setpoint — it doesn't actively control pressure

### Pressure = Flow × Resistance

Pressure is a *consequence* of flow trying to pass through resistance:
```
Pressure = Input Flow × Puck Resistance
```

During extraction:
1. **Start of shot** — Puck is fully saturated with CO2, resistance is highest. Flow is inhibited. Pressure builds.
2. **Mid shot** — CO2 escapes, puck loses resistance, saturation drops. To maintain constant pressure, flow must INCREASE.
3. **End of shot** — Puck has lost ~20% of its mass (extraction yield). Resistance is much lower. Flow is at maximum. Pressure may dip if pump is maxed out.

This is why shots accelerate — the pump keeps trying to achieve its water debit, and as resistance drops, flow increases.

### What "9 Bar" Actually Means

On a vibratory pump machine:
- The machine WANTS to hit 9 bar (or your OPV setting)
- It does this by restricting flow when resistance is high
- As resistance drops, it opens flow more to maintain pressure
- Near the end of a shot, if the pump can't flow fast enough to maintain 9 bar, pressure dips
- **This dip is normal and not inherently bad** — it just means the puck is depleted

### Pre-infusion Physics

Before pressure can build, the space between the shower screen and the top of the puck must be filled with water. This takes:
- ~1-2 seconds with high flow (8ml/s commercial)
- ~4-6 seconds with low flow (4ml/s vibratory)

During this fill phase, there's essentially no pressure — water is just soaking the puck. This is why pre-infusion matters, especially for light roasts with lots of CO2.

### Why Coarser Grind = More Even Extraction

Finer grinds create a densely packed, high-resistance puck. Water at pressure will find the path of least resistance — any weak spot becomes a channel. The result:
- Dense outer ring of the puck over-extracts
- Center under-extracts
- Average extraction looks good, distribution is poor

Coarser grinds allow water to flow through more of the puck surface evenly. Less channeling risk. More even extraction even if average extraction % is slightly lower.

### Head Space, Fill Rate, and Soak Rate — The Three Variables

**Head space:** The void between the top of the tamped puck and the shower screen. Only exists on pump-driven machines. More coffee dose = less head space. Water fills this space unpressurized before any extraction begins.

**Fill rate:** How fast head space fills with water. Determined by water debit (pump flow rate, typically 4-12g/s on home machines). Fill rate = head space volume ÷ water debit. Only a factor on pump machines. During fill, no pressure exists — water is just soaking into the top layer.

**Soak rate:** How fast the puck itself becomes fully saturated after head space is full and pressure begins. This is the ONLY variable shared by both pump and lever machines. Soak rate is controlled by grind size — finer = slower soak, coarser = faster soak. This is the most critical and most overlooked variable in espresso extraction.

**Key insight:** Fast soak = more resistance, longer shot, more channeling. Slow soak = less resistance, faster shot, more even extraction. This is why SOUPS-style extraction (coarse, even saturation) produces such different results from traditional espresso.

### Lever vs Pump Machines — Critical Differences

**Pump machines:** Water trickles into head space (fill rate), then soaks the puck. First drop typically 8-9 seconds after start. Fill rate adds significant time before actual extraction begins.

**Lever/direct machines (Flair 58, Robot, etc.):** No head space — water column sits directly on the puck. First drop in ~2 seconds. Goes straight to soak. This is why levers taste different and often "better" despite using the same grind settings — immediate, even saturation without the fill phase.

**Practical implication:** Same recipe (dose, ratio, time) will behave very differently on a lever vs pump machine. To match a pump machine's timing on a Flair, you need to grind finer because the Flair skips the fill phase entirely.

### Why Evenness > Extraction Yield

Research (Lee et al., 2023) confirms:
- Traditional espresso at 18% average extraction can have parts of the puck at 30%+ and other parts at 15% — wildly uneven
- Water takes the path of least resistance AND becomes more permeable as it extracts (extraction increases permeability = more flow = more extraction)
- This creates a feedback loop: already-extracted areas get MORE flow, under-extracted areas get neglected
- A SOUPS shot at 18% with even extraction tastes completely different from traditional espresso at 18%
- Refractometer readings only show bulk extraction % — they tell you nothing about distribution

**The goal is not high extraction. The goal is even extraction.**

---

## GaggiMate Profile Structure (Pro)

Typical phases for a well-structured Pro profile:
1. **Fill** (preinfusion): Flow target 4-5ml/s, 3-4s, valve open
2. **Pre-infuse/Bloom** (preinfusion): Low flow or pump off, 4-10s
3. **Ramp** (brew): Pressure target, 2-4s, transition linear/ease-in
4. **Main Brew** (brew): Pressure/flow hold, 15-30s
5. **Decline** (brew, optional): Lower pressure target, linear transition
6. **Final** (brew): Stop condition on weight (volumetric target)

### Transition Types
- `instant` — jump to new target immediately
- `linear` — straight-line ramp over duration
- `ease-in` — slow start, fast end
- `ease-out` — fast start, slow end  
- `ease-in-out` — smooth S-curve

### Stop Conditions (targets)
- `volumetric` + `gte` + value: Stop when scale reads ≥ Xg (most common final stop)
- `pressure` + `gte`/`lte`: Stop when pressure crosses threshold
- `flow` + `gte`/`lte`: Stop when flow crosses threshold
- `pumped` + `gte`: Stop when X ml pumped in this phase
