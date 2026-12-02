#!/usr/bin/env python3
"""Write one upgraded instant noodle recipe to /output/entry.txt.

Entry for make.fun's "One Pack, One Seriously Upgraded Bowl" bounty:
a complete recipe for a single pack of instant noodles, with exact
amounts for the broth boost, protein, vegetables, egg and toppings,
timed cooking steps, two variations and three tips — written so a
beginner can cook it from the page alone.
"""

import os

LINE = ("One pack of chicken ramen, upgraded. Broth boost: 1 tsp miso, "
        "1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chilli crisp and a "
        "squeeze of lime. Protein: 1 soft-boiled egg (6.5 min) and 60 g "
        "sliced leftover chicken. Vegetables: 40 g shredded carrot, 30 g "
        "sweetcorn and 2 sliced spring onions. Toppings: 1 tsp toasted "
        "sesame seeds and a strip of nori. Cook: boil 500 ml water, add "
        "the noodles, cook 3 min on medium heat; stir in the miso, soy, "
        "sesame oil and chilli crisp; add the chicken, carrot and corn "
        "and simmer 1 min; rest 1 min off the heat. Serve in a warmed "
        "bowl, egg halved on top, spring onions, sesame and nori "
        "scattered over. Variation 1: swap the chicken for 80 g fried "
        "tofu and stir in 1 tsp peanut butter. Variation 2: swap the "
        "lime for rice vinegar and add a spoonful of kimchi. Tips: cook "
        "the noodles 30 seconds short so they finish in the hot broth; "
        "warm the bowl first so the soup stays hot; add the egg last so "
        "the yolk stays runny.")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
