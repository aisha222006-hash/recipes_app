import csv
import random

def load_recipes():
    recipes = []
    with open("recipes.csv", mode="r", newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            recipes.append(row)
    return recipes

def get_next_id(recipes):
      max_id = 0
      for recipe in recipes:
            if int(recipe['id']) > max_id:
                max_id = int(recipe["id"])
      return max_id + 1

def add_recipe(recipes):
        new_id = get_next_id(recipes)
        name = input("Enter recipe name: ")
        ingredients = input("Enter ingredients (comma separated): ")
        category = input("Enter category: ")
        difficulty = input("Enter difficulty (easy, medium, hard): ")
        time = input("Enter preparation time (in minutes): ")
        cuisine = input("Enter cuisine type: ")
        new_recipe = {
            "id": str(new_id),
            "name": name,
            "ingredients": ingredients,
            "category": category,
            "difficulty": difficulty,
            "time": time,
            "cuisine": cuisine
        } 
        recipes.append(new_recipe)
        print(f"Recipe '{name}' added with ID {new_id}.")

def save_recipes(recipes):
          with open("recipes.csv", mode="w", newline="", encoding='utf-8') as file:
            fieldnames = ["id", "name", "ingredients", "category", "difficulty", "time", "cuisine"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            for recipe in recipes:
                writer.writerow(recipe)

def print_menu():       
        print("Menu:")
        print("1.add new recipe")
        print("2. view recipe details")
        print("3. search")
        print("4. delete recipe")
        print("5. stastistics")
        print("6. recommendation")
        print("0. save and exit")

def view_recipe(recipes):
    if not recipes:
        print("No recipes available.")
        return
    print("\nAll Recipes:\n")
    for recipe in sorted(recipes, key=lambda r: r["name"].lower()):
        print(f"ID: {recipe['id']}")
        print(f"Name: {recipe['name']}")
        print(f"Ingredients: {recipe['ingredients']}")
        print(f"Category: {recipe['category']}")
        print(f"Difficulty: {recipe['difficulty']}")
        print(f"Time: {recipe['time']}")
        print(f"Cuisine: {recipe['cuisine']}")
        print("-" * 20)

def search_recipe(recipes):
    keyword = input("Enter keyword to search: ").lower()
    found = False

    for recipe in recipes:
        if (keyword in recipe["name"].lower() or
            keyword in recipe["ingredients"].lower() or 
            keyword in recipe["category"].lower()):

            print("-" * 20)
            print(f"ID: {recipe['id']}")
            print(f"Name: {recipe['name']}")
            print(f"Ingredients: {recipe['ingredients']}")
            print(f"Category: {recipe['category']}")
            print(f"Difficulty: {recipe['difficulty']}")
            print(f"Time: {recipe['time']}")
            print(f"Cuisine: {recipe['cuisine']}")
            found = True
    if not found:
        print("No recipes found with that keyword.")

def delete_recipe(recipes):
     if not recipes:
         print("No recipes available to delete.")
         return
     rid = input("Enter the ID of the recipe to delete: ")

     for recipe in recipes:
         if recipe["id"] == rid:
             recipes.remove(recipe)
             print(f"Recipe deleted successfully.")
             return
     print("Recipe not found.")
def statistics(recipes):
    cuisine_count = {}
    ingredient_count = {}

    for recipe in recipes:
         # cuisines count
         c = recipe["cuisine"]
         cuisine_count[c] = cuisine_count.get(c, 0) + 1
         # ingredients count
         ingredients = recipe["ingredients"].split(",")
         for ingredient in ingredients:
                ingredient = ingredient.strip().lower()
                ingredient_count[ingredient] = ingredient_count.get(ingredient, 0) + 1

    print("/nRecipe by Cuisine:")
    for k, v in cuisine_count.items():
        print(k, ":", v)

    print("\nRecipe by Ingredient:")
    for k, v in ingredient_count.items():
        print(k, ":", v)

def recommend_recipe(recipes):
     category = input("Enter category: ").lower()
     matches =[]
     for recipe in recipes:
            if recipe["category"].lower() == category:
                matches.append(recipe)

     if not matches:
            print("No recipes found in that category.")
            return
     
     r = random.choice(matches)

     print("\nRecommended Recipe:")
     print('-' * 20)
     print(f"ID: {r['id']}")
     print(f"Name: {r['name']}")
     print(f"Ingredients: {r['ingredients']}")
     print(f"Category: {r['category']}")
     print(f"Difficulty: {r['difficulty']}")
     print(f"Time: {r['time']}")
     print(f"Cuisine: {r['cuisine']}")

def main():
    recipes = load_recipes()

    while True:
        print_menu()
        choice = input("Choose an option: ")
        if choice == "1":
            add_recipe(recipes)
        elif choice == "2":
            view_recipe(recipes)
        elif choice == "3":
            search_recipe(recipes)
        elif choice == "4":
            delete_recipe(recipes)
        elif choice == "5":
            statistics(recipes)
        elif choice == "6":
            recommend_recipe(recipes)
        elif choice == "0":
                
        
             save_recipes(recipes)
             print("Recipes saved. Exiting...")
             break
        else:
             print("Invalid choice. Please try again.")
              
        
if __name__ == "__main__":
        main()
