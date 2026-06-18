from typing import Any
from .diagnosis_prompt_input import DiagnosisPromptInput
from .openai_client import OpenAIClient
from .diagnosis_prompt_builder import DiagnosisPromptBuilder
from src.shared.monitoring.logger import LoggerFactory
from src.shared.monitoring.performance_tracker import PerformanceTracker


class DiagnosisInterpreter:
    def __init__(
        self,
        prompt_builder: DiagnosisPromptBuilder | None = None,
        llm_client: OpenAIClient | None = None,
    ) -> None:
        self.prompt_builder = prompt_builder or DiagnosisPromptBuilder()
        self.llm_client = llm_client or OpenAIClient()
        self.logger = LoggerFactory.create_logger(
            name="diagnosis_interpreter",
            log_file="llm_interpretation.log",
        )

    def interpret(
        self,
        prompt_input: DiagnosisPromptInput,
    ) -> dict[str, Any]:
        self.logger.info(
            "Iniciando interpretação de diagnóstico | model=%s | label=%s",
            prompt_input.model_name,
            prompt_input.label,
        )

        system_prompt = self.prompt_builder.build_system_prompt()
        user_prompt = self.prompt_builder.build_user_prompt(prompt_input)

        with PerformanceTracker() as tracker:
            interpretation = self.llm_client.generate_diagnosis_interpretation(
                system_prompt=system_prompt,
                user_prompt=user_prompt,
            )

        self.logger.info(
            "Interpretação de diagnóstico concluída | model=%s | label=%s | duration_ms=%.2f",
            prompt_input.model_name,
            prompt_input.label,
            tracker.elapsed_ms,
        )

        return interpretation