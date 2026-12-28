# Benchmarks

## Seq

Run the comparisons with the base wheel and the Python standard library.

```sh
python benchmarks/seq.py
```

The two sides use identical callbacks and input. Both materialize the result,
and timing includes constructing the iterator pipeline. The script checks
equality, rotates the order, and reports seven-sample medians. A sample run
on Linux x86-64, CPython 3.13.7, pinned to one logical CPU:

| Operation | Items | Seq | Native Python |
| --- | ---: | ---: | ---: |
| Filter and map | 100,000 | 18.83 ms | 18.42 ms |
| Pairwise | 100,000 | 11.35 ms | 10.55 ms |
| Filter and map | 1,000,000 | 150.61 ms | 154.83 ms |
| Pairwise | 1,000,000 | 123.60 ms | 119.16 ms |

Seq delegates these operations to the same built-in iterator kernels, so
the results do not establish a general speed advantage. This benchmark
doesn't measure I/O, arbitrary window sizes, or callbacks that do real work.
