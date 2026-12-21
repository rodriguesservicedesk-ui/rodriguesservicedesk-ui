![Prompt Engineering Library](../assets/hub-prompts.svg)

# 🤖 Prompt Engineering Library

Modelos originais para produtividade e revisão responsável.

[🏠 Central](README.md) · [🧭 Carreiras](roadmaps-carreira.md) · [🔍 Índice](indice-recursos.csv) · [🧪 Laboratórios](laboratorios.md)

## 🧭 Trilha de aprendizagem

- [ ] Definir tarefa, dados permitidos e resultado
- [ ] Especificar formato, critérios e fontes
- [ ] Testar com dados sintéticos e revisão humana
- [ ] Registrar falhas, limites e versão

## 📚 Recursos

| Recurso | Finalidade | Nível | Idioma | Custo / acesso |
|---|---|---|---|---|
| [NIST AI RMF](https://www.nist.gov/itl/ai-risk-management-framework) | Framework de gestão de riscos de IA. | Inicial | Inglês | Consulta pública |

## 🧪 Entregável de portfólio

Criar prompt versionado com testes e critérios de aceitação.

### Critérios de aceitação

- [ ] Escopo, autorização e premissas documentados.
- [ ] Fontes verificáveis, evidências e limitações registradas.
- [ ] Resultado revisado e dados sensíveis excluídos.

> Níveis são recomendações educacionais. Preços, disponibilidade, licenças e condições devem ser conferidos nas fontes oficiais.

**Aprofundamento Hub 5.0:** [Prompts aplicados](prompts-aplicados.md).

## Prompts autorais editáveis

### SOC

```text
Classifique os alertas sintéticos [EVENTOS] por criticidade. Cite a evidência de cada decisão, indique dados ausentes e proponha controles. Não execute comandos.
```

Validação: saída baseada apenas nos dados fornecidos, sem exposição de PII ou credenciais; revisão humana obrigatória.

### CTI

```text
Resuma [FONTES PÚBLICAS] para [PIR]. Separe fatos de hipóteses, dê a confiança, aponte lacunas e cite as fontes.
```

Validação: saída baseada apenas nos dados fornecidos, sem exposição de PII ou credenciais; revisão humana obrigatória.

### Docência

```text
Crie aula de [TEMA] para [PÚBLICO] com objetivos, atividade fictícia, rubrica e adaptação de acessibilidade.
```

Validação: saída baseada apenas nos dados fornecidos, sem exposição de PII ou credenciais; revisão humana obrigatória.

### Revisão de código

```text
Revise o código próprio [TRECHO] para requisitos [CONTROLES]. Explique riscos, teste defensivo e correção proposta; não inclua credenciais.
```

Validação: saída baseada apenas nos dados fornecidos, sem exposição de PII ou credenciais; revisão humana obrigatória.

### BI

```text
Analise [DADOS AGREGADOS] propondo métricas, hipóteses, limites e visualizações. Não invente valores.
```

Validação: saída baseada apenas nos dados fornecidos, sem exposição de PII ou credenciais; revisão humana obrigatória.

### GRC

```text
A partir do cenário fictício [CONTEXTO], construa matriz de riscos, controles e evidência; indique incertezas.
```

Validação: saída baseada apenas nos dados fornecidos, sem exposição de PII ou credenciais; revisão humana obrigatória.
