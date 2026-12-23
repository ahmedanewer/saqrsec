//go:build !race

package hookvm

// raceEnabled is true in a -race build; see saqr-race_on_test.go.
const raceEnabled = false
