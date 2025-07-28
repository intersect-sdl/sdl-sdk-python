from minio import Minio
from minio.error import S3Error
from typing import Any
from .capabilities import ObjectStore


class MinIOStore(ObjectStore):
    """
    MinIOStore implements the ObjectStore capability for object storage systems.

    This class wraps the MinIO Python SDK to provide upload, download,
    listing, and deletion of objects. It abstracts away bucket creation
    and error handling, providing a unified API for SDL services.
    """

    def __init__(
        self, endpoint: str, access_key: str, secret_key: str, secure: bool = True
    ):
        """Create a new ``MinIOStore``.

        Parameters
        ----------
        endpoint : str
            Address of the MinIO server.
        access_key : str
            Access key credential.
        secret_key : str
            Secret key credential.
        secure : bool, optional
            Use HTTPS to connect to the server, by default ``True``.
        """
        self.client = Minio(
            endpoint, access_key=access_key, secret_key=secret_key, secure=secure
        )

    def upload(self, bucket: str, file_path: str) -> str:
        """
        Upload a file to the specified bucket.

        Parameters
        ----------
        bucket : str
            The bucket name where the file will be stored.
        file_path : str
            The local file path to upload.

        Returns
        -------
        str
            The object name used in the bucket.
        """
        object_name = file_path.split("/")[-1]
        if not self.client.bucket_exists(bucket):
            self.client.make_bucket(bucket)
        self.client.fput_object(bucket, object_name, file_path)
        return object_name

    def download(self, bucket: str, file_key: str) -> bytes:
        """
        Download a file by key from a bucket.

        Parameters
        ----------
        bucket : str
            The bucket name.
        file_key : str
            The key of the file to download.

        Returns
        -------
        bytes
            The file content as bytes.
        """
        response = self.client.get_object(bucket, file_key)
        data = response.read()
        response.close()
        response.release_conn()
        return data

    def list_objects(self, bucket: str, prefix: str = "") -> Any:
        """
        List objects in a bucket with an optional prefix.

        Parameters
        ----------
        bucket : str
            The bucket name.
        prefix : str, optional
            A prefix to filter the listed objects.

        Returns
        -------
        Any
            An iterator of object information.
        """
        return self.client.list_objects(bucket, prefix=prefix, recursive=True)

    def delete(self, bucket: str, file_key: str) -> None:
        """
        Delete an object by key from a bucket.

        Parameters
        ----------
        bucket : str
            The bucket name.
        file_key : str
            The key of the file to delete.
        """
        self.client.remove_object(bucket, file_key)
