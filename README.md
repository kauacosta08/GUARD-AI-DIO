# GUARD-AI-DIO
Agente de IA focado em cibersegurança

Este repositório contém a evolução do DIO Agent desenvolvido durante o desafio Guard AI da DIO. O objetivo do projeto foi transformar um agente de inteligência artificial genérico em um mentor especialista em cibersegurança e AppSec, capaz de conduzir análises técnicas, fazer perguntas de contexto antes de sugerir qualquer comando e orientar correções seguindo boas práticas de mercado, tudo isso sem treinar um modelo do zero, apenas estruturando arquivos de conhecimento, persona e skills no harness Hermes.

O que eu aprendi:
Durante as aulas e a construção prática do projeto, ficou muito claro como a engenharia de contexto muda completamente o comportamento de um agente de IA. Em vez de entregar respostas prontas ou genéricas, aprendi a configurar um agente para pensar como um analista de segurança de verdade: primeiro investigando o cenário, entendendo a superfície de ataque e avaliando impacto, probabilidade e severidade antes de propor uma solução. Na prática, também consolidei conceitos fundamentais de AppSec, como a identificação de falhas de SQL Injection na montagem de queries, o mapeamento de técnicas no MITRE ATT&CK, a mitigação com consultas parametrizadas e a aplicação da tríade CIA (Confidencialidade, Integridade e Disponibilidade) na avaliação de riscos.

Arquivos criados e alterados:
Para especializar o agente no projeto, estruturei e modifiquei os seguintes arquivos dentro do repositório:

agent/knowledge/security-basics.md: Adicionei a base teórica de consulta do agente contendo os conceitos de vulnerabilidade, ameaça, risco, a tríade CIA e boas práticas de segurança defensiva.
skills/vulnerability-analysis/SKILL.md e README.md: Criei a skill principal vista nas aulas, que guia o agente na auditoria de código e infraestrutura, classificando falhas por impacto, probabilidade e severidade.
skills/devsecops-review/SKILL.md e README.md: Criei uma segunda skill como melhoria própria para levar a segurança ao ciclo de desenvolvimento, revisando códigos e configurações antes do deploy.
AGENTS.md: Atualizei a tabela de habilidades disponíveis na raiz do projeto registrando tanto a vulnerability-analysis quanto a devsecops-review para que o agente saiba exatamente quando acionar cada uma.

A melhoria que escolhi implementar:
Além de reproduzir a skill de análise de vulnerabilidades das aulas, escolhi evoluir o agente criando a skill devsecops-review. A ideia foi trazer a revisão de segurança para antes da aplicação ir para produção. Quando recebe um trecho de código, Dockerfile ou arquivo de configuração, o agente primeiro pergunta sobre o ambiente de destino, nível de exposição e gestão de segredos, e depois entrega um parecer padronizado indicando se o deploy está Aprovado, Aprovado com Ressalvas ou Bloqueado, acompanhado de um checklist pré-deploy.
