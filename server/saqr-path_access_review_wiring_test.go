package server

import (
	"context"
	"testing"

	"github.com/Autumn-27/saqrsec/agent"
	"github.com/Autumn-27/saqrsec/intercept"
	"github.com/Autumn-27/saqrsec/sandbox"
)

func TestTaskSandboxContextWiresPathAccessReviewer(t *testing.T) {
	e := NewEngine(&Manager{interceptor: intercept.New(nil)})
	e.SetSandbox(&stubSandboxClient{}, sandbox.ModeRequired, t.TempDir())
	ctx := e.withTaskSandbox(context.Background(), "41")
	info, ok := agent.SandboxRunInfoFromContext(ctx)
	if !ok || info.ReviewPathAccess == nil || info.PathAccessReviewCurrent == nil {
		t.Fatalf("sandbox context missing path-access reviewer/current-config check: ok=%v info=%+v", ok, info)
	}
}
