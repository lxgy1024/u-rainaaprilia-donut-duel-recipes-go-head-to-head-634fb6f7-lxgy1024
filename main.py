import os

ENTRY = """Fluffy Vanilla-Glazed Donuts (12)
Dough: 500g bread flour, 240ml warm milk (40C), 50g sugar, 50g melted butter, 1 egg, 7g instant yeast, 5g salt, 1 tsp vanilla.
Glaze: 200g icing sugar, 3 tbsp milk, 1 tsp vanilla, pinch salt.
1. Whisk milk, sugar, yeast; rest 5 min until foamy.
2. Add egg, butter, vanilla, flour, salt. Knead 8-10 min until smooth and elastic; sticky at first is fine, do not add flour.
3. Cover, proof in warm place 60 min, until doubled.
4. Roll 1.5cm thick on floured surface. Cut 8cm rounds, 3cm holes; reroll scraps once only. Place on floured tray.
5. Cover, proof 30-40 min until puffy and a poke springs back slowly.
6. Heat 1L neutral oil to 175C in deep pot. Fry 2-3 at a time, 60-90 sec per side, until deep golden; let oil return to 175C between batches. Holes need 30 sec per side. Drain on rack 2 min.
7. Whisk glaze thick but pourable. Dip warm donuts, let drip, set 10 min. Eat fresh!"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
