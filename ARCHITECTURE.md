# Papilio Helpers architecture

The package has no mandatory dependencies outside Python. Each public module
owns its inputs and its behavior. Import only the feature you need.

## Object mapping

[`mapper.to`](docs/mapper.md) inspects the destination when creating the converter.
The converter reads keys or attributes for each input and calls the destination.
The caller chooses when to iterate. Mapping one object does not allocate a batch.
Pydantic and msgspec remain optional and own validation for their respective models.

## Sequences and workers

```mermaid
flowchart TD
    Seq["seq.chunk and Seq.chunk"] --> B["_internal._batch.batched"]
    T["asyncio.thread"] --> O["asyncio._batch.ordered"]
    P["asyncio.process"] --> O
    O --> B
    T --> E["asyncio._executor"]
    P --> E
```

The sequence API checks chunk sizes at construction and preserves the source's
replay behavior. Worker streams check their concurrency limit on first use.
Both consume the same iterator primitive, which uses the standard library on
Python 3.12+ and a lazy fallback on 3.11. Only the worker layer schedules tasks,
owns concurrency and defines how results and errors are delivered.

## Discovery

- A directory listing returns every regular file in sorted order.
- A literal filename search checks directory entries before building paths.
  Its results are sorted within each root. The first spelling of a resolved
  target wins across roots.
- A known relative path needs only a direct lookup under each root.
- A Python package goes through [module discovery](papilio_helpers/discovery/modules.py).
  Recursive enumeration may import subpackages. Member selection reads the
  declared namespace and removes aliases by identity.

Run discovery during application setup. The selectors keep no filesystem cache.

## Inputs and settings

Scalar validators raise on a failed rule. Batch validation tests each row once.
Matching indexes rows by key and walks the request in its original order.
Both operations return the same immutable result type.

Pydantic Settings owns validation and merging. The file adapter selects the
source by extension. The optional Dishka provider binds a validated snapshot
at application scope. The [type aliases](papilio_helpers/types.py) do not
perform runtime validation.

See the [guide](docs/README.md) and [import changes](docs/migration.md).
