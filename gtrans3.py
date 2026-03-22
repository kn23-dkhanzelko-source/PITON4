from mypackage.module_gtrans3 import TransLate, LangDetect, CodeLang, LanguageList

def main():
    text = "Hello world"

    print("Translated:", TransLate(text, "auto", "uk"))
    print("Detected:", LangDetect(text))
    print("Code for English:", CodeLang("english"))

    print("\nLanguage list:")
    LanguageList("screen")

if __name__ == "__main__":
    main()