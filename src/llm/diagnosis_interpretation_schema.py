DIAGNOSIS_INTERPRETATION_SCHEMA = {
    "type": "object",
    "additionalProperties": False,
    "properties": {
        "summary": {
            "type": "string",
            "description": "Resumo objetivo do resultado produzido pelo modelo.",
        },
        "main_factors": {
            "type": "array",
            "description": "Principais fatores ou variáveis associados ao resultado.",
            "items": {
                "type": "string",
            },
        },
        "clinical_insights": {
            "type": "array",
            "description": "Insights acionáveis para apoiar a análise do profissional de saúde.",
            "items": {
                "type": "string",
            },
        },
        "confidence_analysis": {
            "type": "string",
            "description": "Análise da probabilidade e das métricas do modelo.",
        },
        "limitations": {
            "type": "array",
            "description": "Limitações da interpretação e do modelo.",
            "items": {
                "type": "string",
            },
        },
        "clinical_observation": {
            "type": "string",
            "description": "Observação final reforçando que o resultado não substitui avaliação médica.",
        },
    },
    "required": [
        "summary",
        "main_factors",
        "clinical_insights",
        "confidence_analysis",
        "limitations",
        "clinical_observation",
    ],
}