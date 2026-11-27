"""Общий интерфейс для локального диска и S3."""

from abc import ABC, abstractmethod
from contextlib import closing
from pathlib import Path


class Storage(ABC):
    @abstractmethod
    def write(self, name: str, content: bytes) -> None:
        """Записать содержимое под указанным именем."""

    @abstractmethod
    def read(self, name: str) -> bytes:
        """Прочитать сохранённое содержимое."""

    @abstractmethod
    def delete(self, name: str) -> None:
        """Удалить сохранённое содержимое."""


class LocalStorage(Storage):
    def __init__(self, directory: str | Path):
        self.directory = Path(directory)

    def write(self, name: str, content: bytes) -> None:
        self.directory.mkdir(parents=True, exist_ok=True)
        (self.directory / name).write_bytes(content)

    def read(self, name: str) -> bytes:
        return (self.directory / name).read_bytes()

    def delete(self, name: str) -> None:
        (self.directory / name).unlink(missing_ok=True)


class S3Storage(Storage):
    def __init__(self, client, bucket: str):
        self.client = client
        self.bucket = bucket

    def write(self, name: str, content: bytes) -> None:
        self.client.put_object(Bucket=self.bucket, Key=name, Body=content)

    def read(self, name: str) -> bytes:
        response = self.client.get_object(Bucket=self.bucket, Key=name)
        with closing(response["Body"]) as body:
            return body.read()

    def delete(self, name: str) -> None:
        self.client.delete_object(Bucket=self.bucket, Key=name)
