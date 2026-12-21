"""Thread-safe background execution context, cancellation, and queue-pumped runner."""

from __future__ import annotations

import queue
import threading
from typing import Any, Callable


class TaskCancelledError(Exception):
    """Raised cleanly when a user cancels an active PDF job."""


class TaskContext:
    """Thread-safe progress/log/cancellation bridge passed to core PDF functions."""

    def __init__(
        self,
        cancel_event: threading.Event | None = None,
        on_progress: Callable[[float, str], None] | None = None,
        on_log: Callable[[str, str], None] | None = None,
    ) -> None:
        self.cancel_event = cancel_event or threading.Event()
        self._on_progress = on_progress
        self._on_log = on_log

    def is_cancelled(self) -> bool:
        return self.cancel_event.is_set()

    def check_cancel(self) -> None:
        if self.cancel_event.is_set():
            raise TaskCancelledError("Task cancelled by user.")

    def progress(self, percent: float, message: str = "") -> None:
        self.check_cancel()
        if self._on_progress:
            clamped = max(0.0, min(100.0, float(percent)))
            self._on_progress(clamped, message)

    def log(self, level: str, message: str) -> None:
        if self._on_log:
            self._on_log(level.upper(), message)

    def debug(self, message: str) -> None:
        self.log("DEBUG", message)

    def info(self, message: str) -> None:
        self.log("INFO", message)

    def warn(self, message: str) -> None:
        self.log("WARN", message)

    def error(self, message: str) -> None:
        self.log("ERROR", message)

    def success(self, message: str) -> None:
        self.log("SUCCESS", message)


class BackgroundRunner:
    """Runs one PDF job at a time in a daemon thread; UI drains events via main-thread poll_events()."""

    def __init__(self, use_queue: bool = True) -> None:
        self.use_queue = use_queue
        self._thread: threading.Thread | None = None
        self._cancel_event = threading.Event()
        self._lock = threading.Lock()
        self._running = False
        self._queue: queue.Queue[tuple[str, Any]] = queue.Queue()
        self._callbacks: dict[str, Any] = {}

    @property
    def is_running(self) -> bool:
        with self._lock:
            return self._running

    def cancel(self) -> None:
        self._cancel_event.set()

    def _emit(self, kind: str, payload: Any) -> None:
        if self.use_queue:
            self._queue.put((kind, payload))
            return
        cb = self._callbacks.get(kind)
        if cb:
            if kind in ("progress", "log"):
                cb(*payload)
            elif kind == "cancelled":
                cb()
            else:
                cb(payload)

    def poll_events(self) -> bool:
        """Drain pending worker events on the calling (main UI) thread. Returns True if still active."""
        while True:
            try:
                kind, payload = self._queue.get_nowait()
            except queue.Empty:
                break
            cb = self._callbacks.get(kind)
            if cb:
                if kind in ("progress", "log"):
                    cb(*payload)
                elif kind == "cancelled":
                    cb()
                else:
                    cb(payload)
        return self.is_running or not self._queue.empty()

    def start(
        self,
        fn: Callable[[TaskContext], Any],
        on_progress: Callable[[float, str], None] | None = None,
        on_log: Callable[[str, str], None] | None = None,
        on_complete: Callable[[Any], None] | None = None,
        on_error: Callable[[Exception], None] | None = None,
        on_cancelled: Callable[[], None] | None = None,
    ) -> bool:
        with self._lock:
            if self._running:
                return False
            self._running = True
            self._cancel_event = threading.Event()
            while not self._queue.empty():
                try:
                    self._queue.get_nowait()
                except queue.Empty:
                    break
            self._callbacks = {
                "progress": on_progress,
                "log": on_log,
                "complete": on_complete,
                "error": on_error,
                "cancelled": on_cancelled,
            }

        ctx = TaskContext(
            cancel_event=self._cancel_event,
            on_progress=(lambda p, m: self._emit("progress", (p, m))) if on_progress else None,
            on_log=(lambda lvl, m: self._emit("log", (lvl, m))) if on_log else None,
        )

        def _worker() -> None:
            try:
                result = fn(ctx)
                self._emit("complete", result)
            except TaskCancelledError:
                self._emit("cancelled", None)
            except Exception as exc:
                self._emit("error", exc)
            finally:
                with self._lock:
                    self._running = False

        self._thread = threading.Thread(target=_worker, daemon=True)
        self._thread.start()
        return True
