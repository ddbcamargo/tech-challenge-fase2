USER_PROMPT = """
Interprete o resultado abaixo usando apenas as informações fornecidas.

Resultado do modelo:
- Modelo utilizado: {model_name}
- Classe prevista: {prediction}
- Interpretação da classe: {label}
- Probabilidade estimada: {probability}

Métricas do modelo:
- Accuracy: {accuracy}
- Recall: {recall}
- F1-score: {f1_score}

Principais variáveis consideradas:
{top_features}

Valores informados na amostra:
{feature_values}
""".strip()