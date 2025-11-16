from googletrans import Translator, LANGUAGES


def TransLate(text: str, lang: str) -> str:
    try:
        translator = Translator()
        lang_code = lang.lower().strip()
        
        if lang_code in LANGUAGES.values():
            for code, name in LANGUAGES.items():
                if name == lang_code:
                    lang_code = code
                    break
        elif lang_code not in LANGUAGES:
            return f"Error: Language '{lang}' not found"
        
        result = translator.translate(text, dest=lang_code)
        return result.text
    
    except Exception as e:
        return f"Translation error: {str(e)}"


def LangDetect(text: str) -> str:
    try:
        translator = Translator()
        detection = translator.detect(text)
        return f"Detected(lang={detection.lang}, confidence={detection.confidence})"
    
    except Exception as e:
        return f"Detection error: {str(e)}"


def CodeLang(lang: str) -> str:
    try:
        lang_normalized = lang.lower().strip()
        
        if lang_normalized in LANGUAGES:
            return LANGUAGES[lang_normalized].capitalize()
        
        if lang_normalized in LANGUAGES.values():
            for code, name in LANGUAGES.items():
                if name == lang_normalized:
                    return code
        
        return f"Error: Language '{lang}' not found"
    
    except Exception as e:
        return f"Error: {str(e)}"


def main():
    txt = "Доброго дня. Як справи?"
    lang = "en"
    
    print(txt)
    print(LangDetect(txt))
    print(TransLate(txt, lang))
    print(CodeLang("En"))
    print(CodeLang("English"))
    
    while True:
        user_text = input("\nEnter text to translate (or 'quit' to exit): ").strip()
        
        if user_text.lower() == 'quit':
            break
        
        if not user_text:
            continue
        
        print(f"Detection: {LangDetect(user_text)}")
        
        target_lang = input("Enter target language (name or code): ").strip()
        
        if not target_lang:
            continue
        
        print(f"Translation: {TransLate(user_text, target_lang)}")


if __name__ == "__main__":
    main()
