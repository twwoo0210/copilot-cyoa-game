"""A short command-line choose-your-own-adventure game."""

SCENES = {
    "start": {
        "text": "At dusk, you find a silver compass pointing toward a ruined city.",
        "choices": [
            ("Follow the lanterns through the forest", "forest"),
            ("Take the old tunnel beneath the hill", "tunnel"),
        ],
    },
    "forest": {
        "text": "The trees whisper your name. A blue glow drifts toward a stream.",
        "choices": [
            ("Follow the glow to the stream", "brook"),
            ("Follow strange footprints to some ruins", "ruins"),
        ],
    },
    "tunnel": {
        "text": "The tunnel walls are covered in faded maps and tiny golden arrows.",
        "choices": [
            ("Follow the arrows deeper", "ruins"),
            ("Climb a ladder toward the sound of water", "brook"),
        ],
    },
    "brook": {
        "text": "A clear stream circles the city walls. Something glints beneath the water.",
        "choices": [
            ("Reach for the glint", "gate"),
            ("Walk along the stream to the city gate", "gate"),
        ],
    },
    "ruins": {
        "text": "A quiet courtyard holds a brass key and a wall of carved stars.",
        "choices": [
            ("Take the brass key", "gate"),
            ("Study the stars, then continue", "gate"),
        ],
    },
    "gate": {
        "text": "The city gate has no handle, only a keyhole and a bronze bell.",
        "choices": [
            ("Use the brass key or the glinting token", "hall"),
            ("Ring the bell and announce yourself", "hall"),
        ],
    },
    "hall": {
        "text": "Inside, a hallway splits beneath a ceiling painted like the night sky.",
        "choices": [
            ("Take the passage lit by stars", "gallery"),
            ("Take the passage filled with warm music", "gallery"),
        ],
    },
    "gallery": {
        "text": "A gallery displays a silver mirror and a cup filled with moonlight.",
        "choices": [
            ("Look into the mirror", "stairs"),
            ("Lift the moonlit cup", "stairs"),
        ],
    },
    "stairs": {
        "text": "A spiral staircase leads toward a bright chamber above the city.",
        "choices": [
            ("Climb toward the light", "heart"),
            ("Follow the stairs down to a quiet door", "heart"),
        ],
    },
    "heart": {
        "text": "In the chamber, a small star crystal floats over an ancient pedestal.",
        "choices": [
            ("Take the crystal for yourself", "ending_power"),
            ("Return the crystal to the pedestal", "ending_guardian"),
            ("Leave the crystal and go home", "ending_home"),
        ],
    },
    "ending_power": {
        "text": "The crystal crowns you ruler of the city—but its lights dim forever. The End.",
        "ending": True,
    },
    "ending_guardian": {
        "text": "The city awakens and names you its guardian. Its lights shine again. The End.",
        "ending": True,
    },
    "ending_home": {
        "text": "You leave the mystery untouched, carrying a story to tell beneath the stars. The End.",
        "ending": True,
    },
}


def play_game():
    while True:
        scene_id = "start"
        while not SCENES[scene_id].get("ending"):
            scene = SCENES[scene_id]
            print(f"\n{scene['text']}")
            for number, (label, _) in enumerate(scene["choices"], start=1):
                print(f"{number}. {label}")

            while True:
                choice = input("Choose an option: ").strip()
                if choice.isdigit() and 1 <= int(choice) <= len(scene["choices"]):
                    scene_id = scene["choices"][int(choice) - 1][1]
                    break
                print(f"Please enter a number from 1 to {len(scene['choices'])}.")

        print(f"\n{SCENES[scene_id]['text']}")
        while True:
            replay = input("Play again? (y/n): ").strip().lower()
            if replay in {"y", "n"}:
                break
            print("Please enter y or n.")
        if replay == "n":
            print("Thanks for playing!")
            return


if __name__ == "__main__":
    play_game()
