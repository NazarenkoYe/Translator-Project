from googletrans import Translator, LANGUAGES

translator = Translator()

def TransLate(text: str, scr: str, dest: str) -> str:
    """
    Функція повертає текст перекладений на задану мову, або повідомлення про помилку.
    """
    try:
        result = translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {e}"


def LangDetect(text: str, set: str = "all") -> str:
    """
    Функція визначає мову та коефіцієнт довіри для заданого тексту, або повертає повідомлення про помилку..
    """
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
    """
    Функція повертає код мови (відповідно до таблиці), якщо в параметрі lang міститься назва мови, 
    або повертає назву мови, якщо в параметрі lang міститься її код, або повідомлення про помилку
    """
    try:
        for code, name in LANGUAGES.items():
            if lang == name:
                return code
            if lang == code:
                return name
        return "Language not found"
    except:
        return "Error"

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
                tr = translator.translate(text, dest=code).text
                rows.append((i, name, code, tr))
            else:
                rows.append((i, name, code))
            i += 1

        if out == "screen":

            print(f"{'N':<3}{'Language':<15}{'ISO-639 code':<15}{'Text'}")
            print("-" * 50)

            for r in rows[:6]:

                if text:
                    print(f"{r[0]:<3}{r[1]:<15}{r[2]:<15}{r[3]}")
                else:
                    print(f"{r[0]:<3}{r[1]:<15}{r[2]:<15}")

            print("..............")

        elif out == "file":

            with open("languages.txt", "w", encoding="utf8") as f:

                f.write(f"{'N':<3}{'Language':<15}{'ISO-639 code':<15}{'Text'}\n")
                f.write("-" * 50 + "\n")

                for r in rows:

                    if text:
                        f.write(f"{r[0]:<3}{r[1]:<15}{r[2]:<15}{r[3]}\n")
                    else:
                        f.write(f"{r[0]:<3}{r[1]:<15}{r[2]:<15}\n")

        return "Ok"

    except Exception as e:
        return str(e)