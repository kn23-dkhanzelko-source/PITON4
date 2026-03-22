from mypackage.module_deep import TransLate, LangDetect, CodeLang, LanguageList

def main():
    text = "Hello world"

    print("Translated:", TransLate(text, "auto", "uk"))
    print("Detected:", LangDetect(text))
    print("Code:", CodeLang("english"))

    print("\nLanguage list:")
    LanguageList("screen")

if __name__ == "__main__":
    main()