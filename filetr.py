import json
import os
import asyncio

from mypackage.module_gtrans4 import TransLate as g4_translate
from mypackage.module_gtrans3 import TransLate as g3_translate
from mypackage.module_deep import TransLate as d_translate


def read_sentences(text, limit):
    sentences = text.split(".")
    return ".".join(sentences[:limit])


async def main():
    try:
        with open("config.json") as f:
            config = json.load(f)

        filename = config["file"]

        if not os.path.exists(filename):
            print("File not found")
            return

        with open(filename, encoding="utf-8") as f:
            text = f.read()

        print("File:", filename)
        print("Size:", os.path.getsize(filename))
        print("Chars:", len(text))
        print("Sentences:", len(text.split(".")))

        text_part = read_sentences(text, config["sentences"])

        module = config["module"]

        if module == "gtrans4":
            translated = await g4_translate(text_part, "auto", config["lang"])
        elif module == "gtrans3":
            translated = g3_translate(text_part, "auto", config["lang"])
        else:
            translated = d_translate(text_part, "auto", config["lang"])

        if config["output"] == "screen":
            print("\nTranslated text:")
            print(translated)
        else:
            new_file = f"{filename}_{config['lang']}.txt"
            with open(new_file, "w", encoding="utf-8") as f:
                f.write(translated)
            print("Ok")

    except Exception as e:
        print("Error:", e)


if __name__ == "__main__":
    asyncio.run(main())