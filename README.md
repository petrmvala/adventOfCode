# Advent of Code

## How to use

No fancy. For each day:

- `make YYYY_DD` (creates the folder with `main.py`, `test_main.py`, `data.txt`, `test.txt`)
- cd `YYYY_DD/`

### Golang

- `go test -v`
- `go fmt`
- `go run main.go`

### Python:

Without env:

```
#!/usr/bin/env -S uv run
```

- Run file: `./main.py`
- Run test: `uv run --with=pytest pytest main.py`
