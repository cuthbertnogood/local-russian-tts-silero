"""
Простой пример озвучки текста с помощью Silero TTS.
Использование:
    pip install silero torch torchaudio soundfile
    python tts_example.py
"""

from silero import silero_tts
import soundfile as sf


def generate_speech(
    text: str,
    speaker: str = "xenia",
    sample_rate: int = 48000,
    output: str = "output.wav",
):
    print(f"Загрузка модели Silero (speaker={speaker})...")
    model, _ = silero_tts(language="ru", speaker="v5_6_ru")

    print("Генерация речи...")
    audio = model.apply_tts(
        text=text,
        speaker=speaker,
        sample_rate=sample_rate,
        put_accent=True,
        put_yo=True,
    )

    sf.write(output, audio.numpy(), sample_rate)
    print(f"Файл сохранён: {output}")


if __name__ == "__main__":
    example_text = (
        "Здравствуйте! Это демонстрация локальной озвучки "
        "слайдов с помощью Silero TTS на русском языке. "
        "Модель работает на CPU и поддерживает автоматические ударения."
    )
    generate_speech(example_text)
