# 📘 Diretrizes do Cyber Knowledge Hub

Versão 1.0 · 21/12/2026 · America/Cuiaba

Estas diretrizes regem o perfil, o catálogo, o portal, as centrais, capas, modelos, automações, auditorias e registros do projeto.

## 1. Princípios

- Ser moderno, profissional, acessível, seguro, organizado e rastreável.
- Entregar valor pedagógico e aplicação prática, não apenas listas de links.
- Diferenciar proposta, aprovação, execução, teste, publicação e verificação.
- Preservar originais, versões, permissões, direitos autorais e privacidade.
- Manter informações não comprovadas como **A confirmar**.

## 2. Sistema visual

- Usar base escura, gradiente discreto, grade técnica, contraste alto e uma cor de acento por central.
- Criar capas originais, preferencialmente SVG `1200 × 360`, com título, subtítulo curto, selo de versão e ícone ou sigla.
- Incluir texto alternativo e validar legibilidade em telas pequenas, tema claro e tema escuro.
- Usar emojis e ícones com função semântica: 🛡️ segurança, 📚 biblioteca, 🧭 roadmap, 🔍 auditoria, 🎨 identidade, 🚀 publicação, 🧰 template e 🗄️ histórico.
- Não copiar capas, marcas, ilustrações ou identidades de terceiros sem licença.
- Evitar efeitos excessivos, imagens remotas frágeis, banners pesados e emojis decorativos repetidos.

## 3. Estrutura de uma central

Cada central deve conter:

1. capa exclusiva e acessível;
2. título com emoji e descrição objetiva;
3. navegação para catálogo, carreiras, índice e laboratórios;
4. valor acrescentado e limites;
5. fluxo recomendado com quatro etapas;
6. três a cinco referências oficiais ou legítimas;
7. modelo reutilizável;
8. entregável de portfólio;
9. critérios de aceitação;
10. aviso de uso responsável.

Use nomes em `kebab-case`, links relativos para arquivos internos e URLs diretas para fontes externas. Evite concentrar toda a informação no README.

## 4. Curadoria moderna

- Priorizar documentação oficial, padrões reconhecidos, instituições públicas, projetos abertos, autores e editoras legítimas.
- Confirmar autoria, atualidade, idioma, nível, custo, licença, escopo e data de revisão.
- Preferir a fonte direta a agregadores, encurtadores e afiliados.
- Não hospedar PDFs, livros, cursos, capas, vídeos ou trechos extensos sem autorização.
- Relacionar cada referência a uma tarefa, modelo, laboratório ou evidência de aprendizagem.
- Revisar recomendações quando a tecnologia, o provedor ou as condições forem temporais.
- Não mencionar, promover nem direcionar visitantes para outros perfis ou repositórios GitHub nas novas páginas, capas, destaques ou navegação pública do projeto.
- Usar repositórios de terceiros somente como fonte de pesquisa comparativa interna; registrar a origem na auditoria privada do Drive, sem copiar identidade, texto, imagem, estrutura proprietária ou lista.
- Na experiência pública, priorizar conteúdo autoral, links internos do próprio Hub e fontes oficiais indispensáveis, evitando transformar o perfil em vitrine de outros repositórios.

## 5. Segurança, privacidade e uso responsável

- Nunca publicar senhas, tokens, chaves, credenciais, dados pessoais ou material institucional privado.
- Restringir conteúdo ofensivo a comportamento de alto nível, laboratório próprio ou autorizado, controles, detecção e resposta.
- Minimizar dados em pesquisas e registrar finalidade, proveniência, retenção e descarte.
- Tratar bloqueios, timeouts e erros transitórios como inconclusivos, não como prova de remoção.
- Não alterar permissões, compartilhamento, segredos ou configurações de segurança sem autorização específica.
- Seguir o [checklist de segurança](SECURITY.md) antes de toda publicação relevante.

## 6. Arquitetura e qualidade

- Seguir a [arquitetura oficial](ARQUITETURA.md) e registrar decisões relevantes em ADRs curtos.
- Manter o índice CSV como inventário-base e evitar contagens infladas por referências repetidas nas centrais.
- Executar testes, build, validação de links locais e `git diff --check` antes do PR.
- Na curadoria agendada na nuvem sem terminal próprio, abrir um PR de validação para executar esses checks no GitHub Actions existente. Identificar essa condição no PR e aguardar testes, build, validação de whitespace e CodeQL do SHA atual antes de mesclar; checks de uma versão anterior não validam novos arquivos. A revisão de fontes e links afetados continua obrigatória. Sem execução verificável, manter o PR pendente.
- Exigir CodeQL e os workflows obrigatórios antes da fusão.
- Conferir `main`, build, deploy, portal público, versão, contagens e novos destinos após a fusão.
- Atualizar o changelog e preservar um caminho claro de reversão.

## 7. Git, revisão e versões

- Usar uma branch e um PR por mudança coerente.
- O PR deve declarar objetivo, escopo, arquivos, riscos, evidências, testes e reversão.
- Mesclar somente depois de todos os checks obrigatórios aprovados.
- Usar versão incremental para mudança editorial, nova central, correção ou alteração arquitetural.
- Não reescrever histórico publicado nem remover evidências sem necessidade comprovada.

## 8. Organização no Google Drive

A pasta canônica é **🛡️ PROJ.DEV — Cyber Knowledge Hub**.

- `00` — diretrizes e governança;
- `01` — planejamento e roadmaps;
- `02` — auditorias e segurança;
- `03` — catálogo e referências;
- `04` — identidade visual e capas;
- `05` — implementações e publicações;
- `06` — templates e modelos;
- `99` — histórico e versões.

Atualize controles existentes em vez de duplicar documentos. Arquivo salvo não equivale a publicação; registro antigo não equivale a ordem atual.

## 9. Definition of Done

- [ ] Conteúdo original, objetivo e bem descrito.
- [ ] Nomes, emojis, navegação e arquitetura seguem o padrão.
- [ ] Capa exclusiva, acessível e versionada.
- [ ] Fontes, direitos, idioma, custo e data verificados ou sinalizados.
- [ ] Segurança, privacidade e uso responsável revisados.
- [ ] Testes, build, links locais e auditorias aplicáveis aprovados.
- [ ] PR, changelog, riscos, evidências e reversão documentados.
- [ ] `main` e portal conferidos após a publicação.
- [ ] Drive atualizado e relido sem duplicação desnecessária.

## 10. Padrões recomendados para evolução

- Documentar tokens visuais de cor, tipografia, espaçamento, raio, sombra e estados.
- Manter ADRs para decisões arquiteturais relevantes.
- Criar um painel de saúde com versão, recursos, centrais, pendências e workflows.
- Fazer revisões periódicas de acessibilidade, responsividade e performance.
- Manter uma biblioteca de componentes SVG e ícones originais.
- Aplicar uma política de depreciação e arquivamento para módulos substituídos.

Em conflito, prevalece a orientação mais recente explicitamente aprovada pelo Professor Felipe e compatível com segurança, privacidade e direitos autorais.
