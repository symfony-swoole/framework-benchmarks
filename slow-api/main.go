// The other service an application waits for: GET /wait/{ms} answers a small JSON document after that many
// milliseconds, to any number of clients at once.
package main

import (
	"fmt"
	"net/http"
	"strconv"
	"time"
)

func main() {
	http.HandleFunc("GET /wait/{ms}", func(w http.ResponseWriter, r *http.Request) {
		ms, err := strconv.Atoi(r.PathValue("ms"))
		if err != nil || ms < 0 || ms > 60000 {
			http.Error(w, "0 to 60000 milliseconds", http.StatusBadRequest)
			return
		}
		select {
		case <-time.After(time.Duration(ms) * time.Millisecond):
		case <-r.Context().Done():
			return
		}
		w.Header().Set("Content-Type", "application/json")
		fmt.Fprintf(w, `{"status":"ok","waited_ms":%d}`, ms)
	})
	panic(http.ListenAndServe(":8080", nil))
}
