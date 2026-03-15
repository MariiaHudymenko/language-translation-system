# Використання інструментів пакету googletrans 4.0.2
from googletrans import Translator, LANGUAGES

translator = Translator()


async def TransLate(text: str, scr: str, dest: str) -> str:

    try:
        result = translator.translate(text, src=scr, dest=dest)
        return result.text

    except Exception as e:
        return f"Error: {e}"


async def LangDetect(text: str, set: str = "all") -> str:

    try:
        detection = translator.detect(text)

        if set == "lang":
            return detection.lang

        elif set == "confidence":
            return str(detection.confidence)

        else:
            return f"{detection.lang} ({detection.confidence})"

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


async def LanguageList(out="screen", text=None):

    try:
        rows = []

        for code, name in LANGUAGES.items():

            if text:
                tr = translator.translate(text, dest=code)
                rows.append((name, code, tr.text))
            else:
                rows.append((name, code))

        if out == "screen":

            if text:
                print(f"{'Language':20}{'Code':10}{'Translation'}")
                for r in rows:
                    print(f"{r[0]:20}{r[1]:10}{r[2]}")

            else:
                print(f"{'Language':20}{'Code'}")
                for r in rows:
                    print(f"{r[0]:20}{r[1]}")

        elif out == "file":

            with open("languages.txt", "w", encoding="utf-8") as f:

                for r in rows:
                    f.write(str(r) + "\n")

        return "Ok"

    except Exception as e:
        return f"Error: {e}"