package main

import (
	"encoding/json"
	"fmt"
	"time"
)

type ClickstreamEvent struct {
	Channel   string  `json:"channel"`
	Campaign  string  `json:"campaign"`
	Spend     float64 `json:"spend"`
	Revenue   float64 `json:"revenue"`
	Timestamp string  `json:"timestamp"`
}

func main() {
	event := ClickstreamEvent{
		Channel:   "meta",
		Campaign:  "flash-sale-warm-audiences",
		Spend:     1240.50,
		Revenue:   4125.90,
		Timestamp: time.Now().UTC().Format(time.RFC3339),
	}

	payload, _ := json.MarshalIndent(event, "", "  ")
	fmt.Println(string(payload))
}
