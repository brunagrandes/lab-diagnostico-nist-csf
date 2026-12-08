# Laboratório: Diagnóstico NIST CSF 2.0

**Laboratório de GRC · Série Construtora Alicerce · Maturidade em segurança**

Autoavaliação de maturidade em segurança nas seis funções do NIST Cybersecurity Framework 2.0, com perfil atual, perfil alvo e plano de melhoria.

> A Construtora Alicerce é uma empresa fictícia. As notas foram atribuídas a partir de entrevistas simuladas e das evidências dos outros laboratórios da série.

📽️ **Apresentação:** [lab-diagnostico-nist-csf.pdf](lab-diagnostico-nist-csf.pdf)

---

## Estrutura do repositório

```
lab-diagnostico-nist-csf/
├── dados/
│   └── avaliacao.csv              # 22 categorias: nota atual, nota alvo e evidência
├── diagnostico.py                 # calcula as médias e desenha o radar
├── radar.svg                      # gráfico gerado pelo script
└── lab-diagnostico-nist-csf.pdf   # apresentação
```

**Como rodar:** `python diagnostico.py` (Python 3, sem bibliotecas extras).

## O cenário

| | |
|---|---|
| **A empresa** | Construtora fictícia com sede e canteiros de obra. Usa ERP financeiro, nuvem de projetos e e-mail, sem ninguém dedicado à segurança. |
| **O framework** | NIST Cybersecurity Framework 2.0, de 2024: seis funções e 22 categorias. A versão 2.0 trouxe a função Governar. |
| **As notas** | Dadas a partir de entrevistas simuladas com diretoria, TI e financeiro, e das evidências dos outros laboratórios da série. |

## Escala de maturidade

| Nível | Nome | Como é na prática |
|:-:|---|---|
| 0 | Inexistente | Nada é feito |
| 1 | Parcial | Feito de forma informal, depende de quem está no dia |
| 2 | Informado pelo risco | Prática aprovada, mas não aplicada na empresa toda |
| 3 | Repetível | Política formal, aplicada sempre do mesmo jeito |
| 4 | Adaptativo | Melhora contínua com base em indicadores e incidentes |

Escala adaptada dos níveis (tiers) do CSF 2.0. No framework, os níveis descrevem a organização como um todo; neste laboratório, cada categoria recebe a sua nota.

## Perfil atual e perfil alvo

**Maturidade média de 1,1 hoje, com meta de 2,8.**

![Radar com o perfil atual (área azul) e o perfil alvo (linha tracejada)](radar.svg)

| Função | Atual | Alvo | Lacuna |
|---|:-:|:-:|:-:|
| Governar | 1,00 | 2,83 | 1,83 |
| Identificar | 1,33 | 2,67 | 1,33 |
| Proteger | 1,60 | 3,00 | 1,40 |
| Detectar | 0,50 | 2,50 | **2,00** |
| Responder | 1,25 | 2,75 | 1,50 |
| Recuperar | 0,50 | 2,50 | **2,00** |
| **Geral (22 categorias)** | **1,14** | **2,77** | **1,64** |

## As 22 categorias

| Função | Categoria | Atual | Alvo | Evidência |
|---|---|:-:|:-:|---|
| Governar | **GV.OC** Contexto organizacional | 2 | 3 | Conhece clientes e obrigações legais como a LGPD mas nada está documentado |
| Governar | **GV.RM** Estratégia de gestão de riscos | 1 | 3 | Não há apetite de risco nem método definido |
| Governar | **GV.RR** Papéis e responsabilidades | 1 | 3 | Ninguém é formalmente responsável por segurança; a TI acumula a função |
| Governar | **GV.PO** Políticas | 1 | 3 | Existem só regras informais de uso |
| Governar | **GV.OV** Supervisão | 0 | 2 | A diretoria não acompanha nenhum indicador de segurança |
| Governar | **GV.SC** Riscos da cadeia de suprimentos | 1 | 3 | Fornecedores têm acesso a sistemas sem avaliação prévia |
| Identificar | **ID.AM** Gestão de ativos | 2 | 3 | Há inventário de equipamentos mas não de dados |
| Identificar | **ID.RA** Avaliação de riscos | 1 | 3 | Nunca foi feita uma avaliação de riscos formal |
| Identificar | **ID.IM** Melhoria | 1 | 2 | Problemas passados não geram lições registradas |
| Proteger | **PR.AA** Identidade e controle de acesso | 1 | 3 | A revisão de acessos encontrou 16 problemas em 39 acessos |
| Proteger | **PR.AT** Conscientização e treinamento | 1 | 3 | Não há treinamento contra phishing |
| Proteger | **PR.DS** Segurança dos dados | 2 | 3 | Backup diário existe mas a restauração nunca foi testada |
| Proteger | **PR.PS** Segurança das plataformas | 2 | 3 | Notebooks se atualizam sozinhos; o servidor do canteiro não |
| Proteger | **PR.IR** Resiliência da infraestrutura | 2 | 3 | Escritório e visitantes usam a mesma rede sem segmentação |
| Detectar | **DE.CM** Monitoramento contínuo | 1 | 3 | Os registros existem mas ninguém os analisa |
| Detectar | **DE.AE** Análise de eventos adversos | 0 | 2 | Não há processo para analisar alertas |
| Responder | **RS.MA** Gestão de incidentes | 1 | 3 | Não existe plano de resposta a incidentes |
| Responder | **RS.AN** Análise de incidentes | 1 | 2 | Não há procedimento para preservar evidências |
| Responder | **RS.CO** Comunicação da resposta | 1 | 3 | A empresa não conhece o prazo de comunicação à ANPD |
| Responder | **RS.MI** Mitigação de incidentes | 2 | 3 | A TI isola a máquina infectada quando percebe o problema |
| Recuperar | **RC.RP** Execução do plano de recuperação | 1 | 3 | Não há plano de recuperação nem teste de restauração |
| Recuperar | **RC.CO** Comunicação da recuperação | 0 | 2 | Não há plano para comunicar clientes e parceiros durante a recuperação |

## Lacunas: a categoria mais fraca de cada função

| Função | Categoria (atual → alvo) | Evidência |
|---|---|---|
| Governar | GV.OV Supervisão (0 → 2) | A diretoria não acompanha nenhum indicador de segurança |
| Identificar | ID.RA Avaliação de riscos (1 → 3) | Nunca foi feita uma avaliação de riscos formal |
| Proteger | PR.AA Identidade e acesso (1 → 3) | A revisão de acessos encontrou 16 problemas em 39 acessos |
| Detectar | DE.AE Análise de eventos (0 → 2) | Não há processo para analisar alertas |
| Responder | RS.MA Gestão de incidentes (1 → 3) | Não existe plano de resposta a incidentes |
| Recuperar | RC.RP Plano de recuperação (1 → 3) | Não há plano de recuperação nem teste de restauração |

## O principal achado

**A empresa tenta se proteger, mas quase não percebe um ataque.**

Detectar e Recuperar têm média 0,5, as menores do diagnóstico. Proteger, com 1,6, é a melhor função. Sem detecção, os problemas correm em silêncio, como a conta do ex-funcionário que entrou na nuvem 48 dias depois da saída sem que ninguém visse.

## Plano de melhoria: doze meses, em três ondas

| Meses 1 a 3: Arrumar o básico | Meses 4 a 6: Enxergar os riscos | Meses 7 a 12: Governar de verdade |
|---|---|---|
| Nomear um responsável por segurança (GV.RR) | Fazer a avaliação de riscos (ID.RA) | Aprovar as políticas (GV.PO) |
| Corrigir acessos e ativar MFA (PR.AA) | Avaliar os fornecedores (GV.SC) | Levar indicadores à diretoria (GV.OV) |
| Treinar a equipe contra phishing (PR.AT) | Testar a restauração do backup (RC.RP) | Plano de comunicação na crise (RC.CO) |
| Escrever o plano de resposta (RS.MA) | Monitorar os registros críticos (DE.CM) | Registrar lições aprendidas (ID.IM) |

## O que aprendi

1. **Nota sem evidência é opinião.** Cada número do diagnóstico precisa de um fato que o sustente.
2. **O alvo não é 4 em tudo.** Uma construtora média não precisa da maturidade de um banco. O alvo segue o risco do negócio.
3. **Governar vem primeiro.** Sem responsável e sem supervisão, as outras funções não se sustentam.
4. **O diagnóstico vira roteiro.** As lacunas mostram quais laboratórios desta série atacar primeiro.

## Referências

- NIST Cybersecurity Framework (CSF) 2.0, fevereiro de 2024: funções, categorias, perfis e níveis
- Outros laboratórios da série Construtora Alicerce: revisão de acessos, exercício de mesa e risco de fornecedores

---

**Autora:** Bruna Grandes Rodrigues · Arquiteta e urbanista · Cisco CCST Cybersecurity
📧 brunagrandesr@gmail.com · Dezembro de 2026
