"""Three Vials, One Glow — Baccarat Rouge 540 home recipe (resubmit, new concept).

Writes one short DIY recipe (1..1000 chars) to /output/entry.txt.
Method differs from the first entry: three separate accords in millilitres,
rested apart, then married base-into-heart with the top added last.
"""

import os

ENTRY = """Three Vials, One Glow — original inspired-by blend from the public notes, not the commercial formula. Buy these pre-dilutions from a perfumery supplier; measure in ml with 1ml pipettes into three 5ml vials.
A, top (2.0): Hedione 1.6, jasmine sambac abs. 10% 0.3, saffron abs. 10% 0.1.
B, heart (3.5): ambroxan 20% in DPG 2.6 (ambergris glow), Amberwood F 0.9.
C, base (2.5): ethyl maltol 10% 0.8 (sugar cane), cedarwood Atlas 0.6, fir balsam abs. 50% 0.5, low-atranol oakmoss abs. 10% 0.2, DPG 0.4.
Rest capped 48 hours. Marry C into B, shake, add A last so saffron stays bright: 8.0ml concentrate. Blotter at 0/10/60 min — too sweet, add 0.2ml B; too sharp, 0.2ml C.
Dilute 1.6ml concentrate + 8.4ml perfumer's alcohol = 10ml at 16%. Macerate 21 days cool/dark, shake daily week one; ready when blotters 3 days apart match and alcohol sting is gone.
Patch-test 24h; follow SDS/IFRA limits; flammable. Wear 2 sprays neck/chest, don't rub. Store upright, dated, dark."""


def main() -> None:
    # Revised: the three vials must still add up to the stated 8.0ml of
    # concentrate (top 2.0 + heart 3.5 + base 2.5) before anything ships.
    vials_ml = {
        "top": [1.6, 0.3, 0.1],
        "heart": [2.6, 0.9],
        "base": [0.8, 0.6, 0.5, 0.2, 0.4],
    }
    totals = {name: round(sum(parts), 6) for name, parts in vials_ml.items()}
    assert totals == {"top": 2.0, "heart": 3.5, "base": 2.5}, totals
    assert round(sum(totals.values()), 6) == 8.0
    # Dilution stated in the text: 1.6ml concentrate in a 10ml bottle = 16%.
    assert round(1.6 / 10.0, 6) == 0.16
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
