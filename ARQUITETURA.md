# 🏗️ Arquitetura do Cyber Knowledge Hub

## Objetivo

Separar inventário, experiência de navegação, trilhas pedagógicas, identidade visual, modelos, auditoria e evidências de publicação. Essa separação evita um README monolítico e permite evolução verificável.

## Componentes

```text
README.md / README.en.md
├── catálogo e centrais em catalogo/
│   ├── indice-recursos.csv       fonte do inventário-base
│   ├── hub-modules.json          centrais exibidas no portal
│   ├── páginas temáticas .md
│   └── modelos/                  artefatos reutilizáveis
├── assets/                       capas e identidade visual
├── portal/                       interface estática
├── scripts/                      geração, curadoria, auditoria e testes
├── .github/                      workflows, issues e revisão
├── DIRETRIZES.md                 padrões canônicos
└── SECURITY.md                   limites e checklist de segurança
```

## Fluxo de dados

```text
fontes verificadas
      ↓
indice-recursos.csv ──→ build_portal.py ──→ data.json + exportações
      ↓                         ↓
catálogo Markdown         portal pesquisável
      ↓                         ↓
modelos e laboratórios    GitHub Pages
```

O inventário-base conta URLs distintas. As centrais podem reutilizar referências sem aumentar essa contagem.

## Fluxo de uma nova central

```text
proposta → auditoria → módulo JSON → página + modelo + capa
         → testes → PR → checks → merge → deploy → verificação
```

Cada central precisa de ID estável em `kebab-case`, capa `assets/hub-<id>.svg`, página `catalogo/<id>.md`, modelo relacionado e entrada em `catalogo/hub-modules.json`.

## Camadas de segurança

1. curadoria: fonte, licença, privacidade, finalidade e duplicidade;
2. conteúdo: linguagem defensiva, dados mínimos e limites explícitos;
3. código: testes, build, validação de URLs e ausência de segredos;
4. CI: CodeQL e workflows obrigatórios;
5. publicação: conferência de `main`, Pages e dados públicos;
6. evidência: PR, commit, workflows, URL e registro no Drive.

## Identidade visual

Capas usam o gerador SVG versionado quando possível. Uma capa nova herda estrutura, acessibilidade e assinatura do sistema, mas recebe cor, sigla, título e subtítulo próprios. Ativos substituídos são preservados no Drive; o GitHub mantém apenas os arquivos necessários à versão publicada.

## Organização e governança

- `DIRETRIZES.md` define padrões e Definition of Done.
- `CONTRIBUTING.md` define curadoria e contribuição.
- `SECURITY.md` define limites e auditoria.
- `CHANGELOG.md` registra versões e impactos.
- `.github/PULL_REQUEST_TEMPLATE.md` transforma as regras em verificação operacional.
- O Drive preserva decisões, auditorias, evidências, visuais e histórico sem duplicar a fonte pública.

## Decisões arquiteturais

Mudanças que afetem fonte de dados, publicação, segurança, dependências, estrutura de pastas ou identidade visual devem registrar: contexto, decisão, alternativas, consequências, riscos e data de revisão.
