// Builds the calculator from calculator/page.html and calculator/model.json.
//
//	go run ./cmd/build [standalone-dir]
//
// Writes calculator/index.html (artifact) and calculator/data/<season>-<shelter>.json,
// and with an argument also <dir>/index.html (standalone page for GitHub Pages)
// and <dir>/data/. Tables are little-endian uint16, u = round((1 - log10 f)*1000),
// base64. 65535 marks an overpressure the fan cannot hold.
// Room file layout: [station][fan][phi][orient][pm]. House (inline): [season][shelter][station][pm].
package main

import (
	"encoding/base64"
	"encoding/binary"
	"encoding/json"
	"math"
	"os"
	"path/filepath"
	"strings"
)

type model struct {
	Pms      []float64                               `json:"pms"`
	Phis     []float64                               `json:"phis"`
	Shelters []string                                `json:"shelters"`
	Seasons  []string                                `json:"seasons"`
	Orient   []string                                `json:"orient"`
	Stations []json.RawMessage                       `json:"stations"`
	Fans     []json.RawMessage                       `json:"fans"`
	Room     map[string]map[string][][][][][]float64 `json:"room"`
	House    map[string]map[string][][]float64       `json:"house"`
}

func pack(v float64, buf *[]byte) {
	u := math.Round((1 - v) * 1000)
	if v <= -50 {
		u = 65535
	}
	if u < 0 {
		u = 0
	}
	if u > 65534 && v > -50 {
		u = 65534
	}
	*buf = binary.LittleEndian.AppendUint16(*buf, uint16(u))
}

func main() {
	b, err := os.ReadFile("calculator/model.json")
	if err != nil {
		panic(err)
	}
	var m model
	if err := json.Unmarshal(b, &m); err != nil {
		panic(err)
	}
	files := map[string][]byte{}
	var house []byte
	for _, se := range m.Seasons {
		for _, sh := range m.Shelters {
			var room []byte
			for _, st := range m.Room[se][sh] {
				for _, fan := range st {
					for _, ph := range fan {
						for _, or := range ph {
							for _, v := range or {
								pack(v, &room)
							}
						}
					}
				}
			}
			j, _ := json.Marshal(map[string]string{"room": base64.StdEncoding.EncodeToString(room)})
			files[se+"-"+sh+".json"] = j
			for _, st := range m.House[se][sh] {
				for _, v := range st {
					pack(v, &house)
				}
			}
		}
	}
	meta := map[string]interface{}{
		"pms": m.Pms, "phis": m.Phis, "shelters": m.Shelters, "seasons": m.Seasons,
		"orient": m.Orient, "stations": m.Stations, "fans": m.Fans,
		"houseB64": base64.StdEncoding.EncodeToString(house),
	}
	mb, _ := json.Marshal(meta)
	page, _ := os.ReadFile("calculator/page.html")
	html := strings.Replace(string(page), "__MODEL__", string(mb), 1)

	write := func(dir, page string) {
		os.MkdirAll(filepath.Join(dir, "data"), 0o755)
		os.WriteFile(filepath.Join(dir, "index.html"), []byte(page), 0o644)
		for name, d := range files {
			os.WriteFile(filepath.Join(dir, "data", name), d, 0o644)
		}
	}
	write("calculator", html)

	// standalone copy for static hosting (GitHub Pages): add the document
	// skeleton the artifact host would otherwise supply
	if len(os.Args) > 1 {
		i := strings.Index(html, "</style>") + len("</style>")
		doc := "<!doctype html>\n<html lang=\"en\">\n<head>\n<meta charset=\"utf-8\">\n" +
			"<meta name=\"viewport\" content=\"width=device-width, initial-scale=1, viewport-fit=cover\">\n" +
			"<meta name=\"description\" content=\"Cleanroom PF calculator: add more filtration or increase the positive pressure? Wind infiltration modelled from 5 years of US airport weather.\">\n" +
			"<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n" +
			html[:i] + "\n</head>\n<body>\n" + html[i:] + "\n</body>\n</html>\n"
		write(os.Args[1], doc)
	}
}
