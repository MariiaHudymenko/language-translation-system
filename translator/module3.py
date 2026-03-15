# Використання інструментів пакету deep_translator
from deep_translator import GoogleTranslator
from langdetect import detect
from deep_translator.constants import GOOGLE_LANGUAGES_TO_CODES


def TransLate(text: str, scr: str, dest: str) -> str:
    try:

        if scr == "auto":
            scr = detect(text)

        result = GoogleTranslator(source=scr, target=dest).translate(text)

        return result

    except Exception as e:
        return f"Error: {e}"


def LangDetect(text: str, set: str = "all") -> str:
    try:

        lang = detect(text)

        if set == "lang":
            return lang

        elif set == "confidence":
            return "Not available"

        else:
            return lang

    except Exception as e:
        return f"Error: {e}"


def CodeLang(lang: str) -> str:
    try:

        for name, code in GOOGLE_LANGUAGES_TO_CODES.items():

            if lang.lower() == name.lower():
                return code

            if lang.lower() == code.lower():
                return name

        return "Language not found"

    except Exception as e:
        return f"Error: {e}"


def LanguageList(out: str = "screen", text: str = None) -> str:
    try:

        rows = []
        i = 1

        for name, code in GOOGLE_LANGUAGES_TO_CODES.items():

            if text:

                tr = GoogleTranslator(source="auto", target=code).translate(text)

                rows.append((i, name.capitalize(), code, tr))

            else:

                rows.append((i, name.capitalize(), code))

            i += 1

        if out == "screen":

            if text:

                print(f"{'N':<3} {'Language':<15} {'ISO-639 code':<12} Text")
                print("-" * 55)

                for r in rows:
                    print(f"{r[0]:<3} {r[1]:<15} {r[2]:<12} {r[3]}")

            else:

                print(f"{'N':<3} {'Language':<15} {'ISO-639 code'}")
                print("-" * 35)

                for r in rows:
                    print(f"{r[0]:<3} {r[1]:<15} {r[2]}")

        elif out == "file":

            with open("languages.txt", "w", encoding="utf-8") as f:

                if text:

                    f.write(f"{'N':<3} {'Language':<15} {'ISO-639 code':<12} Text\n")
                    f.write("-" * 55 + "\n")

                    for r in rows:
                        f.write(f"{r[0]:<3} {r[1]:<15} {r[2]:<12} {r[3]}\n")

                else:

                    f.write(f"{'N':<3} {'Language':<15} {'ISO-639 code'}\n")
                    f.write("-" * 35 + "\n")

                    for r in rows:
                        f.write(f"{r[0]:<3} {r[1]:<15} {r[2]}\n")

        return "Ok"

    except Exception as e:
        return f"Error: {e}"