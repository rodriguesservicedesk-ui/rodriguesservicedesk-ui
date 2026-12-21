"""Generate the Hub 5.x learning centers and their original SVG covers."""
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
    dict(id="engenharia-appsec", icon="🧱", badge="APPSEC+", title="Engenharia AppSec na Prática", desc="Código, ameaças, esteira, cultura e maturidade conectados por evidências.", subtitle="Segurança de aplicações como engenharia, não apenas pentest.", color="#ff6f91", add="Conecta competências que costumam aparecer separadas: compreensão da arquitetura, revisão de código independente de linguagem, modelagem de ameaças, controles da esteira, comunicação de risco, Security Champions e evolução de maturidade.", steps=["Mapear finalidade, arquitetura, dados, usuários e fronteiras de confiança", "Revisar código e requisitos com critérios verificáveis, sem depender de uma única linguagem", "Projetar controles proporcionais na esteira e validar em ambiente autorizado", "Comunicar risco, acompanhar correção, retestar e priorizar a evolução do programa"], resources=[("OWASP ASVS", "https://asvs.owasp.org/", "Requisitos verificáveis para orientar revisão, implementação e teste."), ("OWASP Threat Modeling", "https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html", "Orientação oficial para entender sistema, ameaças, controles e validação."), ("OWASP Cheat Sheet Series", "https://cheatsheetseries.owasp.org/", "Recomendações práticas para desenvolvimento e revisão segura."), ("OWASP SAMM", "https://owasp.org/projects/samm", "Modelo para avaliar e evoluir a maturidade de segurança de software."), ("Web Security Academy", "https://portswigger.net/web-security/", "Laboratórios educacionais autorizados para validar conhecimentos.")], project="Dossiê AppSec de uma aplicação própria ou fictícia com mapa de contexto, threat model, revisão de código, matriz de controles da esteira, comunicação de risco, reteste e backlog de maturidade.", template="dossie-engenharia-appsec.md", fields=["Contexto, arquitetura, dados e autorização", "Revisão de código e requisitos verificáveis", "Ameaças, riscos, controles e decisões", "Esteira, evidências, exceções e reteste", "Comunicação, Security Champions e maturidade"], capabilities=[("Contexto e arquitetura", "Finalidade, atores, dados, dependências e fronteiras de confiança", "Diagrama e inventário versionados"), ("Revisão de código", "Fluxo de dados, autenticação, autorização, validação, erros e segredos", "Checklist, achados e correções rastreáveis"), ("Modelagem de ameaças", "Abusos plausíveis, impacto, controles e risco residual", "Threat model revisado com o time"), ("Esteira segura", "SAST, SCA, DAST, IAST, segredos, IaC e artefatos", "Política de gates, exceções e evidências"), ("Cultura e comunicação", "Risco em linguagem técnica e de negócio, empatia e responsáveis", "Memória de decisão e plano de correção"), ("Programa e maturidade", "Security Champions, métricas úteis, backlog e melhoria contínua", "Avaliação periódica e próximo marco")], pipeline=[("Antes do commit", "Segredos, dependências e orientação local", "Bloquear credenciais; orientar correção rápida"), ("Pull request", "Revisão humana, SAST, SCA e IaC", "Triage por contexto; exceção com prazo e responsável"), ("Build e teste", "Testes de segurança e DAST/IAST em ambiente autorizado", "Falhas reproduzíveis e evidência sem dados sensíveis"), ("Release", "Risco residual, artefatos, proveniência e aceite", "Decisão registrada antes da promoção"), ("Operação", "Monitoramento, reporte, correção e reteste", "Aprendizado retorna ao código, requisitos e backlog")]),
    dict(id="adversary-awareness", icon="🛡️", badge="AWARE", title="Adversary Awareness", desc="Comportamentos adversários traduzidos em controles e detecções.", subtitle="Conhecer para defender, sem operacionalizar abuso.", color="#ff5f9e", add="Oferece leitura defensiva de comportamentos adversários, ligando risco, prevenção, telemetria e resposta.", steps=["Selecionar cenário fictício e ativos críticos", "Mapear comportamentos em alto nível com ATT&CK", "Relacionar controles, telemetria e hipóteses de detecção", "Executar tabletop e registrar lacunas defensivas"], resources=[("MITRE ATT&CK", "https://attack.mitre.org/", "Taxonomia pública de comportamentos para análise defensiva."), ("AttackIQ Academy", "https://academy.attackiq.com/courses/foundations-of-operationalizing-mitre-attck", "Fundamentos de operacionalização defensiva do ATT&CK."), ("DetectionLab", "https://github.com/clong/DetectionLab", "Ambiente de laboratório para pesquisa defensiva autorizada.")], project="Tabletop fictício com matriz comportamento-controle-telemetria-resposta, sem procedimentos de intrusão.", template="matriz-adversario-controle.md", fields=["Cenário, ativos e impacto", "Comportamentos em alto nível", "Controles preventivos", "Telemetria e hipótese de detecção", "Resposta, lacunas e responsáveis"]),
    dict(id="api-security", icon="🔗", badge="API", title="Segurança de APIs", desc="Requisitos, autorização, validação e evidências para APIs seguras.", subtitle="Projetar, verificar e corrigir APIs em ambientes autorizados.", color="#38d6c8", add="Separa a segurança de APIs da trilha geral de AppSec e organiza decisões de projeto, requisitos, testes autorizados e correções verificáveis.", steps=["Definir ativos, consumidores, dados e fronteiras de confiança", "Mapear autenticação, autorização, validação e limites de uso", "Testar requisitos em API própria ou laboratório autorizado", "Registrar achados, correções, reteste e riscos residuais"], resources=[("OWASP ASVS", "https://asvs.owasp.org/", "Requisitos verificáveis para aplicações e serviços."), ("API Security Testing Workshop", "https://www.youtube.com/watch?v=l0ISDMUpm68", "Oficina educacional para estudo em laboratório autorizado."), ("Segurança de APIs — Red Hat", "https://www.redhat.com/pt-br/topics/security/api-security", "Visão conceitual sobre riscos e controles em APIs.")], project="API fictícia com inventário de endpoints, matriz de autorização, requisitos de segurança, testes autorizados e relatório de reteste.", template="modelo-seguranca-api.md", fields=["Escopo, ativos, consumidores e dados", "Inventário de endpoints e fronteiras", "Autenticação, autorização e validação", "Testes autorizados, evidências e correções", "Reteste, riscos residuais e responsáveis"]),
    dict(id="mobile-security", icon="📱", badge="MOBILE", title="Mobile Security", desc="Arquitetura, armazenamento, comunicação e privacidade em aplicações móveis.", subtitle="Segurança mobile do projeto ao teste responsável.", color="#70a5ff", add="Conecta desenvolvimento mobile, AppSec e privacidade em uma trilha própria, com análise de arquitetura e evidências sem instruções de abuso.", steps=["Descrever plataforma, arquitetura, dados e permissões", "Revisar armazenamento, comunicação, autenticação e privacidade", "Avaliar aplicação própria ou laboratório autorizado", "Priorizar correções, retestar e documentar limitações"], resources=[("Mobile Security — Oryon Farias", "https://www.youtube.com/watch?v=oMmzSbaj3Gk", "Palestra introdutória em português sobre segurança mobile."), ("Android com Kotlin", "https://www.youtube.com/watch?v=Iz08OTTjR04", "Base de desenvolvimento para compreender a superfície da aplicação."), ("OWASP Global", "https://www.youtube.com/c/OWASPGLOBAL", "Canal comunitário com conteúdo público de segurança de aplicações.")], project="Revisão defensiva de aplicativo de laboratório com diagrama, inventário de dados, checklist de controles e plano de correção.", template="plano-mobile-security.md", fields=["Plataforma, arquitetura e versão", "Dados, permissões e privacidade", "Armazenamento e comunicação", "Autenticação, sessão e dependências", "Evidências, correções, reteste e limites"]),
    dict(id="palestras-conferencias", icon="🎤", badge="TALKS", title="Palestras e Conferências", desc="Curadoria, fichamento e aplicação de conteúdo técnico apresentado ao vivo ou gravado.", subtitle="Assistir com objetivo, verificar fontes e transformar ideias em prática.", color="#ffb45d", add="Torna palestras e conferências um percurso de aprendizagem com contexto, evidências, síntese autoral e aplicação, em vez de uma lista solta de vídeos.", steps=["Definir tema, pergunta de aprendizagem e nível", "Confirmar autoria, evento, data e fonte original", "Registrar ideias, evidências, dúvidas e referências citadas", "Aplicar um insight e revisar o que mudou na prática"], resources=[("Atribuições de Ataques na Visão de CTI", "https://www.youtube.com/watch?v=JallvQuZXZA", "Palestra para refletir sobre atribuição, evidências e limites."), ("DevSecOps Desenvolvimento Seguro", "https://www.youtube.com/watch?v=_ngBWBkq6wA", "Conteúdo sobre integração de segurança ao desenvolvimento."), ("Defesa Cibernética", "https://www.youtube.com/watch?v=Sc1VQkN3xiw", "Palestra introdutória para ampliar repertório defensivo.")], project="Caderno de três palestras com ficha técnica, síntese autoral, referências verificadas e uma aplicação prática por conteúdo.", template="ficha-palestra-conferencia.md", fields=["Palestra, autoria, evento, data e URL", "Pergunta de aprendizagem e contexto", "Ideias centrais e evidências", "Referências citadas e verificação", "Aplicação, limites e próxima palestra"]),
    dict(id="mapa-funcoes-cyber", icon="🧭", badge="ROLES", title="Mapa de Funções em Cyber", desc="Papéis, tarefas, competências, evidências e rotas de desenvolvimento.", subtitle="Escolher uma função pelo trabalho real, não apenas pelo título.", color="#b894ff", add="Expande os roadmaps em um mapa comparável de funções, conectando tarefas, conhecimentos, habilidades, projetos e próximos passos.", steps=["Selecionar famílias de trabalho e funções de interesse", "Comparar tarefas, conhecimentos, habilidades e contexto", "Mapear lacunas e evidências já existentes", "Definir experimento de carreira e revisão em 30/60/90 dias"], resources=[("NICE Framework", "https://www.nist.gov/itl/applied-cybersecurity/nice", "Estrutura oficial de trabalho e competências em cibersegurança."), ("NICE Framework Resource Center", "https://www.nist.gov/itl/applied-cybersecurity/nice/nice-framework-resource-center", "Materiais para explorar papéis, tarefas e desenvolvimento."), ("roadmap.sh", "https://roadmap.sh/", "Mapas visuais complementares para tecnologias e funções.")], project="Mapa comparativo de cinco funções com tarefas, competências, lacunas, evidências e plano 30/60/90.", template="mapa-funcao-cyber.md", fields=["Função, família e contexto de trabalho", "Tarefas e resultados esperados", "Conhecimentos, habilidades e ferramentas", "Evidências existentes e lacunas", "Experimento e plano 30/60/90"]),
    dict(id="pesquisa-responsavel", icon="🔎", badge="RESEARCH", title="Ferramentas de Pesquisa Responsável", desc="Seleção de fontes e ferramentas com finalidade, limites e proveniência.", subtitle="Pesquisar com método, minimização de dados e responsabilidade.", color="#45df91", add="Cria uma caixa de ferramentas orientada por tarefa e risco, distinguindo fonte pública, dado aberto, arquivo histórico e tratamento responsável.", steps=["Definir pergunta, finalidade, base de uso e limites", "Selecionar a fonte menos invasiva e registrar termos", "Coletar somente o necessário e preservar proveniência", "Corroborar, declarar incertezas e encerrar com retenção mínima"], resources=[("Dados Abertos do Brasil", "https://dados.gov.br/", "Fonte oficial para exercícios com conjuntos de dados públicos."), ("Wayback Machine", "https://archive.org/web", "Consulta histórica sujeita a contexto, termos e limitações."), ("ANPD", "https://www.gov.br/anpd/pt-br", "Referências oficiais brasileiras sobre proteção de dados.")], project="Plano de pesquisa sobre tema não pessoal com matriz fonte-finalidade-risco, registro de proveniência e política de descarte.", template="plano-pesquisa-responsavel.md", fields=["Pergunta, finalidade, autorização e limites", "Ferramenta, fonte, termos e justificativa", "Dados mínimos e proveniência", "Corroboração, incertezas e riscos", "Entrega, retenção, descarte e revisão"]),
    dict(id="estante-tecnica", icon="📚", badge="SHELF", title="Estante Técnica Responsável", desc="Categorias, metadados, progresso e fontes legais para leitura técnica.", subtitle="Uma biblioteca visual sem PDFs irregulares ou capas copiadas.", color="#f0a85a", add="Converte uma lista extensa de livros em uma estante responsável: temas claros, fonte legal, edição, idioma, licença, estado de leitura e aplicação prática.", steps=["Definir objetivo e selecionar uma das onze estantes", "Confirmar autoria, edição, fonte legal, idioma e licença", "Registrar estado, progresso, notas próprias e dúvidas", "Aplicar um conceito, revisar evidências e escolher a próxima leitura"], resources=[("Open Data Structures", "https://opendatastructures.org/", "Livro aberto de estruturas de dados e algoritmos."), ("Pro Git", "https://git-scm.com/book/en/v2", "Livro oficial e gratuito sobre Git e colaboração."), ("Security Engineering", "https://www.cl.cam.ac.uk/archive/rja14/book.html", "Página autoral para estudo de engenharia de segurança."), ("The Linux Command Line", "https://linuxcommand.org/tlcl.php", "Edição online disponibilizada pelo autor.")], project="Estante com onze áreas, seis fichas bibliográficas legais e dois relatórios de leitura aplicada, sem redistribuir obras protegidas.", template="registro-leitura-tecnica.md", fields=["Estante, objetivo e pergunta de leitura", "Título, autoria, edição e ISBN confirmado", "Fonte legal, licença, idioma e custo", "Estado, progresso, notas e evidências", "Aplicação prática, revisão e próxima leitura"], shelves=[("Algoritmos e estruturas", "Raciocínio, complexidade e estruturas de dados", "formacao-tecnica.md"), ("Arquitetura e sistemas", "Decisões, componentes, integração e qualidade", "dev-backend-linguagens.md"), ("Carreira e aprendizagem", "Plano de desenvolvimento, comunicação e prática", "roadmaps-carreira.md"), ("Dados e estatística", "Análise, modelagem, visualização e interpretação", "dev-dados-ia.md"), ("Agilidade e entrega", "Valor, ciclos curtos, testes e retrospectivas", "laboratorios.md"), ("DevOps e confiabilidade", "Automação, infraestrutura, observabilidade e operação", "dev-infra-devops.md"), ("Cultura organizacional", "Colaboração, decisão e melhoria contínua", "comunidades-participacao.md"), ("Entrevistas técnicas", "Fundamentos, comunicação e evidências de competência", "trilha-iniciantes.md"), ("Liderança e equipes", "Feedback, facilitação, responsabilidade e segurança psicológica", "roadmaps-carreira.md"), ("Métodos e métricas", "Fluxo, previsibilidade, experimentos e limites", "laboratorios.md"), ("Padrões e design", "Manutenibilidade, refatoração, UX e decisões de projeto", "dev-frontend-design.md")], states=["Selecionado", "Na fila", "Em leitura", "Aplicado", "Revisado"]),
]

def cover(m: dict) -> str:
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" role="img" aria-label="{m['title']}"><defs><linearGradient id="a" x2="1" y2="1"><stop stop-color="#071220"/><stop offset="1" stop-color="#1a1238"/></linearGradient><pattern id="g" width="40" height="40" patternUnits="userSpaceOnUse"><path d="M40 0H0V40" fill="none" stroke="#7599c0" stroke-opacity=".10"/></pattern></defs><rect width="1200" height="360" rx="24" fill="url(#a)"/><rect width="1200" height="360" rx="24" fill="url(#g)"/><path d="M0 278H72L125 230H210M1200 75H1090L1030 135H980M1200 302H1110L1060 252H985" stroke="{m['color']}" stroke-width="3" opacity=".65" fill="none"/><circle cx="1020" cy="180" r="78" fill="none" stroke="{m['color']}" stroke-width="2" opacity=".7"/><rect x="960" y="132" width="120" height="96" rx="20" fill="{m['color']}" fill-opacity=".12" stroke="{m['color']}" stroke-width="3"/><text x="1020" y="190" text-anchor="middle" fill="{m['color']}" font-family="system-ui,sans-serif" font-size="24" font-weight="800">{m['badge']}</text><rect x="78" y="68" width="100" height="5" rx="2" fill="{m['color']}"/><text x="78" y="115" fill="{m['color']}" font-family="system-ui,sans-serif" font-size="22" font-weight="600" letter-spacing="4">CYBER KNOWLEDGE HUB 5.0</text><text x="78" y="190" fill="#edf7ff" font-family="system-ui,sans-serif" font-size="44" font-weight="700">{m['title']}</text><text x="80" y="240" fill="#b4c8e0" font-family="system-ui,sans-serif" font-size="22">{m['subtitle']}</text><text x="80" y="310" fill="{m['color']}" font-family="system-ui,sans-serif" font-size="18">LEARN · BUILD · DEFEND · SHARE</text></svg>\n'''

def page(m: dict) -> str:
    resources = "\n".join(f"| [{n}]({u}) | {d} |" for n, u, d in m["resources"])
    steps = "\n".join(f"- [ ] {s}" for s in m["steps"])
    shelves = ""
    if m.get("shelves"):
        shelf_rows = "\n".join(f"| {name} | {focus} | [Explorar]({link}) |" for name, focus, link in m["shelves"])
        states = " → ".join(m["states"])
        shelves = f'''## Estantes temáticas

| Estante | Foco | Continuidade no Hub |
|---|---|---|
{shelf_rows}

## Estados de leitura

`{states}`

O estado indica organização pessoal, não qualidade da obra. Registre data, evidência e próximo passo no modelo; não publique cópias, capas ou trechos extensos sem licença.

'''
    capabilities = ""
    if m.get("capabilities"):
        capability_rows = "\n".join(f"| {name} | {focus} | {evidence} |" for name, focus, evidence in m["capabilities"])
        pipeline_rows = "\n".join(f"| {stage} | {controls} | {decision} |" for stage, controls, decision in m["pipeline"])
        capabilities = f'''## Mapa de capacidades

| Capacidade | Foco | Evidência esperada |
|---|---|---|
{capability_rows}

## Gates proporcionais da esteira

| Momento | Controles | Decisão responsável |
|---|---|---|
{pipeline_rows}

Automação apoia a decisão; não substitui entendimento do contexto, revisão humana, tratamento de falso positivo ou aceite formal de risco.

'''
    source_note = ""
    if m.get("source_note"):
        source_note = f'''## Origem e limites da adaptação

{m["source_note"]}

'''
    footer_note = ""
    if m["id"] == "biblioteca-visual":
        footer_note = "\n**Organização complementar:** [Estante Técnica Responsável](estante-tecnica.md) — onze áreas, estados de leitura e fontes legais.\n"
    return f'''![{m['title']}](../assets/hub-{m['id']}.svg)

# {m['icon']} {m['title']}

{m['desc']}

[🏠 Central](README.md) · [🧭 Carreiras](roadmaps-carreira.md) · [🔍 Índice](indice-recursos.csv) · [🧪 Laboratórios](laboratorios.md)

## O que esta central acrescenta

{m['add']}

## Fluxo recomendado

{steps}

{shelves}{capabilities}{source_note}## Referências selecionadas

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
{footer_note}'''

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
        cover_svg = cover(module)
        if module["id"] in {"api-security", "mobile-security", "palestras-conferencias", "mapa-funcoes-cyber", "pesquisa-responsavel"}:
            cover_svg = cover_svg.replace("CYBER KNOWLEDGE HUB 5.0", "CYBER KNOWLEDGE HUB 5.1")
        elif module["id"] == "estante-tecnica":
            cover_svg = cover_svg.replace("CYBER KNOWLEDGE HUB 5.0", "CYBER KNOWLEDGE HUB 5.2")
        elif module["id"] == "engenharia-appsec":
            cover_svg = cover_svg.replace("CYBER KNOWLEDGE HUB 5.0", "CYBER KNOWLEDGE HUB 5.3")
        (ASSETS / f"hub-{module['id']}.svg").write_text(cover_svg, encoding="utf-8", newline="\n")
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
