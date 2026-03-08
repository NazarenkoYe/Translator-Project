import sys
import googletrans as gt

if sys.version_info >= (3, 13):
    print("Warning: googletrans 3.1.0a0 may not work correctly with Python 3.13 or newer.")

translator = gt.Translator()

def LangDetect(txt):
    """
    Функція визначає мову та коефіцієнт довіри для заданого тексту, або повертає повідомлення про помилку..
    """
    try:
        inf = translator.detect(txt)
        return f"Detected(lang={inf.lang}, confidence={round(inf.confidence, 2)})"
    except Exception as e:
        return f"Error: {e}"

def TransLate(txt, lang):
    """
    Функція повертає текст перекладений на задану мову, або повідомлення про помилку.
    """
    try:
        if lang.lower() not in gt.LANGUAGES:
            for code, name in gt.LANGUAGES.items():
                if name.lower() == lang.lower():
                    lang = code
                    break
        tr = translator.translate(txt, dest=lang)
        return tr.text
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang):
    """
    Функція повертає код мови (відповідно до таблиці), якщо в параметрі lang міститься назва мови, 
    або повертає назву мови, якщо в параметрі lang міститься її код, або повідомлення про помилку
    """
    try:
        lang = lang.lower()
        if lang in gt.LANGUAGES:
            return gt.LANGUAGES[lang].capitalize()
        for code, name in gt.LANGUAGES.items():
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
        header = ["N", "Language", "ISO-639 code", "Text"]
        rows = []
        i = 1
        for code, name in gt.LANGUAGES.items():
            if text:
                tr = translator.translate(text, dest=code).text
                rows.append((i, name, code, tr))
            else:
                rows.append((i, name, code))
            i += 1
        if out == "screen":
            print(f"{'N':<3}{'Language':<15}{'ISO-639 code':<15}{'Text'}")
            print("-" * 60)
            for r in rows[:6]:
                if text:
                    print(f"{r[0]:<3}{r[1]:<15}{r[2]:<15}{r[3]}")
                else:
                    print(f"{r[0]:<3}{r[1]:<15}{r[2]:<15}")
            print("..............")
        elif out == "file":
            with open("languages.txt", "w", encoding="utf8") as f:
                f.write(f"{'N':<3}{'Language':<15}{'ISO-639 code':<15}{'Text'}\n")
                f.write("-" * 60 + "\n")
                for r in rows:
                    if text:
                        f.write(f"{r[0]:<3}{r[1]:<15}{r[2]:<15}{r[3]}\n")
                    else:
                        f.write(f"{r[0]:<3}{r[1]:<15}{r[2]:<15}\n")
        return "Ok"
    except Exception as e:
        return f"Error: {e}"