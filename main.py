import os

# Reproducible vanilla-coffee room scent from ordinary kitchen ingredients.
ENTRY = """Luxury Vanilla-Coffee Room Scent

You need: 250 ml water, 2 tbsp ground coffee, 1 tsp vanilla extract, 1 tsp brown sugar, 1 small cinnamon stick, 2 cloves, and a pinch of salt.

1. Add everything except the vanilla to a small pot.
2. Simmer gently for 10 minutes; do not boil hard.
3. Remove from heat, stir in the vanilla, and rest for 5 minutes.
4. Strain into a heatproof bowl; for a stronger scent, simmer 5 more minutes or add 1 extra tsp coffee before straining.

Scent: warm roasted coffee softened by creamy vanilla, gentle spice, and a clean sweet finish — cozy, elegant, never bitter. Room scent only; refresh daily and discard after 3 days."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
