# 🔎 Revisão de consultas inconclusivas — lote 11

2026-12-30 · America/Cuiaba

Revisadas as 621 URLs com resultado diferente de HTTP 2xx na auditoria 52877479316, mantendo a identidade da fila e o histórico. O JSON publicado foi conferido pelo SHA-256 do artefato correspondente. Nenhum recurso foi excluído.

## Correções do verificador

- Autoridade HTTP compatível com o esquema: HTTPS padrão envia Host sem :443. A falha anterior provocava ciclos e respostas diferentes em alguns servidores. Um teste de regressão reproduziu a falha antes da correção.
- Falhas de certificado TLS deixam de ser confundidas com bloqueio de política de rede; a validação TLS continua obrigatória.
- Uma consulta por domínio de cada vez, intervalo mínimo de 250 ms e adiamento das restantes após HTTP 429, preservando Retry-After como evidência. Nenhum bloqueio é convertido em sucesso.
- Relatório diferencia registros de auditoria, consultas adiadas e páginas efetivamente lidas. Destinos em revisão continuam prioritários mesmo com HTTP 200.

## Resultados e limites

A primeira passagem consultou as 621 URLs. Foram reconsultadas 241 URLs fora do YouTube após a correção de Host, com 23 retentativas seletivas. A série registra 361 endpoints HTTP 200 e 260 resultados inconclusivos, incluindo 120 respostas 429; não houve novas consultas ao YouTube na segunda etapa. HTTP 200 não confirma conteúdo, vídeo disponível, curso ativo ou funcionalidade.

Dos 21 limites de redirecionamento da auditoria de origem, 18 responderam HTTP 200 após a correção do cliente. Os demais continuam inconclusivos. Resultados dependem do ambiente e do momento; não equivalem a disponibilidade garantida.

## Destinos corrigidos

| Recurso | Destino confirmado | Evidência e limite |
|---|---|---|
| API Security: The Complete Guide to Threats, Methods & Tools | https://brightsec.com/blog/api-security/ | Redirecionamento canônico e artigo de segurança de APIs confirmados no mesmo site Bright Security. |
| Atom — descontinuado (aviso oficial) | https://blog.github.com/news-insights/product-news/sunsetting-atom/ | Redirecionamento ao aviso oficial de encerramento do Atom confirmado. Encerrado em 15/12/2022, sem novas atualizações de segurança; mantido como referência histórica. |
| CMDER | https://cmder.app/ | Site atual do projeto Cmder confirmado. O domínio legado respondeu com conteúdo financeiro de outra finalidade; não foi apresentado como fonte atual do emulador. |
| Dafont | https://www.dafont.com/pt/ | Redirecionamento canônico para a mesma página DaFont em português confirmado; licenças continuam dependentes de cada fonte. |
| KDE Neon | https://neon.kde.org/ | Página oficial KDE neon confirmada; removido www inexistente no endereço anterior. |
| NetFontes | https://www.netfontes.com/ | Domínio legado redireciona ao catálogo Netfontes atual. Página oficial confirma licenças diferentes por fonte; não presumir uso comercial livre. |
| O que é Segurança de API | https://minutodaseguranca.blog.br/o-que-e-seguranca-de-api/ | Redirecionamento canônico para o mesmo artigo O que é Segurança de API confirmado. |
| Pwn college | https://pwn.college/ | Portal institucional atual pwn.college confirmado; acesso público gratuito anunciado pela plataforma mantida na Arizona State University. |
| Tails | https://tails.net/ | Site oficial atual do sistema Tails confirmado; domínio legado com www não resolveu nesta consulta. |
| WeChall | https://www.wechall.net/ | Redirecionamento HTTPS e página institucional About WeChall confirmados; nenhuma atividade em desafios foi executada. |
| Zerto — Zerto · training | https://www.zerto.com/myzerto/training/ | Página oficial Zerto Training confirmada. Treinamentos e certificações anunciados sem custo para parceiros e clientes cadastrados; não é gratuidade irrestrita. |

## Pendências preservadas

Bloqueios de plataformas, DNS, TLS e timeouts permanecem em revisão. Nenhum certificado foi ignorado e nenhum CAPTCHA ou limite de acesso foi contornado. Cursos antigos e destinos genéricos, como Revenera e Hired, não foram considerados equivalentes ao recurso original apenas por redirecionarem. FreeImages não foi substituído por promessa de imagens gratuitas da iStock. Os destinos ambíguos já sinalizados no lote 10 permanecem em revisão.

Inventário preservado: 3.176 URLs distintas, 29 módulos e três oportunidades. Endereços e evidências anteriores permanecem no histórico. Auditoria detalhada e pesquisa comparativa são mantidas internamente no Drive; nenhum conteúdo integral de páginas, cursos, livros ou vídeos foi copiado.
