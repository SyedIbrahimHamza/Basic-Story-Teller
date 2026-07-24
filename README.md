# Story Generator (Mad Libs Style)

A terminal-based Urdu/Hindi story generator — takes a few words from the user and weaves them into a random short story, Mad Libs style.

## What it does

- Asks the user for four inputs: a hero's name, a special item, a place, and a strange action
- Builds a story around those inputs, with small logic-based twists:
  - If the hero's name is short, it gets a "small hero" intro; if longer, a "powerful hero" intro
  - If the item name contains the letter "a", the story gives it a magical twist; otherwise, a different twist happens
  - The ending is picked randomly from a set of possible endings each time
- Prints the finished story to the terminal, with a short pause before it appears for effect
- Lets you generate as many stories as you want in one session, until you choose to stop

## How to run it

```bash
python story_generator.py
```

Enter the four inputs when prompted (hero's name, item, place, action), and the story is generated instantly. After each story, choose whether to make another one.

## What I learned building this

- Using f-strings to build dynamic, multi-line text from user input
- Making the story change based on simple conditions (like string length or checking if a letter is present)
- Using `random.choice()` to pick a random element from a list
- Using `time.sleep()` to add a short pause for effect before showing output
- Structuring a reusable function (`generate_story()`) and calling it inside a loop so the program can run repeatedly