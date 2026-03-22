from deep_translator import GoogleTranslator
from langdetect import detect, DetectorFactory

# щоб результати були стабільні
DetectorFactory.seed = 0


# 1. Переклад
def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if scr == "auto":
            translated = GoogleTranslator(source="auto", target=dest).translate(text)
        else:
            translated = GoogleTranslator(source=scr, target=dest).translate(text)

        return translated

    except Exception as e:
        return f"Error: {e}"


# 2. Визначення мови
def LangDetect(text: str, set: str = "all") -> str:
    try:
        lang = detect(text)

        if set == "lang":
            return lang
        elif set == "confidence":
            return "Not supported"
        else:
            return f"Language: {lang}, Confidence: Not supported"

    except Exception as e:
        return f"Error: {e}"


# 3. Код ↔ мова (спрощено)
LANGUAGES = {
    "en": "english",
    "uk": "ukrainian",
    "cs": "czech",
    "de": "german",
    "fr": "french",
    "es": "spanish"
}


def CodeLang(lang: str) -> str:
    try:
        lang = lang.lower()

        for code, name in LANGUAGES.items():
            if lang == name:
                return code

        if lang in LANGUAGES:
            return LANGUAGES[lang]

        return "Error: Language not found"

    except Exception as e:
        return f"Error: {e}"


# 4. Список мов
def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        lines = []
        header = f"{'Code':<10}{'Language':<20}"

        if text:
            header += f"{'Translation':<30}"

        lines.append(header)

        for code, name in LANGUAGES.items():
            line = f"{code:<10}{name:<20}"

            if text:
                translated = GoogleTranslator(source="auto", target=code).translate(text)
                line += f"{translated:<30}"

            lines.append(line)

        if out == "screen":
            for l in lines:
                print(l)

        elif out == "file":
            with open("languages_deep.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(lines))

        return "Ok"

    except Exception as e:
        return f"Error: {e}"