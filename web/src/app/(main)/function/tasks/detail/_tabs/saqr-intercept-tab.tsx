"use client";

import { ApprovalRecords } from "@/components/saqr-approval-records";

export function InterceptTab({ taskId }: { taskId: string }) {
  return <ApprovalRecords key={taskId} taskId={taskId} />;
}
