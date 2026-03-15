from translator.module3 import TransLate, LangDetect, CodeLang, LanguageList

def main():

    with open("text.txt", "r", encoding="utf-8") as f:
        text = f.read()

    print("Original text:\n")
    print(text)

    lang = LangDetect(text, "all")
    print("\nDetected language:", lang)

    translated = TransLate(text, "auto", "hi")

    print("\nTranslated text (Hindi):\n")
    print(translated)

    print("\nCode for Hindi:", CodeLang("hindi"))

    print("\nLanguage list:")
    LanguageList("screen", "Добрий день")


if __name__ == "__main__":
    main()