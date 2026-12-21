# 🏷️ Classificação e qualidade do acervo

[🏠 Central](README.md) · [📥 Índice CSV](indice-recursos.csv) · [🧾 Histórico de links em revisão](links-em-revisao.md)

## 🎯 Triagem editorial — 20/12/2026

- 3.158 ocorrências ativas em 17 módulos e 3.151 endereços distintos no índice. Referências temáticas compartilhadas são consolidadas no CSV, preservando suas aplicações.
- Nível pedagógico: **Inicial**, **Intermediário**, **Avançado** ou **Todos os níveis**. Recomendações editoriais derivadas de títulos, categorias e níveis existentes; não são exigências do fornecedor.
- Idioma: português/inglês indicados por título, domínio ou localização explícita da URL; quando não há evidência suficiente, **A confirmar**. Idioma indicado não garante áudio, tradução ou legendas.
- Custo: distingue indicação de acesso ao material, cursos gratuitos, licenças, planos e exames; não promete gratuidade. **A confirmar** quando não há evidência. Preços e condições podem mudar.
- 1561 URLs sem idioma determinado e 967 sem sinal suficiente de custo; etiquetas marcadas como indício ou variável também exigem confirmação individual.

## 🔎 Auditoria técnica dos links

[Execução original do verificador](https://github.com/rodriguesservicedesk-ui/rodriguesservicedesk-ui/actions/runs/50688677646) registrou 3.392 ocorrências, 3.289 únicas, 3.051 sucessos, 302 erros, 19 timeouts e 20 exclusões; os contadores podem se sobrepor. Foram identificados 95 HTTP 404 e 1 HTTP 410. Os destinos que retornaram 404/410 foram reconsultados por ferramenta de pesquisa, com limitações; estão no histórico em vez de serem considerados definitivamente extintos. Seis destinos foram substituídos por páginas oficiais localizadas; uma página de vídeo apareceu na busca apesar do 404 e permanece sinalizada. 225 URLs ativas apresentam alertas ou resultados conflitantes da auditoria original; 403, 429, timeout e falhas de conexão não significam indisponibilidade definitiva. O estado "sem erro reportado" refere-se estritamente à auditoria-base e não é uma garantia de disponibilidade, especialmente para conteúdo dinâmico.

A automação de verificação permanece semanal e somente gera relatórios. Uma nova execução após a atualização é necessária para validar o estado final dos links. Use o CSV para filtrar e priorizar revisões. Nenhum teste ou atividade fora de ambientes autorizados é recomendado.

## Hub 4.0 — 20/12/2026

- 3176 URLs distintas; 1532 idiomas e 939 custos literalmente a confirmar (existem ainda evidências provisórias). Não atribuir gratuidade/origem linguística automaticamente.
- [Lote individual 02](validacao-individual-lote-02.md) e [evidências v4](evidencias-v4.json).
- A auditoria nº 3 ocorreu antes da mesclagem nº 2. Resultados de erro foram marcados como inconclusivos ou sujeitos a confirmação; ausência de erro não comprova disponibilidade.
- O portal gera resultados e filtros a partir do CSV; a rotina de auditoria HTTP registra data por URL. Respostas 2xx não comprovam conteúdo, licença, custo ou segurança; 403, 429 e timeout são inconclusivos.

## Hub 4.1 — 21/12/2026 (estado mais recente)

- Índice: 3176 URLs únicas. Após este lote: 1504 idiomas e 915 custos literalmente **A confirmar**; 1573 idiomas por título/indício e 2171 custos com indicação provisória explícita. Não equivalem a confirmação editorial.
- Última auditoria publicada anterior a este lote: [execução 50726021728](https://github.com/rodriguesservicedesk-ui/rodriguesservicedesk-ui/actions/runs/50726021728), 3.176/3.176 observados, 2.712 HTTP 2xx, 464 outros resultados (372 acesso restrito, 28 conexão, 20 limites de redirecionamento, 16 timeout, 10 exclusões, 18 outros HTTP). Nenhum destes números demonstra indisponibilidade definitiva. Uma nova execução deverá atualizar as observações após a publicação deste lote.
- Foram revistas 14 fichas com fontes oficiais, incluindo substituição de URLs legadas e descrição de limitações de oferta. [Evidências e escopo](validacao-individual-lote-03.md). Revenera permanece histórica e sinalizada, sem equivalente comprovado.
- O nível é sugestão pedagógica; idioma da página, do conteúdo e das legendas são dimensões diferentes; preço varia por modalidade, região e data. Não ocultar pendências para melhorar indicadores.
- [Fila de revisão do portal](https://rodriguesservicedesk-ui.github.io/rodriguesservicedesk-ui/curadoria-pendente.csv): gerada por compilação, inclui recurso, metadados indicativos e status HTTP quando disponível; ausência de linha é triagem concluída por critérios automatizados, não garantia editorial definitiva.


## Validação editorial — 21/12/2026, lote 04

- 3.176 URLs únicas preservadas; 16 recursos consultados individualmente.
- 1490 idiomas e 907 custos literalmente a confirmar. Etiquetas provisórias continuam sujeitas à avaliação individual.
- [Evidências e escopos do lote 04](validacao-individual-lote-04.md). Adobe XD está em manutenção; 1FreeHosting redireciona a uma oferta estática diferente, cuja equivalência não foi confirmada.


## Validação editorial — 21/12/2026, lote 05

- 3.176 URLs distintas; 31 recursos consultados; 1459 idiomas e 879 custos literalmente a confirmar.
- Três URLs canônicas atualizadas (Bootstrap, Brackets e Linux Journey), sem perda de registros. Atom é referência histórica; Attack-Defense redireciona ao INE Skill Dive; artigo APIsec de 2021 sinalizado.
- Auditoria da main #50829817175: 3.176/3.176 URLs processadas, 2.821 HTTP 2xx, 355 demais, 87 retentativas. Resultado técnico não garante conteúdo ou gratuidade.
- [Evidências do lote 05](validacao-individual-lote-05.md).

## Lote individual 06 — 21/12/2026

- 38 fichas revistas; 3.176 URLs únicas; 1421 idiomas e 847 custos literalmente A confirmar. Indícios e condições variáveis ainda exigem revisão. Cinco destinos atualizados, sem perda de registros.
- [Escopo e fontes individuais](validacao-individual-lote-06.md). Não confundir consulta editorial com auditoria HTTP.

## Lote individual 07 — 21/12/2026

- 52 fichas revistas; 3176 URLs únicas; 1370 idiomas e 798 custos literalmente A confirmar. Indícios e condições variáveis ainda exigem revisão. Sete destinos normalizados, incluindo atualização explícita de versão AttackIQ v13 → v19.
- [Escopo e fontes individuais](validacao-individual-lote-07.md). Consulta editorial não equivale à auditoria HTTP.

- Auditoria publicada após PR 15: [execução 50834010924](https://github.com/rodriguesservicedesk-ui/rodriguesservicedesk-ui/actions/runs/50834010924): 3.176/3.176 URLs, 2.645 HTTP 2xx, 531 outros resultados. Dois HTTP 404: Taiga e Revenera histórico; Taiga reconfirmado editorialmente por documentação oficial, Revenera continua histórico. A auditoria do novo lote ocorrerá após sua publicação.

## Lote individual 08 — 21/12/2026

- Seis fichas reconciliadas entre o índice e as centrais AppSec, CTI, Purple Team, Cyber Academy e Biblioteca editorial.
- Quatro pendências literais do índice foram reduzidas: OpenSSF Scorecard, OpenCTI, CS50x e OpenStax. OWASP Cheat Sheet Series e MITRE ATT&CK já tinham evidência no índice; suas visões transversais foram sincronizadas.
- [Escopo e fontes individuais](validacao-individual-lote-08.md). O lote não altera a auditoria HTTP nem configurações de segurança ou permissões.
