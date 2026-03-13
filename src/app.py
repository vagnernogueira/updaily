from __future__ import annotations

import json
import logging
import sys

from agent_runtime.config import AppConfig
from agent_runtime.runtime import AgentRuntime
from orchestrator.service import Orchestrator
from storage.sqlite_store import SQLiteStore


def configure_logging(level: str) -> None:
    logging.basicConfig(
        level=getattr(logging, level.upper(), logging.INFO),
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )


def main() -> int:
    config = AppConfig.from_env()
    configure_logging(config.log_level)

    store = SQLiteStore(config.sqlite_path)
    store.ensure_schema()

    runtime = AgentRuntime(config=config, store=store, orchestrator=Orchestrator(config))
    result = runtime.run()

    logging.getLogger("updaily").info("Execution result: %s", json.dumps(result, ensure_ascii=False))
    return 0 if result["status"] == "success" else 1


if __name__ == "__main__":
    sys.exit(main())
