# Skill: DevSecOps Review (`devsecops-review`)

## O que é
Esta skill especializa o DIO Agent (Hermes) para atuar como um revisor de segurança no ciclo de desenvolvimento (*Shift-Left Security*). Em vez de apontar falhas apenas depois que a aplicação já está no ar, ele inspeciona alterações de código, Dockerfiles e arquivos de configuração antes do deploy.

## Como funciona

1. **Pergunta o contexto:** 

Antes de dar qualquer resposta pronta, o agente verifica se o código vai para produção ou laboratório, se ficará exposto à internet e como os segredos são gerenciados.

2. **Avalia riscos:** 

Analisa credenciais expostas (*hardcoded*), validação de entradas, permissões excessivas e configurações inseguras de containers ou servidores.

3. **Entrega um parecer padronizado:** 

Classifica cada achado por **Impacto**, **Probabilidade** e **Severidade**, definindo o status do deploy (`APROVADO`, `APROVADO COM RESSALVAS` ou `BLOQUEADO`).

## Exemplo de uso
> *"Hermes, revise este trecho de código antes de eu subir para produção."*