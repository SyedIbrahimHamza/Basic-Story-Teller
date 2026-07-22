import random
import time

def generate_story():
    print("--- 🎭 All-Rounder Story Generator ---")
    print("Koi bhi word likhein (Janwar, Cheez, Action), code sab handle karega!\n")

    name = input("1. Ek Hero ka naam (Insaan ya Cheez): ").strip()
    item = input("2. Ek Special Item (Koi bhi cheez): ").strip()
    place = input("3. Ek Jagah (Real ya Fake): ").strip()
    action = input("4. Ek Ajeeb Kaam (Action): ").strip()
    
  
    endings = [
        "aur sab log hairan reh gaye!",
        "jisne duniya ka record tod diya.",
        "lekin ant mein sab kuch gayab ho gaya.",
        "aur phir sabne milkar dance kiya!"
    ]

    if len(name) < 4:
        intro = f"Ek chota sa hero tha, jiska naam tha '{name}'."
    else:
        intro = f"Ek bahut bada aur taqatwar hero tha, '{name}'."

    
    if 'a' in item.lower():
        magic_twist = f"Achanak '{item}' mein se roshni nikli!"
    else:
        magic_twist = f"Achanak '{item}' zameen par gir gaya!"

    
    print("\n📖 Kahani ban rahi hai...\n")
    time.sleep(1) 

    story = f"""
    {intro}
    Ek din woh '{place}' gaya.
    Uske haath mein ek '{item}' tha.
    Achanak, usne decide kiya ki woh '{action}' karega!
    
    {magic_twist}
    
    Ant mein, {name} ne '{action}' karte hue '{place}' ko hila kar rakh diya,
    {random.choice(endings)}
    """

    
    print(story)
    print("----------------------------------")


while True:
    generate_story()
    again = input("\nKya aap ek aur story banana chahte hain? (yes/no): ").lower()
    if again != 'yes' and again != 'y':
        print("Shukriya! Phir milenge.")
        break   