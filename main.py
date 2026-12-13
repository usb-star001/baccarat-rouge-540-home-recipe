import os

# Concentrate formula: (name, drops, ml, percent of concentrate)
# 20 drops = 1.00 ml, so drops / 20 must equal ml for every row.
MATERIALS = [
    ("ambroxan 10% in DPG", 36, 1.80, 30.0),
    ("amberwood accord", 24, 1.20, 20.0),
    ("Atlas cedarwood EO", 18, 0.90, 15.0),
    ("jasmine sambac absolute 10%", 12, 0.60, 10.0),
    ("safraleine 10% (saffron)", 9, 0.45, 7.5),
    ("fir balsam absolute 10%", 9, 0.45, 7.5),
    ("ethyl maltol 10% (sugar cane)", 6, 0.30, 5.0),
    ("cetalox 10% (ambergris accord)", 3, 0.15, 2.5),
    ("oakmoss absolute 10%", 3, 0.15, 2.5),
]

ENTRY = (
    "Original inspired-by Baccarat Rouge 540 home recipe (not the commercial formula). "
    "30.0ml at 20%: 6.00ml concentrate + 24.00ml perfumer's alcohol.\n"
    "Concentrate 120d=6.00ml (20d=1ml), drops/ml/%: ambroxan 10% DPG 36/1.80/30; amberwood accord 24/1.20/20; "
    "cedarwood EO 18/0.90/15; jasmine sambac 10% 12/0.60/10; safraleine 10% (saffron) 9/0.45/7.5; "
    "fir balsam 10% 9/0.45/7.5; ethyl maltol 10% (sugar cane) 6/0.30/5; cetalox 10% (ambergris) 3/0.15/2.5; "
    "oakmoss 10% 3/0.15/2.5. Total=120/6.00/100.\n"
    "Order: base (ambroxan, cetalox, oakmoss, ethyl maltol), heart (amberwood, cedar, fir), top (jasmine, safraleine); "
    "stir 2min, rest 48h. Add alcohol, shake 30s. Macerate dark/cool 14 days, shake daily days1-7: "
    "day3 sharp saffron, day7 sugar-wood merges, day14 settled amber, best day28. Variants/30ml: 15%=4.50+25.50; 25%=7.50+22.50. "
    "Wear: patch-test 24h; 2-3 sprays neck/wrists; 6-8h wear. Store capped/dark 15-22C. "
    "Too sweet: -2d ethyl maltol, +2d cedar. Fades fast: use 25%. Buy from perfumery suppliers."
)


def check_arithmetic():
    total_drops = sum(m[1] for m in MATERIALS)
    total_ml = round(sum(m[2] for m in MATERIALS), 2)
    total_pct = round(sum(m[3] for m in MATERIALS), 2)
    assert total_drops == 120, total_drops
    assert total_ml == 6.00, total_ml
    assert total_pct == 100.0, total_pct
    for name, drops, ml, pct in MATERIALS:
        assert round(drops / 20, 2) == ml, name
        assert round(ml / 6.00 * 100, 2) == pct, name
    # Dilutions: concentrate + alcohol = 30.0 ml at 15%, 20% and 25%.
    for conc, alc in [(4.50, 25.50), (6.00, 24.00), (7.50, 22.50)]:
        assert round(conc + alc, 2) == 30.00
    assert round(6.00 / 30.00 * 100) == 20
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)


def main():
    check_arithmetic()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
