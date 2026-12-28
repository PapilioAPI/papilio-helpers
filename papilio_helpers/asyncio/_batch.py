from asyncio import Task, TaskGroup
from collections.abc import AsyncGenerator, Callable, Coroutine, Iterable
from typing import TypeVar

from .._internal._batch import batched

A = TypeVar("A")
T = TypeVar("T")


async def _run(
    call: Callable[[A], Coroutine[object, object, T]],
    batch: tuple[A, ...],
) -> list[Task[T]]:
    tasks: list[Task[T]] = []
    async with TaskGroup() as group:
        for item in batch:
            operation = call(item)
            task = group.create_task(operation)
            tasks.append(task)
    return tasks


async def ordered(
    call: Callable[[A], Coroutine[object, object, T]],
    items: Iterable[A],
    /,
    *,
    limit: int,
) -> AsyncGenerator[T, None]:
    if limit < 1:
        raise ValueError("limit must be at least one")

    # Close the group before yielding so early exit leaves no open group.
    for batch in batched(items, limit):
        for task in await _run(call, batch):
            yield task.result()
