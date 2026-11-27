"""Общие данные файла и метаданные аудио, видео и фото."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import PureWindowsPath

from homework_04.storage import Storage


@dataclass(kw_only=True)
class MediaFile(ABC):
    name: str
    owner: str
    storage: Storage
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    size: int = field(default=0, init=False)

    def __post_init__(self) -> None:
        path = PureWindowsPath(self.name)
        if not path.name or path.name == ".." or path.name != self.name:
            raise ValueError("Укажите имя файла без пути.")

    def save(self, content: bytes) -> None:
        self.storage.write(self.name, content)
        self.size = len(content)

    def read(self) -> bytes:
        return self.storage.read(self.name)

    def delete(self) -> None:
        self.storage.delete(self.name)
        self.size = 0

    @abstractmethod
    def extract_features(self) -> dict[str, int | float]:
        """Вернуть признаки, рассчитанные по заданным метаданным."""


@dataclass(kw_only=True)
class AudioFile(MediaFile):
    duration: float
    sample_rate: int

    def extract_features(self) -> dict[str, int | float]:
        return {
            "duration_seconds": self.duration,
            "estimated_samples_per_channel": round(self.duration * self.sample_rate),
        }


@dataclass(kw_only=True)
class VideoFile(MediaFile):
    duration: float
    width: int
    height: int
    fps: float

    def extract_features(self) -> dict[str, int | float]:
        return {
            "pixels_per_frame": self.width * self.height,
            "estimated_frames": round(self.duration * self.fps),
        }


@dataclass(kw_only=True)
class PhotoFile(MediaFile):
    width: int
    height: int

    def extract_features(self) -> dict[str, int | float]:
        return {"pixel_count": self.width * self.height}
