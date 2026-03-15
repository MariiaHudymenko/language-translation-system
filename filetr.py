import json
import os

from translator.module3 import TransLate, LangDetect


def main():

    try:

        with open("config.json", "r", encoding="utf-8") as f:
            config = json.load(f)

        filename = config["file"]
        language = config["language"]
        module = config["module"]
        output = config["output"]
        sentence_limit = config["sentences"]

        if not os.path.exists(filename):
            print("File not found")
            return

        with open(filename, "r", encoding="utf-8") as f:
            text = f.read()

        size = os.path.getsize(filename)
        chars = len(text)
        sentences = text.count(".")

        lang = LangDetect(text, "lang")

        print("File:", filename)
        print("Size:", size)
        print("Characters:", chars)
        print("Sentences:", sentences)
        print("Language:", lang)

        parts = text.split(".")
        text_to_translate = ".".join(parts[:sentence_limit])

        translated = TransLate(text_to_translate, "auto", language)

        if output == "screen":

            print("\nTranslation language:", language)
            print("Module used:", module)

            print("\nOriginal text:\n")
            print(text_to_translate)

            print("\nTranslated text:\n")
            print(translated)

        elif output == "file":

            new_filename = filename + "_" + language + ".txt"

            with open(new_filename, "w", encoding="utf-8") as f:
                f.write(translated)

            print("Ok")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    main()