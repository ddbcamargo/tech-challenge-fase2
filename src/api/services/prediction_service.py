from typing import Any

from src.llm.diagnosis_interpreter import DiagnosisInterpreter
from src.llm.diagnosis_prompt_input import DiagnosisPromptInput
from src.ml.inference.predictor import MLPredictor
from src.shared.monitoring.logger import LoggerFactory
from src.shared.monitoring.performance_tracker import PerformanceTracker


class PredictionService:
    _predictor: MLPredictor | None = None
    _interpreter: DiagnosisInterpreter | None = None

    TOP_FEATURES = [
        "area_worst",
        "concave points_worst",
        "perimeter_worst",
        "radius_worst",
    ]

    logger = LoggerFactory.create_logger(
        name="prediction_service",
        log_file="api_prediction.log",
    )

    @classmethod
    def get_predictor(cls) -> MLPredictor:
        if cls._predictor is None:
            cls.logger.info("Carregando predictor de ML")
            cls._predictor = MLPredictor()

        return cls._predictor

    @classmethod
    def get_interpreter(cls) -> DiagnosisInterpreter:
        if cls._interpreter is None:
            cls.logger.info("Carregando interpretador LLM")
            cls._interpreter = DiagnosisInterpreter()

        return cls._interpreter

    @classmethod
    def predict(cls, payload: dict[str, Any]) -> dict[str, Any]:
        cls.logger.info("Iniciando predição")

        with PerformanceTracker() as tracker:
            result = cls.get_predictor().predict(payload)

        cls.logger.info(
            "Predição concluída | predicted_class=%s | label=%s | model=%s | "
            "probability=%s | duration_ms=%.2f",
            result.get("prediction"),
            result.get("label"),
            result.get("model"),
            result.get("probability"),
            tracker.elapsed_ms,
        )

        interpretation = cls.generate_interpretation(
            prediction_result=result,
            payload=payload,
        )

        return {
            **result,
            "interpretation": interpretation,
        }

    @classmethod
    def generate_interpretation(
        cls,
        prediction_result: dict[str, Any],
        payload: dict[str, Any],
    ) -> dict[str, Any]:
        cls.logger.info("Iniciando interpretação LLM")

        prompt_input = DiagnosisPromptInput(
            prediction=prediction_result["prediction"],
            label=prediction_result["label"],
            probability=prediction_result.get("probability"),
            model_name=prediction_result["model"],
            model_metrics=cls.get_model_metrics(),
            feature_values=payload,
            top_features=cls.TOP_FEATURES,
        )

        with PerformanceTracker() as tracker:
            interpretation = cls.get_interpreter().interpret(prompt_input)

        cls.logger.info(
            "Interpretação LLM concluída | duration_ms=%.2f",
            tracker.elapsed_ms,
        )

        return interpretation

    @classmethod
    def get_model_metrics(cls) -> dict[str, float]:
        model_info = cls.info()

        return {
            "accuracy": model_info.get("accuracy"),
            "recall": model_info.get("recall"),
            "f1_score": model_info.get("f1_score"),
        }

    @classmethod
    def info(cls) -> dict[str, Any]:
        return cls.get_predictor().info()

    @classmethod
    def reset(cls) -> None:
        """Reset do cache (útil em testes)."""
        cls.logger.info("Resetando cache do predictor e interpretador")
        cls._predictor = None
        cls._interpreter = None