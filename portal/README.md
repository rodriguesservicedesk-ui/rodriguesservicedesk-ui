# Portal Cyber Knowledge Hub

Build local: `python scripts/build_portal.py --out _site`, depois `python -m http.server 8000 --directory _site` e acesse http://localhost:8000. Testes: `python scripts/test_portal.py` e `node --check portal/app.js`. Fonte única: catalogo/indice-recursos.csv. O build cria dados JSON e assets estáticos, não modifica o catálogo.

A auditoria opcional usa GET/HEAD em URLs públicas, sem armazenar conteúdo ou usar credenciais. A verificação de DNS pública é uma proteção parcial: o runner não deve receber segredos. As respostas são observações técnicas, não validação de conteúdo. O workflow de publicação roda somente na main, com permissões mínimas e actions fixadas por SHA. Configure GitHub Pages como GitHub Actions. Em publicação sem auditoria, datas HTTP não são inventadas. Progresso e tema ficam no armazenamento local do navegador.
