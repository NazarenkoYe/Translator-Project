import asyncio
from Package.Module1 import TransLate, LangDetect, CodeLang, LanguageList

async def main():
    text = "Добрий день"

    print("Original text:")
    print(text)
    print("\nLanguage detection:")
    print(await LangDetect(text))
    print("\nTranslation to English:")
    print(await TransLate(text, "en"))
    print("\nCodeLang examples:")
    print("Code for 'English':", CodeLang("English"))
    print("Language for 'en':", CodeLang("en"))
    print("\nLanguage list:")
    await LanguageList("screen", text)

if __name__ == "__main__":
    asyncio.run(main())