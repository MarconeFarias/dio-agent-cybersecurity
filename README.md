# 🛡️ DIO Agent — Especialização em Cibersegurança

> Evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) focada em Segurança da Informação e análise defensiva de vulnerabilidades.

## 🎯 Sobre a especialização

Esta especialização transforma o mentor da DIO em um **Mentor de Cibersegurança** focado em formar profissionais capazes de pensar como **analistas de segurança**. Em vez de apenas entregar respostas prontas ou comandos isolados, o agente guia o estudante pelo raciocínio defensivo.

### Como o agente atua

- **Postura de mentor:** adapta a linguagem ao nível do estudante e estimula o pensamento crítico.
- **Contexto antes da ação:** faz perguntas sobre o sistema, tecnologia e ambiente (estudo ou produção) antes de analisar qualquer falha.
- **Foco em fundamentos e defesa:** explica o conceito da vulnerabilidade, o princípio de segurança afetado (Confidencialidade, Integridade e Disponibilidade) e recomenda medidas defensivas e boas práticas.
- **Análise estruturada de risco:** ajuda a classificar impacto, probabilidade e severidade (Baixa, Média, Alta ou Crítica).
- **Segurança ética:** incentiva apenas ambientes de laboratório e nunca fornece instruções para invasão ou ataques contra sistemas reais.

### Skill principal

- **`vulnerability-analysis`:** acionada sempre que o estudante pergunta sobre vulnerabilidades, CVEs, falhas de segurança, avaliação de servidores, riscos, boas práticas ou análise defensiva.

## 🗂️ Arquivos criados e alterados

- `agent/persona.md`: Adicionada a postura de mentor de segurança, fazendo perguntas de contexto antes de agir e orientando boas práticas defensivas.
- `agent/knowledge/security-basics.md`: Incluídos os fundamentos de vulnerabilidade, ameaça, risco, tríade CIA (Confidencialidade, Integridade e Disponibilidade) e boas práticas.
- `skills/vulnerability-analysis/SKILL.md`: Criado o roteiro passo a passo de análise defensiva: entender o cenário, explicar o conceito, analisar o risco, investigar, recomendar melhorias e verificar o aprendizado.
- `skills/vulnerability-analysis/README.md`: documentação da skill para leitura humana.
- `AGENTS.md`: registro da nova base de conhecimento e da skill na tabela oficial.
- `app.py`: código de laboratório em memória usado para testar e mitigar SQL Injection.

## ✨ Melhoria implementada
Implementada a padronização das respostas no SKILL.md (com Resumo, Conceito, Impacto, Probabilidade, Severidade e Correção) e documentado o ciclo de validação antes/depois no laboratório prático app.py

## 🚀 Como rodar no Hermes
1. Instale o [Hermes Agent](https://hermes-agent.nousresearch.com/docs).
2. Clone este repositório e **abra o terminal dentro da pasta do projeto**:
   ```bash
   git clone https://github.com/MarconeFarias/dio-agent-cybersecurity.git
   cd dio-agent-cybersecurity
   ```
3. Inicie o agente:
   ```bash
   hermes
   ```

## 📸 Evidências de funcionamento

### 1. Agente investigando o contexto como mentor
![Hermes lendo persona.md e SKILL.md](prints/1-contexto.png)

### 2. Análise do `app.py` vulnerável (SQL Injection + MITRE ATT&CK)
![Código vulnerável](prints/2-vulneravel.png)

### 3. Nova varredura validando a correção com consulta parametrizada
![Código corrigido](prints/3-corrigido.png)