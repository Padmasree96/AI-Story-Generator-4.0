#step 1 - import necessary modules
import random
import time

#step 2 - define story elements for different genres
fantasy_characters = ["a brave knight", "an old wizard", "a young elf", "a dragon tamer"]
fantasy_places = ["in a magical forest", "at a wizard’s tower", "beyond the crystal mountains"]
fantasy_goals = ["to save the kingdom", "to find a lost spellbook", "to break an ancient curse"]

romance_characters = ["a shy artist", "a kind-hearted baker", "a lonely traveler", "a cheerful musician"]
romance_places = ["in a small coastal town", "at a flower festival", "inside a cozy café"]
romance_goals = ["to find true love", "to express their feelings", "to mend a broken heart"]

mystery_characters = ["a young detective", "a secret agent", "a curious journalist", "a mysterious stranger"]
mystery_places = ["in an abandoned mansion", "at the city docks", "inside a library with hidden doors"]
mystery_goals = ["to uncover a crime", "to find a missing person", "to reveal a hidden truth"]

horror_characters = ["a brave teenager", "a paranormal investigator", "a lost traveler", "a curious child"]
horror_places = ["in an old haunted house", "at an empty hospital", "in a fog-covered village"]
horror_goals = ["to survive the night", "to uncover the haunting secret", "to save someone from a curse"]

#step 3 - define common story twists and morals
twists = [
    "but they discovered the truth was not what it seemed.",
    "and a single choice changed everything.",
    "but what they feared most was already inside them.",
    "and that moment would be remembered forever."
]

morals = [
    "Moral: True courage is facing your fears, not avoiding them.",
    "Moral: Love grows strongest when it’s honest and kind.",
    "Moral: Curiosity leads to truth, but also to wisdom.",
    "Moral: Every ending is a new beginning.",
    "Moral: Even in darkness, hope can shine the brightest."
]

#step 4 - function to generate a story
def generate_story(genre):
    if genre == "fantasy":
        characters, places, goals = fantasy_characters, fantasy_places, fantasy_goals
    elif genre == "romance":
        characters, places, goals = romance_characters, romance_places, romance_goals
    elif genre == "mystery":
        characters, places, goals = mystery_characters, mystery_places, mystery_goals
    elif genre == "horror":
        characters, places, goals = horror_characters, horror_places, horror_goals
    else:
        characters = fantasy_characters + romance_characters + mystery_characters + horror_characters
        places = fantasy_places + romance_places + mystery_places + horror_places
        goals = fantasy_goals + romance_goals + mystery_goals + horror_goals

#step 5 - randomly select elements to build the story
    character = random.choice(characters)
    place = random.choice(places)
    goal = random.choice(goals)
    twist = random.choice(twists)
    moral = random.choice(morals)

#step 6 - construct the story
    intro = f"Once upon a time, {character} began an unforgettable journey {place}."
    middle = f"Every day brought new challenges and surprises. Along the way, they met people who changed their view of the world."
    climax = f"At last, {character} reached their final test {goal}, {twist}"
    ending = f"In the end, {character} realized something they had never understood before. {moral}"

    story = f"\n{intro}\n\n{middle}\n\n{climax}\n\n{ending}\n"
    return story


#step 5 - main program loop
def main():
    print("Welcome to the AI Story Generator 4.0")
    name = input("Enter your name, dreamer: ")
    
    while True:
        genre = input("\nChoose a genre (fantasy / romance / mystery / horror / random): ").lower()
        print(f"\nWriting your {genre} story, {name}...")
        time.sleep(2)

#step 6 - generate and display the story
        story = generate_story(genre)
        print("\n--- Your Story ---")
        time.sleep(1)
        print(story)
        print("------------------")

#step 7 - ask if the user wants to save the story
        save_choice = input("Do you want to save this story? (yes/no): ").lower()
        if save_choice == "yes":
            with open("my_stories.txt", "a", encoding="utf-8") as file:
                file.write(f"{name}'s {genre.title()} Story:\n{story}\n{'-'*40}\n")
            print("Story saved to my_stories.txt!")

#step 8 - ask if the user wants another story
        again = input("\nDo you want another story? (yes/no): ").lower()
        if again != "yes":
            print("\nThank you for reading, dreamer! Remember every story has a moral.")
            break

if __name__ == "__main__":
    main()
