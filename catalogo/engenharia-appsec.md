![Engenharia AppSec na Prática](../assets/hub-engenharia-appsec.svg)

# 🧱 Engenharia AppSec na Prática

Código, ameaças, esteira, cultura e maturidade conectados por evidências.

[🏠 Central](README.md) · [🧭 Carreiras](roadmaps-carreira.md) · [🔍 Índice](indice-recursos.csv) · [🧪 Laboratórios](laboratorios.md)

## O que esta central acrescenta

Conecta competências que costumam aparecer separadas: compreensão da arquitetura, revisão de código independente de linguagem, modelagem de ameaças, controles da esteira, comunicação de risco, Security Champions e evolução de maturidade.

## Fluxo recomendado

- [ ] Mapear finalidade, arquitetura, dados, usuários e fronteiras de confiança
- [ ] Revisar código e requisitos com critérios verificáveis, sem depender de uma única linguagem
- [ ] Projetar controles proporcionais na esteira e validar em ambiente autorizado
- [ ] Comunicar risco, acompanhar correção, retestar e priorizar a evolução do programa

## Mapa de capacidades

| Capacidade | Foco | Evidência esperada |
|---|---|---|
| Contexto e arquitetura | Finalidade, atores, dados, dependências e fronteiras de confiança | Diagrama e inventário versionados |
| Revisão de código | Fluxo de dados, autenticação, autorização, validação, erros e segredos | Checklist, achados e correções rastreáveis |
| Modelagem de ameaças | Abusos plausíveis, impacto, controles e risco residual | Threat model revisado com o time |
| Esteira segura | SAST, SCA, DAST, IAST, segredos, IaC e artefatos | Política de gates, exceções e evidências |
| Cultura e comunicação | Risco em linguagem técnica e de negócio, empatia e responsáveis | Memória de decisão e plano de correção |
| Programa e maturidade | Security Champions, métricas úteis, backlog e melhoria contínua | Avaliação periódica e próximo marco |

## Gates proporcionais da esteira

| Momento | Controles | Decisão responsável |
|---|---|---|
| Antes do commit | Segredos, dependências e orientação local | Bloquear credenciais; orientar correção rápida |
| Pull request | Revisão humana, SAST, SCA e IaC | Triage por contexto; exceção com prazo e responsável |
| Build e teste | Testes de segurança e DAST/IAST em ambiente autorizado | Falhas reproduzíveis e evidência sem dados sensíveis |
| Release | Risco residual, artefatos, proveniência e aceite | Decisão registrada antes da promoção |
| Operação | Monitoramento, reporte, correção e reteste | Aprendizado retorna ao código, requisitos e backlog |

Automação apoia a decisão; não substitui entendimento do contexto, revisão humana, tratamento de falso positivo ou aceite formal de risco.

## Referências selecionadas

| Recurso | Como usar |
|---|---|
| [OWASP ASVS](https://asvs.owasp.org/) | Requisitos verificáveis para orientar revisão, implementação e teste. |
| [OWASP Threat Modeling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html) | Orientação oficial para entender sistema, ameaças, controles e validação. |
| [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) | Recomendações práticas para desenvolvimento e revisão segura. |
| [OWASP SAMM](https://owasp.org/projects/samm) | Modelo para avaliar e evoluir a maturidade de segurança de software. |
| [Web Security Academy](https://portswigger.net/web-security/) | Laboratórios educacionais autorizados para validar conhecimentos. |

## Modelo reutilizável

Use o [dossie-engenharia-appsec.md](modelos/dossie-engenharia-appsec.md) para registrar decisões, evidências, limitações e revisão.

## Entregável de portfólio

Dossiê AppSec de uma aplicação própria ou fictícia com mapa de contexto, threat model, revisão de código, matriz de controles da esteira, comunicação de risco, reteste e backlog de maturidade.

### Critérios de aceitação

- [ ] Objetivo, escopo, autorização e premissas estão explícitos.
- [ ] Fontes e evidências são rastreáveis; incertezas não foram apresentadas como fatos.
- [ ] Não há segredos, dados pessoais desnecessários ou material protegido reproduzido.
- [ ] O resultado foi revisado e inclui próximo passo mensurável.

> Conteúdo educacional e defensivo. Pratique somente em ambientes próprios ou autorizados e confirme condições nas fontes oficiais.
