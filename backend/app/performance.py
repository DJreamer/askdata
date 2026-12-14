from __future__ import annotations

from contextlib import contextmanager
from contextvars import ContextVar
from typing import Iterator


_task_id: ContextVar[str] = ContextVar("askdata_task_id", default="-")
_stage: ContextVar[str] = ContextVar("askdata_workflow_stage", default="-")


def current_task_id() -> str:
    return _task_id.get()


def current_stage() -> str:
    return _stage.get()


@contextmanager
def bind_performance_context(task_id: str, stage: str) -> Iterator[None]:
    task_token = _task_id.set(task_id)
    stage_token = _stage.set(stage)
    try:
        yield
    finally:
        _stage.reset(stage_token)
        _task_id.reset(task_token)
