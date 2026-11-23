"""Redis test data: each record is a hash at  <prefix>:<dataset>:<key>,
and the set  <prefix>:<dataset>:keys  lists the record keys in order.

REDIS_MODE=auto uses a real Redis server when one answers at REDIS_URL and
otherwise falls back to fakeredis, an in-memory Redis implementation, so the
suite still runs on machines without Redis installed.
"""
from __future__ import annotations

import logging

import redis

from .base import DataSource, Record

log = logging.getLogger(__name__)


def connect(url: str, mode: str = "auto") -> tuple[redis.Redis, str]:
    """Return a Redis client and a label saying which backend it is."""
    if mode in ("auto", "real"):
        client = redis.Redis.from_url(url, decode_responses=True, socket_connect_timeout=1)
        try:
            client.ping()
            return client, f"redis server at {url}"
        except (redis.exceptions.ConnectionError, redis.exceptions.TimeoutError, OSError):
            if mode == "real":
                raise
            log.warning("No Redis server at %s; using in-memory fakeredis", url)
    import fakeredis  # imported lazily: only needed for the fallback

    return fakeredis.FakeRedis(decode_responses=True), "fakeredis (in-memory)"


class RedisDataSource(DataSource):
    name = "redis"

    def __init__(self, client: redis.Redis, prefix: str, backend: str = "redis"):
        self.client = client
        self.prefix = prefix
        self.backend = backend

    def _index(self, dataset: str) -> str:
        return f"{self.prefix}:{dataset}:keys"

    def _record(self, dataset: str, key: str) -> str:
        return f"{self.prefix}:{dataset}:{key}"

    def get_all(self, dataset: str) -> list[Record]:
        keys = self.client.zrange(self._index(dataset), 0, -1)
        return [self.get(dataset, k) for k in keys]

    def get(self, dataset: str, key: str) -> Record:
        record = self.client.hgetall(self._record(dataset, key))
        if not record:
            raise KeyError(f"No record '{key}' in Redis dataset '{dataset}' ({self.backend})")
        return record

    def load(self, dataset: str, records: list[Record]) -> None:
        """Write records (used by the seeding step)."""
        pipe = self.client.pipeline()
        pipe.delete(self._index(dataset))
        for order, record in enumerate(records):
            key = str(record["key"])
            name = self._record(dataset, key)
            pipe.delete(name)
            pipe.hset(name, mapping={k: "" if v is None else str(v) for k, v in record.items()})
            pipe.zadd(self._index(dataset), {key: order})
        pipe.execute()

    def close(self) -> None:
        self.client.close()
