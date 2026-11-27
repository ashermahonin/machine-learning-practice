"""Пример работы с файлом во временной папке."""

from tempfile import TemporaryDirectory

from homework_04.media import AudioFile
from homework_04.storage import LocalStorage


def main():
    with TemporaryDirectory() as directory:
        audio = AudioFile(
            name="demo.wav",
            owner="Автор записи",
            storage=LocalStorage(directory),
            duration=2,
            sample_rate=48_000,
        )
        audio.save(b"first version")
        print(f"Создан {audio.name}, размер {audio.size} байт.")
        audio.save(b"second version")
        print("Прочитано после обновления:", audio.read())
        samples = audio.extract_features()["estimated_samples_per_channel"]
        print(f"По метаданным получается {samples} отсчётов на канал.")
        audio.delete()
        print(f"Файл {audio.name} удалён.")


if __name__ == "__main__":
    main()
