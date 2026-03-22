from googletrans import Translator, LANGUAGES
import asyncio

translator = Translator()

# 1. Переклад тексту
async def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        result = translator.translate(text, src=scr, dest=dest)
        return result.text
    except Exception as e:
        return f"Error: {e}"


# 2. Визначення мови
async def LangDetect(text: str, set: str = "all") -> str:
    try:
        result = translator.detect(text)

        if set == "lang":
            return result.lang
        elif set == "confidence":
            return str(result.confidence)
        else:
            return f"Language: {result.lang}, Confidence: {result.confidence}"

    except Exception as e:
        return f"Error: {e}"


# 3. Код ↔ мова
def CodeLang(lang: str) -> str:
    try:
        lang = lang.lower()

        # якщо введено назву мови
        for code, name in LANGUAGES.items():
            if lang == name:
                return code

        # якщо введено код
        if lang in LANGUAGES:
            return LANGUAGES[lang]

        return "Error: Language not found"

    except Exception as e:
        return f"Error: {e}"


# 4. Список мов
async def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        lines = []
        header = f"{'Code':<10}{'Language':<20}"

        if text:
            header += f"{'Translation':<30}"

        lines.append(header)

        for code, name in LANGUAGES.items():
            line = f"{code:<10}{name:<20}"

            if text:
                translated = translator.translate(text, dest=code)
                line += f"{translated.text:<30}"

            lines.append(line)

        # Вивід
        if out == "screen":
            for l in lines:
                print(l)

        elif out == "file":
            with open("languages.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(lines))

        return "Ok"

    except Exception as e:
        return f"Error: {e}"