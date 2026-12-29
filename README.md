Last updated: 2026-12-08

# مكتبة textsage للغة APL

مكتبة textsage للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `textsage`.

## التثبيت

```
عمار مكتبة تحميل textsage
```

أو من داخل مشروعك:

```apl
استورد textsage
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `textsage`، فلازم تكون متسطبة:

```
pip install textsage
```

## الكلمات اللي بتضيفها

**10 عنصراً عربياً** (الدوال: 8، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تيكستساج_بانداس_وتيلس_ترانسفورم_داتافرام` | `textsage.pandas_utils.transform_dataframe` | دالة |
| `تيكستساج_سيتوب_ولاما_بول_موديل` | `textsage.setup_ollama.pull_model` | دالة |
| `تيكستساج_سيتوب_ولاما_هل_ولاما_ينستاليد` | `textsage.setup_ollama.is_ollama_installed` | دالة |
| `تيكستساج_سيتوب_ولاما_ينستال_ولاما` | `textsage.setup_ollama.install_ollama` | دالة |
| `تيكستساج_سيتوب_ولاما_ينسور_ولاما_سيتوب` | `textsage.setup_ollama.ensure_ollama_setup` | دالة |
| `تيكستساج_لم_وتيلس_اناليز_سينتيمينت` | `textsage.llm_utils.analyze_sentiment` | دالة |
| `تيكستساج_لم_وتيلس_سوماريز_نص` | `textsage.llm_utils.summarize_text` | دالة |
| `تيكستساج_لم_وتيلس_يكستراكت_مفتاح_فراسيس` | `textsage.llm_utils.extract_key_phrases` | دالة |
| `تيكستساج_سيتوب_ولاما_ولاما_LINUX_ينستال_URL` | `textsage.setup_ollama.OLLAMA_LINUX_INSTALL_URL` | ثابت |
| `تيكستساج_سيتوب_ولاما_ولاما_ينستال_URL` | `textsage.setup_ollama.OLLAMA_INSTALL_URL` | ثابت |
