import json
import os
from typing import Any
from openai import OpenAI

from src.llm.diagnosis_interpretation_schema import (
    DIAGNOSIS_INTERPRETATION_SCHEMA,
)
from src.shared.monitoring.logger import LoggerFactory
from src.shared.monitoring.performance_tracker import PerformanceTracker


class OpenAIClient:
    def __init__(
        self,
        model: str | None = None,
        temperature: float = 0.2,
    ) -> None:
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4.1-mini")
        self.temperature = temperature
        self.logger = LoggerFactory.create_logger(
            name="openai_client",
            log_file="llm_interpretation.log",
        )

    def generate_diagnosis_interpretation(self, system_prompt: str, user_prompt: str) -> dict[str, Any]:
        self.logger.info(
            "Iniciando geração de interpretação com LLM | model=%s",
            self.model,
        )

        with PerformanceTracker() as tracker:
            response = self.client.responses.create(
                model=self.model,
                input=[
                    {
                        "role": "system",
                        "content": system_prompt,
                    },
                    {
                        "role": "user",
                        "content": user_prompt,
                    },
                ],
                temperature=self.temperature,
                text={
                    "format": {
                        "type": "json_schema",
                        "name": "diagnosis_interpretation",
                        "schema": DIAGNOSIS_INTERPRETATION_SCHEMA,
                        "strict": True,
                    }
                },
            )

        self.logger.info(
            "Interpretação gerada com sucesso | model=%s | duration_ms=%.2f",
            self.model,
            tracker.elapsed_ms,
        )

        return json.loads(response.output_text)