import re
import json

# Read markdown dataset
with open("dataset.md", "r", encoding="utf-8") as f:
    content = f.read()

# Split recipes
recipe_sections = re.split(r"## \d+\.", content)[1:]
recipe_titles = re.findall(r"## \d+\. (.+)", content)

recipes = []

# Loop through recipes
for title, section in zip(recipe_titles, recipe_sections):

    recipe = {}

    # Basic metadata
    recipe["dish"] = title.strip()

    # Region
    region_match = re.search(
        r"\*\*Primary Region:\*\* (.+)",
        section
    )

    recipe["region"] = (
        region_match.group(1).strip()
        if region_match
        else None
    )

    # Difficulty
    difficulty_match = re.search(
        r"\*\*Difficulty(?: Level)?:\*\* (.+)",
        section
    )

    recipe["difficulty"] = (
        difficulty_match.group(1).strip()
        if difficulty_match
        else None
    )

    # Alternative names
    alt_match = re.search(
        r"\*\*Alternative(?: Regional)? Names:\*\* (.+)",
        section
    )

    if alt_match:
        recipe["alternative_names"] = [
            x.strip()
            for x in alt_match.group(1).split(",")
        ]
    else:
        recipe["alternative_names"] = []

    # Extract steps
    step_matches = re.findall(
        r"\* \*\*Step (\d+) \((.*?)\):\*\* (.+)",
        section
    )

    recipe["steps"] = []

    for step_num, step_title, step_text in step_matches:

        step_data = {
            "step": int(step_num),
            "title": step_title.strip(),
            "instruction": step_text.strip()
        }

        recipe["steps"].append(step_data)

    recipes.append(recipe)

# Save JSON
with open("recipes.json", "w", encoding="utf-8") as f:
    json.dump(
        recipes,
        f,
        indent=2,
        ensure_ascii=False
    )

print("recipes.json created successfully!")