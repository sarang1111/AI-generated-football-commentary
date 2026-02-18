import subprocess
import json
from prompt_builder import build_prompt
from commentator_styles import STYLES
from tts import speak


# 🔹 Run Ollama locally
def run_llm(prompt):
    result = subprocess.run(
        ["C:\\Users\\Sarang\\AppData\\Local\\Programs\\Ollama\\ollama.exe", "run", "mistral"],
        input=prompt,
        capture_output=True,
        text=True,
        encoding="utf-8"
    )
    return result.stdout


def main():
    print("\n⚽ AI Football Commentary Generator\n")

    # 🔹 Load match events
    with open("events.json", "r", encoding="utf-8") as f:
        events = json.load(f)

    # 🔹 Choose commentator style
    print("Choose commentator style:")
    print("1. drury (poetic)")
    print("2. tyler (classic)")
    print("3. hype (energetic)")

    choice = input("\nEnter choice: ").strip().lower()

    # 🔹 Map input to style key
    style_map = {
        "1": "drury",
        "2": "tyler",
        "3": "hype",
        "drury": "drury",
        "tyler": "tyler",
        "hype": "hype"
    }

    style = style_map.get(choice, "drury")  # default fallback

    # 🔹 Get style instructions
    style_instruction = STYLES.get(style, STYLES["drury"])

    # 🔹 Build prompt for LLM
    prompt = build_prompt(events, style_instruction)

    print("\n🧠 Generating commentary...\n")

    # 🔹 Generate commentary from LLM
    commentary = run_llm(prompt)

    print("\n🎙️ GENERATED COMMENTARY:\n")
    print(commentary)

    # 🔹 Voice mapping for TTS
    voice_map = {
        "drury": "p226",   # deep dramatic
        "tyler": "p228",   # calm classic
        "hype": "p227"     # energetic
    }

    speaker = voice_map.get(style, "p226")

    print("\n🔊 Playing AI Commentary...\n")

    # 🔹 Speak the commentary
    speak(commentary, speaker)


# 🔹 Entry point
if __name__ == "__main__":
    main()
