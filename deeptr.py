from Package.Module3 import TransLate, LangDetect, CodeLang, LanguageList


def main():

    text = "Доброго дня. Як справи?"
    print("Original text:")
    print(text)
    print()
    print("Language detection:")
    print(LangDetect(text))
    print()
    print("Translation examples:")
    print("English:", TransLate(text, "auto", "en"))
    print("German:", TransLate(text, "auto", "de"))
    print()
    print("CodeLang examples:")
    print("Code for 'english':", CodeLang("english"))
    print("Language for 'en':", CodeLang("en"))
    print()
    print("Language list with translation:")
    LanguageList("screen", text)

if __name__ == "__main__":
    main()