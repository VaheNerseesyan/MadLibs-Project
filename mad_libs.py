import random
import time

templates = {
    "1": {
        "text": """
            It was about {} {} ago when I arrived at the hospital in a {}. 
            The hospital is a/an {} place, there are a lot of {} {} here. 
            There are nurses here who have {} {}. 
            If someone wants to come into my room I told them that they have to {} first. 
            I’ve decorated my room with {} {}. 
            Today I talked to a doctor and they were wearing a {} on their {}. 
            I heard that all doctors {} {} every day for breakfast. 
            The most {} thing about being in the hospital is the {} {} !
        """,
        "prompts": [
            "Number", "Measure of time", "Mode of Transportation", "Adjective", 
            "Adjective2", "Noun", "Color", "Part of the Body", "Verb", "Number2", 
            "Noun2", "Noun3", "Part of the Body 2", "Verb", "Noun4", "Adjective3", 
            "Silly Word", "Noun"
        ]
    },
    "2": {
        "text": """
            This weekend I am going camping with {}. 
            I packed my lantern, sleeping bag, and {}. 
            I am so {} to {} in a tent. 
            I am {} we might see a(n) {}, I hear they’re kind of dangerous. 
            While we’re camping, we are going to hike, fish, and {}. 
            I have heard that the {} lake is great for {}. 
            Then we will {} hike through the forest for {} {}. 
            If I see a {} {} while hiking, I am going to bring it home as a pet! 
            At night we will tell {} {} stories and roast {} around the campfire!!
        """,
        "prompts": [
            "Proper Noun (Person's Name)", "Noun", "Adjective (Feeling)", "Verb", 
            "Adjective (Feeling) 2", "Animal", "Verb2", "Color", "Verb (ending in ing)", 
            "Adverb (ending in ly)", "Number", "Measure of Time", "Color", "Animal", 
            "Number", "Silly Word", "Noun2"
        ]
    },
    "3": {
        "text": """
            Dear {}, I am writing to you from a {} castle in an enchanted forest. 
            I found myself here one day after going for a ride on a {} {} in {}. 
            There are {} {} and {} {} here! In the {} there is a pool full of {}. 
            I fall asleep each night on a {} of {} and dream of {} {}. 
            It feels as though I have lived here for {} {}. 
            I hope one day you can visit, although the only way to get here now is {} on a {} {}!!
        """,
        "prompts": [
            "Proper Noun (Person's Name)", "Adjective", "Color", "Animal", "Place", 
            "Adjective2", "Magical Creature (Plural)", "Adjective3", "Magical Creature (Plural)2", 
            "Room in a House", "Noun", "Noun2", "Noun(Plural)3", "Adjective4", 
            "Noun (Plural)4", "Number", "Measure of time", "Verb (ending in ing)", 
            "Adjective5", "Noun5"
        ]
    }
}

def template_choosing(templates):
    """Handles the menu and returns the chosen template's text and words."""
    print("Choose a template:")
    time.sleep(0.5)
    print("1. The Hospital")
    time.sleep(1)
    print("2. Camping Trip")
    time.sleep(1)
    print("3. Enchanted Forest")
    time.sleep(1)
    print("4. Or if you want to choose the programm Randomly, enter 4")

    time.sleep(0.5)
    choice = input("Enter the number of your choice: ")
    
    if choice == '4':
        choice = str(random.randint(1, 3))
        print(f"\nRandomly selected Template {choice}!")
    
    if choice in templates:
        return templates[choice]["text"], templates[choice]["prompts"]
    else:
        print("\nInvalid choice. Please try again.")
        return template_choosing(templates)

def main():
    story_text, word_prompts = template_choosing(templates)
    time.sleep(0.5)
    print("\nGreat! Now, please fill in the placeholders with your own words.\n")
    
    user_words = []
    for prompt in word_prompts:
        answer = input(f"Input a {prompt}: ")
        user_words.append(answer)
        
    # this is generating filled final story with user inputs
    final_story = story_text.format(*user_words)
    
    time.sleep(0.8)
    print("\nGenerating your story...")
    time.sleep(1.5)
    print("\n--- YOUR MAD LIB STORY ---")
    print(final_story)
    print("--------------------------\n")

main()