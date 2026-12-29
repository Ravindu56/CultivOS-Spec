"""Does a market sign push everyone to the same crop? A small model, not a proof.

Run: python3 market_signs.py (a few seconds). See ../../product/how-it-decides.md.

Farmers pick one of four crops that suit them equally well. Three ways to inform them:

  none     nobody adds up the plans. Many copy the crop that ran short, and paid best, last season.
  warning  one message before the season tells everybody to move to the crop that ran short.
  signs    buyers state needs. The sign of a crop goes away when shared plans cover it.

The result is the area planted wrongly, as a share of the need. All behaviour is assumed.
"""
import random
import statistics

CROPS = range(4)
FARMERS = 1000      # each has one hectare
SEASONS = 12        # the first two are not counted
RUNS = 25


def season(rng, way, need, last, usual, follow, days, copy, asked):
    """Hectares of each crop after one season. `asked` is what buyers state in the app."""
    planted = [0] * 4
    shared = [0] * 4
    short = max(CROPS, key=lambda c: need[c] - last[c])
    day_of = [rng.randrange(days) for _ in range(FARMERS)]
    in_app = [rng.random() < follow for _ in range(FARMERS)]
    for day in range(days):
        signed = [c for c in CROPS if shared[c] < 0.9 * asked[c]]   # from last night
        for f in range(FARMERS):
            if day_of[f] != day:
                continue
            crop = short if rng.random() < copy else usual[f]
            if in_app[f] and way == "warning":
                crop = short
            if in_app[f] and way == "signs":
                if signed and crop not in signed:
                    crop = rng.choice(signed)
                shared[crop] += 1
            planted[crop] += 1
    return planted


def wrong(way, follow, days=30, copy=0.5, asked_share=None):
    """Average over runs and seasons. By default buyers ask what the farmers in the app can supply."""
    results = []
    for run in range(RUNS):
        rng = random.Random(run)
        parts = [rng.uniform(0.5, 1.5) for _ in CROPS]
        need = [FARMERS * p / sum(parts) for p in parts]
        asked = [n * (follow if asked_share is None else asked_share) for n in need]
        usual = [rng.randrange(4) for _ in range(FARMERS)]
        last = [usual.count(c) for c in CROPS]
        for number in range(SEASONS):
            last = season(rng, way, need, last, usual, follow, days, copy, asked)
            if number >= 2:
                results.append(sum(abs(last[c] - need[c]) for c in CROPS) / FARMERS)
    return statistics.mean(results)


def show(label, **settings):
    print(f"{label:<52}" + "".join(f"{wrong(way, **settings):>9.0%}" for way in ("none", "warning", "signs")))


if __name__ == "__main__":
    print(f"{'area planted wrongly, as a share of the need':<52}{'none':>9}{'warning':>9}{'signs':>9}")
    for share in (0.1, 0.3, 0.6, 1.0):
        show(f"{share:.0%} of farmers follow the app", follow=share)
    print("with 60% following:")
    show("  all decide within three days", follow=0.6, days=3)
    show("  few copy last season's best crop (20%)", follow=0.6, copy=0.2)
    show("  most copy last season's best crop (80%)", follow=0.6, copy=0.8)
    show("  buyers ask for the whole need, not only for 60%", follow=0.6, asked_share=1.0)
    print("with 30% following:")
    show("  buyers ask for the whole need, not only for 30%", follow=0.3, asked_share=1.0)
