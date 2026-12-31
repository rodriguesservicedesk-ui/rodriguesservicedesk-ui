# 📅 Histórico de atualizações | Changelog

## 2026-12-30 — Escopo do limite em redirecionamentos

- Persistido o domínio que realmente respondeu HTTP 429, para restaurar a espera no destino correto após redirecionamentos.
- Adicionado teste de regressão de origem, destino limitado e consulta adiada sem nova requisição; catálogo e regras de segurança preservados.

## 2026-12-30 — Retomada de 169 consultas e 383 adiadas, lote 12

- Reconsultadas as 552 URLs: 383 antes adiadas e 30 das demais responderam HTTP 200; 139 permanecem inconclusivas.
- Quatro destinos corrigidos e duas fichas associadas esclarecidas, preservando inventário e evidências.
- Auditoria passa a priorizar adiados do relatório anterior e preservar prazos de Retry-After entre execuções, sem ampliar permissões nem reaproveitar sucesso antigo como atual.

## 2026-12-30 — Revisão de 621 consultas inconclusivas, lote 11

- Corrigida a autoridade Host do cliente HTTPS e a classificação de falhas TLS; validações e proteção de rede preservadas.
- Adicionado limite por domínio e adiamento após HTTP 429, com resumo que distingue registros, adiamentos e páginas lidas.
- Onze destinos corrigidos com fonte verificável, incluindo KDE neon, Tails, pwn.college, Cmder e aviso histórico do Atom.
- Situações técnicas do lote atualizadas sem remoções; inventário e evidências históricas preservados.

## 2026-12-30 — Revisão de erros e timeouts, lote 10

- Reconsulta de 278 URLs correspondentes a 290 ocorrências, com limites por domínio e TLS preservado.
- 13 destinos corrigidos com evidência, incluindo trilha Kubernetes da Datadog, páginas CertiProf, HTTPS da UFRGS, Azure DevOps e migração remove.bg/Canva.
- Situações técnicas atualizadas, evidências anteriores preservadas e casos inconclusivos mantidos sem exclusão.
- CertiProf: exame/material gratuitos distinguidos de certificado, registro e badge pagos; Reshot e arena Topcoder identificados como históricos.
- Inventário preservado em 3.176 URLs distintas; nenhuma permissão, segredo, workflow, capa ou dependência foi alterada.


## 2026-12-30 — Curadoria editorial incremental, lote 09

- Atualizada a referência histórica da APIsec para a documentação oficial OWASP API Security Top 10 2023, preservando a evidência anterior como contexto.
- Atualizado Attack-Defense para o destino oficial Skill Dive/INE, sucessor informado da Pentester Academy; acesso e planos permanecem a confirmar.
- Reconciliado crt.sh com o projeto oficial localizado; o resultado HTTP 404 continua inconclusivo e não causou remoção.
- Inventário-base preservado; nenhuma capa, permissão, configuração, workflow ou dependência foi alterada.


## 2026-12-30 — Verificação pública do deploy

- Deploy verifica HTTP 200 e SHA-256 do HTML e dos dados publicados contra o artefato atual, com novas tentativas para propagação.
- Referência GitHub externa do lote 09 movida para auditoria interna; fontes históricas preservadas e datas ajustadas para America/Cuiaba.

## 2026-12-30 — Confiabilidade das automações

- Validação de whitespace no workflow do portal, cobrindo todo o diff do PR antes da fusão.
- Resumo da auditoria de links exibe os resultados e avisos; execução verde não equivale a todos os links válidos.
- Curadoria em nuvem pode usar PR de validação e os testes/build e CodeQL do GitHub Actions, sem depender de terminal local e sem dispensar checks do SHA atual.

## 2026-12-21 — Hub 5.3: Engenharia AppSec na Prática

- Nova central autoral conectando contexto arquitetural, code review independente de linguagem, modelagem de ameaças, controles da esteira, comunicação de risco, Security Champions e maturidade.
- Capa SVG original, mapa de capacidades, gates proporcionais e modelo de dossiê integrados ao perfil, catálogo, portal, roadmaps e laboratórios.
- A pesquisa comparativa permaneceu somente na auditoria interna; nenhum perfil ou repositório externo foi promovido na central pública.
- Inventário-base preservado em 3.176 URLs distintas; a central reorganiza referências oficiais já auditadas sem inflar a contagem.
- Grade de capas corrigida no perfil e no catálogo: todas as linhas agora usam dois cartões visuais clicáveis, sem frases soltas ocupando células de capa.

## 2026-12-21 — Governança, arquitetura e organização canônica

- Diretrizes públicas para identidade visual, capas exclusivas, emojis, curadoria, segurança, arquitetura, Git, Drive e Definition of Done.
- Documento de arquitetura com componentes, fluxo de dados, camadas de segurança e processo de publicação.
- Checklist de PR ampliado com acessibilidade, licenças, build, CodeQL, reversão e verificação pós-publicação.
- Pasta canônica do Drive organizada por governança, planejamento, auditoria, catálogo, identidade, publicações, templates e histórico.

## 2026-12-21 — Hub 5.2: Estante Técnica Responsável

- Nova central com onze estantes temáticas, cinco estados de leitura, quatro fontes legais e modelo de registro aplicado.
- Capa SVG original integrada ao perfil, catálogo, portal, roadmaps, laboratórios e bibliotecas existentes.
- Auditoria comparativa preservada no Drive; nenhum PDF, capa, link de afiliado ou descrição de terceiros foi copiado.
- Inventário-base preservado em 3.176 URLs distintas; a central reorganiza recursos já auditados.

## 2026-12-21 — Hub 5.1: cinco centrais temáticas

- Novas centrais: Segurança de APIs, Mobile Security, Palestras e Conferências, Mapa de Funções em Cyber e Ferramentas de Pesquisa Responsável.
- Cinco capas SVG originais, cinco modelos reutilizáveis e integração no perfil, catálogo, portal, roadmaps e laboratórios.
- Referências já presentes no índice auditado foram reorganizadas sem inflar a contagem de 3.176 URLs distintas.
- Conteúdo técnico permanece educacional, defensivo e limitado a dados públicos ou ambientes próprios e autorizados.

## 2026-12-21 — Hub 5.0: expansão orientada 1–10

- Dez centrais novas: biblioteca visual, iniciantes, oportunidades temporais, CTI avançado, OSINT por tarefa, cenários defensivos de Cloud, comunidades, prompts aplicados, progressão AppSec e Adversary Awareness.
- Dez capas SVG originais e dez modelos reutilizáveis no mesmo sistema visual do Hub.
- Perfil, catálogo, portal, roadmaps, laboratórios, documentação essencial em inglês e testes integrados.
- Fontes já catalogadas foram reutilizadas; estados temporais exigem confirmação no provedor.
- Adversary Awareness permanece defensivo e de alto nível, sem procedimentos operacionais de ataque.

## 2026-12-21 — Hub 4.1: lote de manutenção editorial

- Revisão documentada de 14 recursos, correções de URL e confirmação das condições ISC2.
- Atualização dos critérios de qualidade e fila exportável de curadoria; preservação de limitações de auditoria.
- Melhoria incremental de acessibilidade e testes; sem introduzir funcionalidades da versão 5.0.


## 2026-12-20 — Cyber Knowledge Hub 4.0

- 12 centrais temáticas, academia 30/60/90, laboratório e glossário; capas originais consistentes.
- Portal estático com busca, filtros, exportação, tema e roadmaps; índice único como fonte.
- Metadados de oportunidades e evidências; auditoria por URL e validação automatizada.
- Classificação individual em andamento; não presumir que todos os recursos foram validados.


## 2026-12-20 — Cyber Knowledge Hub v2

- Perfil público reorganizado com navegação direta e portal em português e inglês.
- Doze catálogos-base, 3.188 entradas e quatro centrais especializadas: Blue Team, AI Security, oportunidades e roadmaps por carreira.
- Dezessete capas originais de catálogo e trilhas.
- Critérios editoriais para classificar nível, idioma, custo, revisão e verificação.
- Política de segurança e contribuição.
- Rotina de revisão de links e histórico de manutenção.

### Estado da auditoria-base

3.206 URLs distintas consultadas, incluindo referências do roadmap de certificações: 1.802 localizadas e 1.404 inconclusivas. Uma consulta inconclusiva não é uma falha confirmada. Novas centrais são visões transversais e não acrescentam automaticamente recursos únicos à contagem-base.

### Próximas revisões

Atualizar destinos redirecionados e encurtados, confirmar disponibilidade de cursos e vouchers, completar fichas editoriais e verificar recursos pendentes sem remover referências apenas por falhas temporárias.


## 20/12/2026 — Curadoria e triagem de links

- Índice CSV com classificação editorial, evidência de idioma e custo e resultados de auditoria.
- Destinos com erros 404/410 isolados para revisão; substituições oficiais quando localizadas.
- Navegação preservada; bloqueios e timeouts identificados separadamente.
