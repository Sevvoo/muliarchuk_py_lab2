# Лабораторна робота №2

**Тема:** Технології контейнеризації Python-додатків: основи роботи з Docker

**Автор:** Muliarchuk

**Дата:** November 16, 2025

## Опис проекту

Цей проект демонструє контейнеризацію Python-додатку для перекладу тексту з використанням Docker.

## Структура проекту

```
muliarchuk_py_lab2/
├── translator.py           # Основна програма для локального запуску
├── muliarchuk/            # Папка для Docker-версії
│   └── translator_docker.py
├── Dockerfile             # Конфігурація Docker-контейнера
├── requirements.txt       # Залежності проекту
├── .gitignore            # Файли для ігнорування Git
└── README.md             # Цей файл
```

## Функціонал програми

Програма містить три основні функції:

1. **TransLate(text, lang)** - переклад тексту на вказану мову
   - `text`: текст для перекладу
   - `lang`: мова перекладу (назва або ISO-639 код)

2. **LangDetect(text)** - визначення мови тексту
   - Повертає мову та рівень впевненості (confidence)

3. **CodeLang(lang)** - конвертація між кодом та назвою мови
   - Якщо передано код - повертає назву
   - Якщо передано назву - повертає код

## Локальний запуск

### Створення віртуального оточення

```powershell
py -3.13 -m venv muliarchuk
.\muliarchuk\Scripts\Activate.ps1
pip install googletrans==4.0.0rc1
```

### Запуск програми

```powershell
python translator.py
```

## Запуск у Docker

### Побудова Docker-образу

```powershell
docker build -t muliarchuk .
```

### Запуск контейнера

```powershell
docker run -it muliarchuk
```

## Технічні деталі

- **Python версія (локально):** 3.13.7
- **Python версія (Docker):** 3.12
- **ОС (Docker):** Linux (Debian-based)
- **Бібліотека перекладу:** googletrans
  - Локально: 4.0.0rc1
  - Docker: 3.1.0a0

## Приклад використання

```python
txt = "Доброго дня. Як справи?"
lang = "en"

print(txt)
print(LangDetect(txt))
print(TransLate(txt, lang))
print(CodeLang("En"))
print(CodeLang("English"))
```

**Вивід:**
```
Доброго дня. Як справи?
Detected(lang=uk, confidence=1)
Good day. How are you?
English
en
```

## Вимоги

- Docker Desktop (для запуску контейнера)
- Python 3.13+ (для локального запуску)
- Інтернет-з'єднання (для роботи Google Translate API)

## Ліцензія

Навчальний проект
