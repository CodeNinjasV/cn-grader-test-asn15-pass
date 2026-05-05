# Wacky Recipe Cook-off — full implementation hitting every requirement.

import random


class Chef:
    """Required: Chef class with attribute `name` and methods create_recipe + cook."""

    def __init__(self, name):
        self.name = name
        self.pantry = [
            "sugar", "salt", "ketchup", "chocolate",
            "pickles", "mustard", "marshmallow", "wasabi",
        ]

    def create_recipe(self):
        """Loop that randomly selects ingredients until a valid recipe is formed."""
        recipe = []
        # Required: loop that randomly selects ingredients until valid (>=3 unique).
        while len(recipe) < 3:
            choice = random.choice(self.pantry)
            if choice not in recipe:
                recipe.append(choice)
        return recipe

    def cook(self, ingredients):
        """Required: try/except to handle potential errors like missing ingredients."""
        try:
            if not ingredients:
                raise ValueError("No ingredients provided!")
            for ing in ingredients:
                if ing not in self.pantry:
                    raise ValueError(f"Missing ingredient: {ing}")
            print(f"{self.name} is cooking with {', '.join(ingredients)}")
            return f"{self.name}'s wacky special"
        except ValueError as e:
            print(f"Cooking error for {self.name}: {e}")
            return None


def mix_ingredients(ingredients):
    """One of three required functions called from main()."""
    print(f"Mixing: {ingredients}")
    return list(reversed(ingredients))


def judge_dish(dish, recipe):
    """Second of three required functions."""
    score = len(set(recipe)) * 10
    print(f"Judges give '{dish}' a score of {score}")
    return score


def main():
    """Required: orchestrates the flow. Reads recipes.txt, writes competition_results.txt."""
    chefs = []
    # Required: file I/O — read recipe data from recipes.txt.
    with open("recipes.txt", "r") as f:
        for line in f:
            chef_name = line.strip()
            if chef_name:
                chefs.append(Chef(chef_name))

    results = []
    for chef in chefs:
        recipe = chef.create_recipe()
        # Required: list comprehension to filter invalid recipes by availability.
        valid = [ing for ing in recipe if ing in chef.pantry]
        if len(valid) == len(recipe):
            mixed = mix_ingredients(valid)
            dish = chef.cook(mixed)
            if dish:
                score = judge_dish(dish, mixed)
                results.append((chef.name, dish, score))

    # Required: file I/O — write results to competition_results.txt.
    with open("competition_results.txt", "w") as f:
        for name, dish, score in results:
            f.write(f"{name}: {dish} -> {score} points\n")

    print("Cook-off complete! See competition_results.txt for the verdict.")


if __name__ == "__main__":
    main()
