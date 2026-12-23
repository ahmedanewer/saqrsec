package sandbox

import (
	"context"
	"sync"
	"testing"
)

// Tasks are set up concurrently, and each setup resolves the host roots the
// extra bind policy refuses. Run under the race detector.
func TestBuildExtraBindPolicyConcurrentTasks(t *testing.T) {
	b := newExtraBindsBackend(t, DockerConfig{
		WorkspaceRoot: "/app/data/tasks",
		AuditRoot:     "/app/data/egress-audit",
		KeysRoot:      "/app/saqr-keys",
	}, selfMountsHandlerFunc([]mountPair{
		{Type: "bind", Source: "/opt/saqrsec/data/tasks", Destination: "/app/data/tasks"},
		{Type: "bind", Source: "/opt/saqrsec/data/egress-audit", Destination: "/app/data/egress-audit"},
		{Type: "bind", Source: "/opt/saqrsec/saqr-keys", Destination: "/app/saqr-keys"},
	}))
	var wg sync.WaitGroup
	for i := 0; i < 8; i++ {
		wg.Add(1)
		go func() {
			defer wg.Done()
			p := b.buildExtraBindPolicy(context.Background())
			for _, want := range []string{"/opt/saqrsec/data/tasks", "/opt/saqrsec/data/egress-audit", "/opt/saqrsec/saqr-keys"} {
				if !pathInSlice(p.refusedHostRoots, want) {
					t.Errorf("refused host roots %v miss %s", p.refusedHostRoots, want)
				}
			}
		}()
	}
	wg.Wait()
	if got := b.resolveHostKeysRoot(context.Background()); got != "/opt/saqrsec/saqr-keys" {
		t.Fatalf("host keys root = %q, want /opt/saqrsec/saqr-keys", got)
	}
}
