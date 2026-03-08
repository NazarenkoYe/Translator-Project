from Package.Module1 import TransLate, LangDetect, CodeLang

def read_config(filename="config.txt"):
    config = {}
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                if "=" in line:
                    key, value = line.split("=")
                    config[key.strip()] = value.strip()
    except:
        print("Помилка читання конфігураційного файлу")
    return config

def count_sentences(text):
    return text.count(".") + text.count("!") + text.count("?")

def read_limited_text(filename, max_char, max_words, max_sent):
    text = ""
    chars = 0
    words = 0
    sentences = 0
    try:
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                line_chars = len(line)
                line_words = len(line.split())
                line_sent = count_sentences(line)
                if chars + line_chars > max_char:
                    break
                if words + line_words > max_words:
                    break
                if sentences + line_sent > max_sent:
                    break
                text += line
                chars += line_chars
                words += line_words
                sentences += line_sent
    except:
        print("Помилка читання текстового файлу")
    return text

def main():
    config = read_config()
    text_file = config.get("text_file")
    language = config.get("language")
    module = config.get("module")
    output = config.get("output")
    max_char = int(config.get("max_characters", 1000))
    max_words = int(config.get("max_words", 200))
    max_sent = int(config.get("max_sentences", 10))
    try:
        with open(text_file, "r", encoding="utf-8") as f:
            full_text = f.read()
    except:
        print("Файл не знайдено або помилка читання")
        return
    print("Назва файлу:", text_file)
    print("Кількість символів:", len(full_text))
    print("Кількість слів:", len(full_text.split()))
    print("Кількість речень:", count_sentences(full_text))

    lang = LangDetect(full_text, "lang")
    print("Мова тексту:", lang)

    text_to_translate = read_limited_text(
        text_file,
        max_char,
        max_words,
        max_sent
    )
    translated = TransLate(text_to_translate, "auto", language)
    if output == "screen":
        print("\nМова перекладу:", CodeLang(language))
        print("Модуль:", module)
        print("\nПерекладений текст:\n")
        print(translated)
    elif output == "file":
        new_filename = text_file + "_" + language + ".txt"
        try:
            with open(new_filename, "w", encoding="utf-8") as f:
                f.write(translated)
            print("Ok")
        except:
            print("Помилка запису файлу")

if __name__ == "__main__":
    main()