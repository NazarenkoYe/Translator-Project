from deep_translator import GoogleTranslator
from langdetect import detect

LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)

def TransLate(text, scr, dest):
    """
    Функція повертає текст перекладений на задану мову, або повідомлення про помилку.
    """
    try:
        return GoogleTranslator(source=scr, target=dest).translate(text)
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text, mode="lang"):
    """
    Функція визначає мову та коефіцієнт довіри для заданого тексту, або повертає повідомлення про помилку..
    """
    try:
        lang = detect(text)
        if mode == "lang":
            return lang
        elif mode == "confidence":
            return "Not supported"
        else:
            return f"{lang} (confidence: N/A)"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang):
    """
    Функція повертає код мови (відповідно до таблиці), якщо в параметрі lang міститься назва мови, 
    або повертає назву мови, якщо в параметрі lang міститься її код, або повідомлення про помилку
    """
    try:
        lang = lang.lower()
        if lang in LANGUAGES:
            return LANGUAGES[lang]
        for code, name in LANGUAGES.items():
            if name.lower() == lang:
                return code
        return "Language not found"
    except Exception as e:
        return f"Error: {e}"

def LanguageList(out="screen", text=None):
    """
    Виводить в файл або на екран таблицю всіх мов, що підтримуються, 
    та їх кодів, а також текст, перекладений на цю мову. 
    Повертає ‘Ok’, якщо всі операції виконані, або повідомлення про помилку.
    """
    try:
        rows = []
        i = 1
        for code, name in LANGUAGES.items():
            if text:
                tr = GoogleTranslator(source="auto", target=code).translate(text)
                rows.append((i, name, code, tr))
            else:
                rows.append((i, name, code))
            i += 1

        if out == "screen":
            print(f"{'N':<3}{'Language':<15}{'ISO':<10}{'Text'}")
            print("-" * 60)
            for r in rows[:6]:
                if text:
                    print(f"{r[0]:<3}{r[1]:<15}{r[2]:<10}{r[3]}")
                else:
                    print(f"{r[0]:<3}{r[1]:<15}{r[2]:<10}")
            print("..............")
        elif out == "file":
            with open("languages_deep.txt", "w", encoding="utf8") as f:
                for r in rows:
                    if text:
                        f.write(f"{r[0]} {r[1]} {r[2]} {r[3]}\n")
                    else:
                        f.write(f"{r[0]} {r[1]} {r[2]}\n")

        return "Ok"
    except Exception as e:
        return f"Error: {e}"