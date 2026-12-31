# 🔎 Retomada de consultas — lote 12

2026-12-30 · America/Cuiaba

Fila de origem: 169 resultados inconclusivos e 383 adiados, identificados por URL na auditoria da versão d30f976. Nenhum recurso foi excluído.

## Reconsulta

Após consultas iniciais bem-sucedidas ao YouTube e à CertiProf, os 383 endereços adiados responderam HTTP 200. Dos outros 169, 30 responderam 200 e 139 permaneceram inconclusivos. Total: 552 registros, 413 endpoints 200 e 139 inconclusivos, com 21 retentativas seletivas. Não houve novo 429 nesta rodada.

Leitura limitada de HTML, uma requisição por domínio/segundo e TLS validado. HTTP 200 não comprova vídeo disponível, curso ativo ou funcionalidade; resultados variam entre ambientes e momentos.

## Retomada da auditoria automatizada

A execução anterior reiniciava a ordem do inventário. O workflow agora recupera o relatório anterior para priorizar URLs adiadas entre os endereços atuais, mantendo a consulta do inventário completo e a distribuição por domínio. Resultados antigos não são promovidos a sucesso atual.

Retry-After passa a determinar resumeAfter persistido no relatório; sem prazo válido, aplica-se espera conservadora de 15 minutos. Domínios ainda em espera são adiados sem envio de nova requisição. Datas das observações são marcadas após a espera da fila do domínio. Se o relatório anterior estiver indisponível, o aviso é explícito e o inventário atual continua preservado. Permissões, pins, segredos, agendamentos e regras de validação não foram ampliados.

Em redirecionamentos, rateLimitHost identifica o domínio que efetivamente respondeu 429. A espera é restaurada para esse domínio, mesmo quando ele não é o endereço original do catálogo; URLs completas de redirecionamento não são publicadas por essa evidência. Registros antigos sem o campo mantêm a compatibilidade conservadora com o domínio de origem.

## Correções editoriais

| Recurso | Destino | Evidência e limite |
|---|---|---|
| DrawKit | https://www.drawkit.com/ | Site atual DrawKit confirmado. Há coleções gratuitas e Pro; conferir condições e licença de cada coleção. |
| Gatling Academy — encerrada (aviso oficial) | https://community.gatling.io/t/gatling-academy-modules-now-available-in-java-and-scala/6714/5 | Administrador da comunidade oficial informa encerramento da Academy em abril de 2025; novas certificações não confirmadas. |
| CyLab Security Academy — plataforma (legado picoCTF) | https://learn.cylabacademy.org/ | Comunicado oficial de 08/05/2026 confirma migração do picoCTF para CyLab Security Academy e indica learn.cylabacademy.org. Portal institucional já consta separadamente; não foi criada duplicata. |
| The Cyberlaw Podcast — acervo na Lawfare | https://www.lawfaremedia.org/podcasts-multimedia/podcast/cyberlaw-podcast | Página editorial da Lawfare com acervo Cyberlaw Podcast consultada. GET automatizado respondeu 403; continuidade de episódios atuais não confirmada. |

O portal institucional CyLab já existia; foi distinguido do acesso à plataforma, sem adicionar recurso. API Academy permanece como referência histórica em revisão: um anúncio de 2020 não comprova emissão ou acesso atual.

DNS, certificados, bloqueios e timeouts restantes continuam registrados. Não foi inferido encerramento por erro temporário, nem substituído curso legado por material sem equivalência comprovada. Inventário preservado: 3.176 URLs distintas, 29 módulos e três oportunidades. Evidências e URLs anteriores permanecem no histórico; o relatório técnico detalhado fica na auditoria interna do Drive.
