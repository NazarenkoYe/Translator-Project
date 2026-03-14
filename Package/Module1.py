import asyncio
from googletrans import Translator, LANGUAGES

translator = Translator()

async def TransLate(text: str, lang: str):
    try:
        if lang.lower() in LANGUAGES:
            lang_code = lang.lower()
        else:
            lang_code = None
            for code, name in LANGUAGES.items():
                if name.lower() == lang.lower():
                    lang_code = code
                    break
        if not lang_code:
            return "Error: Unsupported language."
        result = await asyncio.to_thread(translator.translate, text, dest=lang_code)        
        return result.text
    except Exception as e:
        return f"Translation error: {e}"

async def LangDetect(text: str):
    try:
        detection = await asyncio.to_thread(translator.detect, text)       
        return detection.lang, detection.confidence
    except Exception as e:
        return None, f"Detection error: {e}"

def CodeLang(lang: str):
    if not lang:
        return None
    lang = lang.strip().lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return None

async def LanguageList(out="screen", text=None):
    try:
        rows = []
        i = 1
        for code, name in LANGUAGES.items():
            if text:
                tr = await asyncio.to_thread(translator.translate, text, dest=code)
                rows.append((i, name, code, tr.text))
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