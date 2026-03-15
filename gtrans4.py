import asyncio
from translator.module1 import TransLate, LangDetect, CodeLang, LanguageList

async def main():

    with open("text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    print("Original text:\n")
    print(text)

    lang = await LangDetect(text, "all")
    print("\nDetected language:", lang)

    translated = await TransLate(text, "auto", "hi")

    print("\nTranslated text (Hindi):\n")
    print(translated)

    print("\nCode for Hindi:", CodeLang("hindi"))

    print("\nLanguage list:")
    await LanguageList("screen", "Добрий день")


asyncio.run(main())