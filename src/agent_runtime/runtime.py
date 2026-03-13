from __future__ import annotations

import time
import uuid
from dataclasses import dataclass

from agent_runtime.config import AppConfig
from orchestrator.service import Orchestrator
from storage.sqlite_store import SQLiteStore


@dataclass
class AgentRuntime:
    config: AppConfig
    store: SQLiteStore
    orchestrator: Orchestrator

    def run(self) -> dict[str, object]:
        run_id = str(uuid.uuid4())
        started_at = time.time()

        self.store.record_execution_start(run_id=run_id, started_at=started_at)

        try:
            result = self.orchestrator.execute(run_id=run_id)
            status = "success"
        except Exception as exc:  # pragma: no cover
            result = {
                "status": "failed",
                "error": str(exc),
                "items_processed": 0,
                "items_sent": 0,
                "trace_summary": f"fatal-error:{exc}",
            }
            status = "failed"

        finished_at = time.time()
        self.store.record_execution_finish(
            run_id=run_id,
            finished_at=finished_at,
            status=status,
            items_processed=int(result.get("items_processed", 0)),
            items_sent=int(result.get("items_sent", 0)),
            trace_summary=str(result.get("trace_summary", "")),
        )

        result["run_id"] = run_id
        result["duration_seconds"] = round(finished_at - started_at, 3)
        return result
