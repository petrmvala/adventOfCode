# Advent of Code

## How to use

No fancy. For each day:

- create folder `YYYY_DD/`
- cd `YYYY_DD/`
- `touch main{,_test}.go data.txt`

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
