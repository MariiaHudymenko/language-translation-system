import sys
from googletrans import Translator, LANGUAGES

if sys.version_info >= (3, 13):
    raise Exception("googletrans==3.1.0a0 не підтримує Python 3.13 або новіший")

translator = Translator()


def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        result = translator.translate(text, src=scr, dest=dest)
        return result.text

    except Exception as e:
        return f"Error: {e}"


def LangDetect(text: str, set: str = "all") -> str:
    try:
        result = translator.detect(text)

        if set == "lang":
            return result.lang

        elif set == "confidence":
            return str(result.confidence)

        else:
            return f"{result.lang} ({result.confidence})"

    except Exception as e:
        return f"Error: {e}"


def CodeLang(lang: str) -> str:
    try:
        for code, name in LANGUAGES.items():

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

        for code, name in LANGUAGES.items():

            if text:
                tr = translator.translate(text, dest=code)
                rows.append((i, name.capitalize(), code, tr.text))
            else:
                rows.append((i, name.capitalize(), code))

            i += 1

        if out == "screen":

            if text:

                print(f"{'N':<3} {'Language':<15} {'ISO-639 code':<12} Text")
                print("-"*55)

                for r in rows:
                    print(f"{r[0]:<3} {r[1]:<15} {r[2]:<12} {r[3]}")

            else:

                print(f"{'N':<3} {'Language':<15} {'ISO-639 code'}")
                print("-"*35)

                for r in rows:
                    print(f"{r[0]:<3} {r[1]:<15} {r[2]}")

        elif out == "file":

            with open("languages.txt", "w", encoding="utf-8") as f:

                if text:
                    f.write(f"{'N':<3} {'Language':<15} {'ISO-639 code':<12} Text\n")
                    f.write("-"*55 + "\n")

                    for r in rows:
                        f.write(f"{r[0]:<3} {r[1]:<15} {r[2]:<12} {r[3]}\n")

                else:
                    f.write(f"{'N':<3} {'Language':<15} {'ISO-639 code'}\n")
                    f.write("-"*35 + "\n")

                    for r in rows:
                        f.write(f"{r[0]:<3} {r[1]:<15} {r[2]}\n")

        return "Ok"

    except Exception as e:
        return f"Error: {e}"