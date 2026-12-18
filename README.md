# Локальная озвучка на русском языке (Silero TTS)

Репозиторий с инструкцией по установке **Silero TTS** для локальной озвучки слайдов и текста на русском языке.

Подходит для установки на хост **Grok Bot** (cloud computer) или любой другой машине с Python.

## Почему Silero?

- Лучшая поддержка русского языка среди open-source TTS
- Автоматическая расстановка ударений и омографов
- Несколько голосов (aidar, baya, kseniya, xenia, eugene)
- Очень быстрый на CPU
- Поддержка SSML, вопросов, восклицаний
- Модель ~140 МБ

**Лицензия**: CC BY-NC 4.0 (только некоммерческое использование). Для коммерческих проектов смотрите альтернативы ниже.

## Быстрая установка

### 1. Установите зависимости

```bash
pip install silero torch torchaudio soundfile
```

(На хосте Grok Bot обычно уже есть Python и pip.)

### 2. Простой скрипт озвучки

Создайте файл `tts.py`:

```python
from silero import silero_tts
import soundfile as sf
import torch

def generate_speech(text: str, speaker: str = "xenia", sample_rate: int = 48000, output: str = "output.wav"):
    model, _ = silero_tts(language="ru", speaker="v5_6_ru")  # или v5_ru
    audio = model.apply_tts(
        text=text,
        speaker=speaker,
        sample_rate=sample_rate,
        put_accent=True,
        put_yo=True
    )
    # audio — torch.Tensor
    sf.write(output, audio.numpy(), sample_rate)
    print(f"Готово: {output}")

if __name__ == "__main__":
    text = "Здравствуйте! Это пример озвучки слайда с помощью Silero TTS."
    generate_speech(text)
```

Запуск:

```bash
python tts.py
```

### Доступные голоса (v5_6_ru / v5_ru)

- `aidar` — мужской
- `baya` — женский
- `kseniya` — женский
- `xenia` — женский (рекомендуется)
- `eugene` — мужской

Частоты дискретизации: 8000, 24000, 48000.

### Дополнительно

- Для лучшего ударения можно ставить `+` перед ударной гласной: `zамок` → `z+амок`.
- SSML поддерживается (см. [wiki Silero](https://github.com/snakers4/silero-models/wiki/SSML)).
- Официальный репозиторий: https://github.com/snakers4/silero-models

## Обзор альтернативных моделей с Hugging Face

Если нужна лицензия для коммерческого использования или ещё больше лёгкий вариант:

### tiny-voca-ru (Apache-2.0, самый лёгкий)
- https://huggingface.co/egnch/tiny-voca-ru
- ~4.5M параметров (~20 МБ), 80–115× realtime на CPU
- Голоса: F / M
- `pip install "tiny-voca-ru[torch]"`

### canora-russian (Apache-2.0)
- https://huggingface.co/empiriolabsai/canora-russian
- 82M параметров, голос vera, хорошая естественность
- Работает через пакет `kokoro`

### kokoro-ru
- https://huggingface.co/zaakirio/kokoro-ru
- 82M параметров, 3 голоса (Sveta, Masha, Dima), ~9.8× realtime на CPU
- Лицензия OpenRAIL (проверьте условия)

### facebook/mms-tts-rus
- https://huggingface.co/facebook/mms-tts-rus
- Простой через `transformers`

### F5-TTS_RUSSIAN / XTTS-v2
- Более высокое качество и клонирование голоса, но тяжелее (требуют больше ресурсов / GPU)

## Использование на хосте Grok Bot

1. Установите пакеты через терминал хоста.
2. Сохраните скрипт в `/workspace` или другой папке.
3. Вызывайте из агента / routine при озвучке текста слайдов.
4. Аудиофайлы можно сохранять и отдавать пользователю.

## Лицензии

- Silero: CC BY-NC 4.0 (non-commercial)
- tiny-voca-ru, canora-russian: Apache-2.0
- Всегда проверяйте лицензию конкретной модели перед использованием

---

Создано для локальной озвучки слайдов на хосте Grok Bot.
