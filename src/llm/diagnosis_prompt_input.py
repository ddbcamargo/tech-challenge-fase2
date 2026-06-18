from dataclasses import dataclass

@dataclass
class DiagnosisPromptInput:
    prediction: int
    label: str
    probability: float | None
    model_name: str
    model_metrics: dict[str, float]
    feature_values: dict[str, float]
    top_features: list[str]