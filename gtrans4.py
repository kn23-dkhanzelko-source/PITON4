import asyncio
from mypackage.module_gtrans4 import TransLate, LangDetect, CodeLang, LanguageList


async def main():
    text = "Hello world"

    # Переклад
    translated = await TransLate(text, "auto", "uk")
    print("Translated:", translated)

    # Визначення мови
    detected = await LangDetect(text, "all")
    print("Detected:", detected)

    # Код мови
    code = CodeLang("english")
    print("Code for English:", code)

    # Список мов
    print("\nLanguage list:")
    await LanguageList("screen", "Hello")


if __name__ == "__main__":
    asyncio.run(main())