"""Generate the ten Hub 5.0 learning centers and their original SVG covers."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "catalogo"
ASSETS = ROOT / "assets"
MODELS = CATALOG / "modelos"

MODULES = [
    dict(id="biblioteca-visual", icon="📚", badge="BOOK", title="Biblioteca visual por tema", desc="Leitura técnica com seleção, ficha, aplicação e fonte legal.", subtitle="Do livro à prática, com evidências e respeito às licenças.", color="#ffbd69", add="Transforma listas de livros em uma jornada visual com objetivo, nível, ficha de leitura e aplicação prática.", steps=["Escolher um tema e definir a pergunta de estudo", "Selecionar uma obra de fonte legal e registrar edição", "Produzir ficha com conceitos, evidências e dúvidas", "Aplicar um conceito em exercício próprio e revisar"], resources=[("OpenStax", "https://openstax.org/", "Livros didáticos abertos e consulta às licenças."), ("Pro Git", "https://git-scm.com/book/en/v2", "Livro oficial e gratuito sobre Git."), ("Python 3 Docs", "https://docs.python.org/3/", "Documentação oficial para leitura técnica aplicada.")], project="Dossiê visual de três leituras por tema, com síntese autoral e uma aplicação verificável.", template="ficha-biblioteca-visual.md", fields=["Tema, pergunta de estudo e nível", "Obra, autor, edição, URL e licença", "Três conceitos-chave e evidências", "Aplicação prática e resultado", "Dúvidas, limites e próxima leitura"]),
    dict(id="trilha-iniciantes", icon="🌱", badge="START", title="Trilha para iniciantes", desc="Fundamentos em ordem, prática segura e primeiro portfólio.", subtitle="Uma rota clara do zero ao primeiro projeto documentado.", color="#57e3a1", add="Reduz a dispersão de quem começa, conectando fundamentos, prática autorizada, documentação e carreira.", steps=["Mapear objetivo, tempo disponível e conhecimentos prévios", "Estudar sistemas, redes, lógica e segurança básica", "Praticar em laboratório próprio com registro de evidências", "Publicar um primeiro projeto sem segredos ou dados pessoais"], resources=[("CS50x", "https://cs50.harvard.edu/x/", "Fundamentos de computação e resolução de problemas."), ("NICE Framework", "https://www.nist.gov/itl/applied-cybersecurity/nice", "Papéis, conhecimentos e habilidades em cibersegurança."), ("Python 3 Docs", "https://docs.python.org/3/", "Base oficial para automações iniciais.")], project="Plano 30/60/90 dias e um laboratório introdutório com README, diagrama e retrospectiva.", template="plano-trilha-iniciante.md", fields=["Objetivo profissional e disponibilidade semanal", "Diagnóstico de fundamentos", "Plano de 30, 60 e 90 dias", "Laboratório autorizado e evidências", "Critérios de conclusão e retrospectiva"]),
    dict(id="oportunidades-temporais", icon="⏳", badge="TIME", title="Radar de oportunidades", desc="Cursos, bolsas e vouchers com prazo, elegibilidade e verificação.", subtitle="Decisões com data, critérios e confirmação no provedor.", color="#ff8d8d", add="Cria uma camada temporal sobre oportunidades, sem tratar promoções antigas ou não verificadas como ofertas ativas.", steps=["Registrar provedor, oportunidade e fonte oficial", "Confirmar prazo, elegibilidade, custo e região", "Classificar como ativa, futura, encerrada ou a confirmar", "Definir ação e revisar na data prevista"], resources=[("ISC2 Certifications", "https://www.isc2.org/Certifications", "Fonte oficial de certificações e requisitos."), ("NICE Framework Resource Center", "https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center", "Recursos para planejar desenvolvimento profissional.")], project="Radar mensal com status, prazo, evidência de verificação, decisão e próxima revisão.", template="ficha-oportunidade-temporal.md", fields=["Oportunidade, provedor e URL oficial", "Prazo e fuso horário", "Elegibilidade, região e pré-requisitos", "Custo declarado e itens não confirmados", "Status, data de verificação e próxima revisão"]),
    dict(id="cti-avancado", icon="🧠", badge="CTI+", title="CTI avançado", desc="Requisitos, coleta, análise, confiança e comunicação.", subtitle="Inteligência útil, rastreável e orientada a decisões.", color="#a68fff", add="Aprofunda a central CTI com ciclo analítico, avaliação de fontes, nível de confiança e medida de utilidade.", steps=["Definir PIR, decisão apoiada e prazo", "Coletar fontes públicas autorizadas e registrar proveniência", "Analisar hipóteses concorrentes e nível de confiança", "Comunicar impacto, controles, validade e feedback"], resources=[("MITRE ATT&CK CTI Training", "https://attack.mitre.org/resources/training/cti", "Treinamento oficial para uso analítico do ATT&CK."), ("MISP", "https://www.misp-project.org/documentation/", "Documentação para organização e intercâmbio de inteligência."), ("MITRE ATT&CK", "https://attack.mitre.org/", "Base de conhecimento para contexto e mapeamento defensivo.")], project="Boletim CTI fictício com PIR, fontes, hipóteses, confiança, recomendações e validade.", template="plano-coleta-cti.md", fields=["PIR, decisão apoiada e destinatário", "Fontes, proveniência e confiabilidade", "Hipóteses e evidências a favor/contra", "Nível de confiança e lacunas", "Recomendações, validade e feedback"]),
    dict(id="osint-por-tarefa", icon="🔎", badge="OSINT", title="OSINT por tarefa", desc="Planejamento responsável, validação e evidências.", subtitle="Investigar menos, responder melhor e preservar limites.", color="#35d0ba", add="Organiza OSINT por pergunta e entregável, com minimização de dados, rastreabilidade e encerramento responsável.", steps=["Definir pergunta, base legal, autorização e limites", "Planejar fontes públicas e minimizar dados coletados", "Corroborar achados e preservar proveniência", "Entregar síntese, limitações e descarte seguro"], resources=[("Portal Brasileiro de Dados Abertos", "https://dados.gov.br/", "Conjuntos públicos para exercícios responsáveis."), ("OpenStreetMap", "https://www.openstreetmap.org/", "Dados geográficos abertos sujeitos aos termos."), ("ANPD", "https://www.gov.br/anpd/pt-br", "Referências oficiais brasileiras de proteção de dados.")], project="Relatório OSINT sobre organização fictícia ou dados próprios, sem identificação indevida de pessoas.", template="roteiro-osint-responsavel.md", fields=["Pergunta, finalidade, autorização e limites", "Fontes previstas e dados mínimos", "Registro de coleta e proveniência", "Corroboração, confiança e contradições", "Entrega, retenção e descarte"]),
    dict(id="cloud-cenarios-defensivos", icon="☁️", badge="CLOUD", title="Cloud: cenários defensivos", desc="Risco, controle, evidência e resposta em nuvem.", subtitle="Arquitetura segura explicada por decisões verificáveis.", color="#5aa9ff", add="Converte referências de Cloud Security em cenários defensivos com ameaça, prevenção, detecção e resposta.", steps=["Descrever arquitetura, dados e responsabilidade compartilhada", "Modelar abuso e impacto sem executar ataque", "Selecionar controles preventivos e detectivos", "Definir evidências, resposta e validação"], resources=[("AWS Well-Architected Security", "https://docs.aws.amazon.com/wellarchitected/latest/framework/security.html", "Princípios e perguntas de revisão de segurança."), ("Microsoft Security", "https://learn.microsoft.com/en-us/security/", "Documentação de segurança e proteção em nuvem."), ("Google Cloud Security Pillar", "https://docs.cloud.google.com/architecture/framework/security", "Orientação arquitetural oficial de segurança.")], project="Threat model de ambiente fictício multicloud com controles, logs, resposta e critérios de teste.", template="cenario-cloud-defensivo.md", fields=["Arquitetura, ativos e responsabilidade compartilhada", "Cenário de risco e impacto", "Controles preventivos e detectivos", "Logs, alertas e evidências", "Resposta, recuperação e validação"]),
    dict(id="comunidades-participacao", icon="🤝", badge="GROUP", title="Comunidades e participação", desc="Escolha, segurança, contribuição e aprendizagem em comunidade.", subtitle="Participar com propósito, limites e reciprocidade.", color="#f39be8", add="Vai além de indicar perfis: ensina a avaliar comunidades, entrar com segurança e transformar participação em aprendizagem.", steps=["Definir objetivo e critérios de escolha", "Verificar regras, moderação, privacidade e canais oficiais", "Observar antes de contribuir e proteger dados pessoais", "Registrar aprendizados, contribuições e decisão de permanência"], resources=[("OWASP Global", "https://www.youtube.com/c/OWASPGLOBAL", "Palestras e conteúdo público da comunidade OWASP."), ("IAPro Community", "https://github.com/IAPro-Community/AIOffice", "Exemplo de projeto comunitário aberto para estudo de colaboração.")], project="Mapa de cinco comunidades com critérios, plano de participação e contribuição segura de baixo risco.", template="ficha-comunidade.md", fields=["Comunidade, canal oficial e objetivo", "Regras, moderação e sinais de confiança", "Privacidade e riscos", "Plano de observação e contribuição", "Aprendizados e revisão de permanência"]),
    dict(id="prompts-aplicados", icon="🧩", badge="PROMPT", title="Prompts aplicados", desc="Contexto, teste, avaliação e proteção de dados.", subtitle="Prompts como artefatos testáveis, não como fórmulas mágicas.", color="#ffd75e", add="Transforma coleções de prompts em cartões versionados com objetivo, entradas, avaliação, limites e uso responsável.", steps=["Definir tarefa, público, dados permitidos e sucesso", "Escrever contexto, instruções, formato e exemplos", "Testar casos normais, limites e falhas", "Registrar versão, avaliação e salvaguardas"], resources=[("Learn Prompting", "https://learnprompting.org/pt/docs/intro", "Introdução em português a técnicas e limitações."), ("NIST AI RMF", "https://www.nist.gov/itl/ai-risk-management-framework", "Gestão de riscos para sistemas de IA."), ("Engenharia de Prompt — Alura", "https://www.alura.com.br/artigos/engenharia-prompt", "Visão introdutória em português.")], project="Biblioteca de cinco cartões de prompt avaliados com casos de teste, limites e histórico de versão.", template="cartao-prompt-aplicado.md", fields=["Tarefa, público e resultado esperado", "Dados permitidos e dados proibidos", "Prompt, entradas e formato de saída", "Casos de teste e rubrica", "Falhas, salvaguardas e versão"]),
    dict(id="appsec-progressao", icon="🔐", badge="APPSEC", title="AppSec por progressão", desc="Fundamentos, práticas, evidências e marcos de portfólio.", subtitle="Evolução mensurável do código ao programa de segurança.", color="#ff7f6e", add="Complementa o roadmap AppSec com níveis, marcos, entregáveis e critérios objetivos de progressão.", steps=["Fundamentos: HTTP, código, Git e modelagem de ameaças", "Prática: requisitos, revisão e testes em laboratório", "Integração: pipeline, dependências e evidências", "Programa: métricas, governança e melhoria contínua"], resources=[("OWASP ASVS", "https://asvs.owasp.org/", "Requisitos verificáveis de segurança de aplicações."), ("OWASP SAMM", "https://owasp.org/projects/samm", "Modelo de maturidade para programas de segurança."), ("Web Security Academy", "https://portswigger.net/web-security/", "Laboratórios educacionais autorizados de segurança web.")], project="Aplicação de laboratório com threat model, requisitos ASVS, testes autorizados e relatório de correções.", template="plano-progressao-appsec.md", fields=["Nível atual e pré-requisitos", "Competências e marco desejado", "Laboratórios autorizados", "Evidências e critérios de aceitação", "Revisão, lacunas e próximo nível"]),
    dict(id="adversary-awareness", icon="🛡️", badge="AWARE", title="Adversary Awareness", desc="Comportamentos adversários traduzidos em controles e detecções.", subtitle="Conhecer para defender, sem operacionalizar abuso.", color="#ff5f9e", add="Oferece leitura defensiva de comportamentos adversários, ligando risco, prevenção, telemetria e resposta.", steps=["Selecionar cenário fictício e ativos críticos", "Mapear comportamentos em alto nível com ATT&CK", "Relacionar controles, telemetria e hipóteses de detecção", "Executar tabletop e registrar lacunas defensivas"], resources=[("MITRE ATT&CK", "https://attack.mitre.org/", "Taxonomia pública de comportamentos para análise defensiva."), ("AttackIQ Academy", "https://academy.attackiq.com/courses/foundations-of-operationalizing-mitre-attck", "Fundamentos de operacionalização defensiva do ATT&CK."), ("DetectionLab", "https://github.com/clong/DetectionLab", "Ambiente de laboratório para pesquisa defensiva autorizada.")], project="Tabletop fictício com matriz comportamento-controle-telemetria-resposta, sem procedimentos de intrusão.", template="matriz-adversario-controle.md", fields=["Cenário, ativos e impacto", "Comportamentos em alto nível", "Controles preventivos", "Telemetria e hipótese de detecção", "Resposta, lacunas e responsáveis"]),
]

def cover(m: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" role="img" aria-label="{m['title']}"><defs><linearGradient id="a" x2="1" y2="1"><stop stop-color="#071220"/><stop offset="1" stop-color="#1a1238"/></linearGradient><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#7599c0" stroke-opacity=".10"/></pattern></defs><rect width="1200" height="360" rx="24" fill="url(#a)"/><rect width="1200" height="360" rx="24" fill="url(#g)"/><path d="M0 278H72L125 230H210M1200 75H1090L1030 135H980M1200 302H1110L1060 252H985" stroke="{m['color']}" stroke-width="3" opacity=".65" fill="none"/><circle cx="1020" cy="180" r="78" fill="none" stroke="{m['color']}" stroke-width="2" opacity=".7"/><rect x="960" y="132" width="120" height="96" rx="20" fill="{m['color']}" fill-opacity=".12" stroke="{m['color']}" stroke-width="3"/><text x="1020" y="190" text-anchor="middle" fill="{m['color']}" font-family="system-ui,sans-serif" font-size="24" font-weight="800">{m['badge']}</text><rect x="78" y="68" width="100" height="5" rx="2" fill="{m['color']}"/><text x="78" y="115" fill="{m['color']}" font-family="system-ui,sans-serif" font-size="22" font-weight="600" letter-spacing="4">CYBER KNOWLEDGE HUB 5.0</text><text x="78" y="190" fill="#edf7ff" font-family="system-ui,sans-serif" font-size="44" font-weight="700">{m['title']}</text><text x="80" y="240" fill="#b4c8e0" font-family="system-ui,sans-serif" font-size="22">{m['subtitle']}</text><text x="80" y="310" fill="{m['color']}" font-family="system-ui,sans-serif" font-size="18">LEARN · BUILD · DEFEND · SHARE</text></svg>\n'''

def page(m: dict) -> str:
    resources = "\n".join(f"| [{n}]({u}) | {d} |" for n, u, d in m["resources"])
    steps = "\n".join(f"- [ ] {s}" for s in m["steps"])
    return f'''![{m['title']}](../assets/hub-{m['id']}.svg)

# {m['icon']} {m['title']}

{m['desc']}

[🏠 Central](README.md) · [🧭 Carreiras](roadmaps-carreira.md) · [🔍 Índice](indice-recursos.csv) · [🧪 Laboratórios](laboratorios.md)

## O que esta central acrescenta

{m['add']}

## Fluxo recomendado

{steps}

## Referências selecionadas

| Recurso | Como usar |
|---|---|
{resources}

## Modelo reutilizável

Use o [{m['template']}](modelos/{m['template']}) para registrar decisões, evidências, limitações e revisão.

## Entregável de portfólio

{m['project']}

### Critérios de aceitação

- [ ] Objetivo, escopo, autorização e premissas estão explícitos.
- [ ] Fontes e evidências são rastreáveis; incertezas não foram apresentadas como fatos.
- [ ] Não há segredos, dados pessoais desnecessários ou material protegido reproduzido.
- [ ] O resultado foi revisado e inclui próximo passo mensurável.

> Conteúdo educacional e defensivo. Pratique somente em ambientes próprios ou autorizados e confirme condições nas fontes oficiais.
'''

def model(m: dict) -> str:
    sections = "\n\n".join(f"## {field}\n\n- Preencher:\n- Evidência/URL:\n- Decisão ou resultado:\n" for field in m["fields"])
    return f'''# Modelo — {m['title']}

> Copie este arquivo para o projeto. Não registre senhas, tokens, dados pessoais desnecessários ou informações confidenciais.

## Identificação

- Responsável:
- Data e fuso: America/Cuiaba
- Objetivo:
- Estado: proposta / aprovado / em execução / testado / publicado

{sections}
## Revisão final

- [ ] Escopo e autorização conferidos.
- [ ] Fontes e datas registradas.
- [ ] Limitações e riscos declarados.
- [ ] Dados sensíveis removidos.
- [ ] Próximo passo definido.
'''

def main() -> None:
    MODELS.mkdir(parents=True, exist_ok=True)
    for module in MODULES:
        (ASSETS / f"hub-{module['id']}.svg").write_text(cover(module), encoding="utf-8", newline="\n")
        (CATALOG / f"{module['id']}.md").write_text(page(module), encoding="utf-8", newline="\n")
        (MODELS / module["template"]).write_text(model(module), encoding="utf-8", newline="\n")
    module_path = CATALOG / "hub-modules.json"
    current = json.loads(module_path.read_text(encoding="utf-8"))
    ids = {m["id"] for m in MODULES}
    current = [m for m in current if m["id"] not in ids]
    for m in MODULES:
        current.append({k: m[k] for k in ("id", "icon", "title", "desc", "color", "steps", "resources", "project")})
        current[-1]["resources"] = [{"title": n, "url": u, "description": d} for n, u, d in m["resources"]]
    module_path.write_text(json.dumps(current, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

if __name__ == "__main__":
    main()
