from .diagnosis_prompt_input import DiagnosisPromptInput
from .prompts.user_prompt import USER_PROMPT
from .prompts.system_prompt import SYSTEM_PROMPT


class DiagnosisPromptBuilder:
    def build_system_prompt(self) -> str:
        return SYSTEM_PROMPT
    
    def build_user_prompt(self, prompt_input: DiagnosisPromptInput) -> str:
        return USER_PROMPT.format(
            model_name=prompt_input.model_name,
            prediction=prompt_input.prediction,
            label=prompt_input.label,
            probability=self._format_probability(prompt_input.probability),
            accuracy=self._format_metric(prompt_input.model_metrics.get("accuracy")),
            recall=self._format_metric(prompt_input.model_metrics.get("recall")),
            f1_score=self._format_metric(prompt_input.model_metrics.get("f1_score")),
            top_features=self._format_top_features(prompt_input.top_features),
            feature_values=self._format_feature_values(prompt_input.feature_values),
        )

    def _format_probability(self, probability: float | None) -> str:
        if probability is None:
            return "não disponível"

        return f"{probability:.2%}"

    def _format_metric(self, metric: float | None) -> str:
        if metric is None:
            return "não disponível"

        return f"{metric:.4f}"

    def _format_top_features(self, top_features: list[str]) -> str:
        if not top_features:
            return "- Não disponível"

        return "\n".join(f"- {feature}" for feature in top_features)

    def _format_feature_values(self, feature_values: dict[str, float]) -> str:
        if not feature_values:
            return "- Não disponível"

        return "\n".join(
            f"- {feature}: {value}"
            for feature, value in feature_values.items()
        )