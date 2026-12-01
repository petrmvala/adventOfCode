package main

import (
	"cmp"
	"fmt"
	"log"
	"maps"
	"os"
	"slices"
	"strconv"
	"strings"
)

func main() {
	f, err := os.ReadFile("data.txt")
	if err != nil {
		log.Fatal(err)
	}
	lines := strings.Split(strings.Trim(string(f), "\n"), "\n")
	m := make(map[string]int)
	for _, line := range lines {
		m[line] = 1 + m[line]
	}
	keys := slices.SortedFunc(maps.Keys(m), func(a, b string) int {
		return cmp.Compare(m[a], m[b])
	})
	mul := func(s []string) int {
		m := 1
		for _, i := range s {
			val, err := strconv.Atoi(i)
			if err != nil {
				log.Fatal(err)
			}
			m *= val
		}
		return m
	}
	fmt.Printf("first:  %v\nsecond: %v\n", mul(keys[len(keys)-3:]), mul(keys[:3]))
}
