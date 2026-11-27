"""Проверка медиафайлов и хранилищ."""

import unittest
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import Mock

from homework_04.media import AudioFile, PhotoFile, VideoFile
from homework_04.storage import LocalStorage, S3Storage


class MediaTests(unittest.TestCase):
    def test_local_file_lifecycle(self):
        with TemporaryDirectory() as directory:
            folder = Path(directory) / "media"
            photo = PhotoFile(
                name="test.jpg", owner="Автор", storage=LocalStorage(folder),
                width=1920, height=1080,
            )
            photo.save(b"original")
            self.assertEqual(photo.size, 8)
            self.assertEqual((folder / photo.name).read_bytes(), b"original")

            photo.save(b"new")
            self.assertEqual(photo.read(), b"new")
            self.assertEqual(photo.size, 3)
            self.assertEqual(photo.extract_features(), {"pixel_count": 2_073_600})

            photo.delete()
            self.assertFalse((folder / photo.name).exists())
            self.assertEqual(photo.size, 0)
            with self.assertRaises(FileNotFoundError):
                photo.read()

    def test_same_media_api_with_s3(self):
        client = Mock()
        body = BytesIO(b"track")
        client.get_object.return_value = {"Body": body}
        audio = AudioFile(
            name="track.wav", owner="Автор", storage=S3Storage(client, "media"),
            duration=2, sample_rate=48_000,
        )

        audio.save(b"track")
        client.put_object.assert_called_once_with(Bucket="media", Key="track.wav", Body=b"track")
        self.assertEqual(audio.read(), b"track")
        client.get_object.assert_called_once_with(Bucket="media", Key="track.wav")
        self.assertTrue(body.closed)
        self.assertEqual(audio.extract_features()["estimated_samples_per_channel"], 96_000)
        audio.delete()
        client.delete_object.assert_called_once_with(Bucket="media", Key="track.wav")

    def test_failed_storage_operations_preserve_size(self):
        client = Mock()
        photo = PhotoFile(
            name="photo.jpg", owner="Автор", storage=S3Storage(client, "media"),
            width=100, height=100,
        )
        photo.save(b"old")
        client.put_object.side_effect = OSError("Сервис недоступен")
        with self.assertRaises(OSError):
            photo.save(b"replacement")
        client.delete_object.side_effect = OSError("Сервис недоступен")
        with self.assertRaises(OSError):
            photo.delete()
        self.assertEqual(photo.size, 3)

    def test_video_features(self):
        video = VideoFile(
            name="video.mp4", owner="Автор", storage=LocalStorage("."),
            width=1920, height=1080, duration=2.5, fps=24,
        )
        self.assertEqual(
            video.extract_features(), {"pixels_per_frame": 2_073_600, "estimated_frames": 60},
        )

    def test_file_name_cannot_be_a_path(self):
        for name in ("", ".", "..", "../test.jpg", "/test.jpg", r"C:\test.jpg"):
            with self.subTest(name=name), self.assertRaises(ValueError):
                PhotoFile(
                    name=name, owner="Автор", storage=LocalStorage("."),
                    width=100, height=100,
                )


if __name__ == "__main__":
    unittest.main(verbosity=2)
