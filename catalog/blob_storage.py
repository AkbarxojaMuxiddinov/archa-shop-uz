import mimetypes
from pathlib import PurePosixPath
from urllib.parse import quote
from urllib.request import urlopen
from uuid import uuid4

from django.conf import settings
from django.core.files.base import ContentFile
from django.core.files.storage import Storage
from django.utils.deconstruct import deconstructible
from vercel.blob import sync
from vercel.blob.errors import BlobNotFoundError


@deconstructible
class BlobStorage(Storage):
    def _open(self, name, mode="rb"):
        if mode != "rb":
            raise ValueError("Only binary reading is supported.")
        with urlopen(self.url(name), timeout=30) as response:
            return ContentFile(response.read(), name=name)

    def _save(self, name, content):
        extension = PurePosixPath(name).suffix
        path = "uploads/" + uuid4().hex + extension
        result = sync.put_blob(
            path,
            content.read(),
            access="public",
            content_type=mimetypes.guess_type(path)[0] or "application/octet-stream",
        )
        return result.pathname

    def url(self, name):
        return settings.BLOB_STORE_URL.rstrip("/") + "/" + quote(name, safe="/")

    def exists(self, name):
        try:
            sync.head_blob(name)
        except BlobNotFoundError:
            return False
        return True

    def size(self, name):
        return sync.head_blob(name).size

    def delete(self, name):
        if name:
            sync.delete_blob(name)
