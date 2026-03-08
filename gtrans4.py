from Package.Module1 import TransLate, LangDetect, CodeLang, LanguageList

def main():
    text = "Добрий день"
    print("Original text:")
    print(text)
    print()
    print("Language detection:")
    print(LangDetect(text))
    print()
    print("Translation to English:")
    print(TransLate(text, "uk", "en"))
    print()
    print("CodeLang examples:")
    print("Code for 'english':", CodeLang("english"))
    print("Language for 'en':", CodeLang("en"))
    print()
    print("Language list with translation:")
    LanguageList("screen", text)

if __name__ == "__main__":
    main()