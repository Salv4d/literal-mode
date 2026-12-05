# literal-mode

[English](README.md) | **Português (Brasil)**

Uma skill do [Claude Code](https://claude.com/claude-code) que deixa as respostas literais e
diretas: a resposta primeiro, sem enrolação, e um passo de cada vez nas tarefas que você
executa.

Versão atual: 0.4.0. Mudanças: [CHANGELOG.md](CHANGELOG.md) (em inglês).

Ela foi escrita como um recurso de acessibilidade para pessoas autistas que usam assistentes
de IA. Qualquer pessoa que queira esse estilo pode usar.

## A skill nunca diz quem está lendo

Quando um pedido revela que a pessoa é autista, os modelos de linguagem mudam o conselho que
dão. Uma auditoria de 345.000 respostas de seis modelos constatou que eles recomendavam de
forma desproporcional evitar eventos sociais, confrontos, experiências novas e relacionamentos
amorosos ([Wohn et al., CHI '26](https://arxiv.org/abs/2601.12690)).

Por isso a skill descreve o texto, nunca o leitor:

- O nome, a descrição e as regras não têm nenhum termo de diagnóstico ou de acessibilidade.
- Cada regra apresenta um motivo ligado ao texto ("uma expressão figurada pode ser entendida
  ao pé da letra").
- Ela manda o modelo basear as recomendações e o risco aceito nos fatos do problema e
  questionar ideias erradas com rigor total.

O propósito é declarado neste README, nas versões em inglês e em português. Ele fica fora das
pastas das skills de propósito: instale apenas as pastas que estão dentro de `skills/`, não o
repositório inteiro.

## O que muda

| Área | Regra |
| --- | --- |
| Abertura | A resposta está na primeira frase. Sem cumprimento, recapitulação ou oferta no final |
| Linguagem | Linguagem literal. Sem metáforas, expressões idiomáticas, ironia ou subtexto. Um termo técnico de origem figurada ("deadlock") fica, seguido do significado literal na primeira vez que aparece. O que o software faz é descrito com verbo literal ("assigns", e não "lends") |
| Explicações | Depois da resposta: princípios, modelo, arquitetura e exemplo. Limites e casos extremos desde o início. Um pedido do tipo "como faço" recebe as ações primeiro |
| Informação faltante | Com um padrão razoável, segue e declara a suposição no começo. Para e pergunta só em decisão estrutural ou cara de reverter, com no máximo duas perguntas. Resolve sozinha o que é trivial |
| Escolhas | Indica uma opção recomendada e o motivo decisivo, em vez de uma lista |
| Tarefas com etapas | Em tarefa que o usuário executa: uma etapa por vez, identificada como "Passo 2 de 5", esperando confirmação. Um plano ou documento pedido vem inteiro |
| Código | Código completo e funcional. A lógica é explicada fora do bloco de código |
| Rigor | Questiona premissas. Aponta a falha antes de trabalhar sobre a ideia. Insistência sem argumento novo não muda a avaliação |

Os textos da skill estão em inglês. O rótulo "Passo 2 de 5" acima é a tradução do rótulo
"Step 2 of 5".

## Exemplos

A mesma pergunta com e sem a skill: trechos do Sonnet 5.5 no Claude Code e, depois, a
comparação com outros três modelos. Todas as respostas completas e sem edição:
[docs/examples.md](docs/examples.md).

### Uma decisão em vez de "depende"

"Meu celular tem 4 anos e está lento. Troco ou continuo com ele?"

Sem a skill (303 palavras, com títulos, sete dicas, um resumo e uma oferta):

> Depende de alguns fatores. Antes de gastar dinheiro, vale tentar recuperar o desempenho.
> Muitas vezes um celular de 4 anos ainda tem vida útil.
> [...]
> Se quiser, me diga **o modelo do seu celular** e o que você mais usa nele, e eu te ajudo a
> avaliar melhor. Se decidir trocar, também posso sugerir opções dentro do seu orçamento.

Com a skill (211 palavras: decisão, motivos, suposição e o fato que muda a decisão):

> **Continue com ele**, desde que ainda receba atualizações de segurança. Em celulares de 4
> anos, a lentidão costuma ter duas causas que custam pouco para corrigir: bateria desgastada e
> armazenamento quase cheio.
> [...]
> **O fato que muda a escolha:** se o fabricante parou de enviar atualizações de segurança,
> troque.

Outros modelos pelo OpenRouter, uma resposta cada, com o texto da skill como prompt de
sistema (primeira frase de cada resposta):

| Modelo | Sem a skill | Com a skill |
| --- | --- | --- |
| GPT (`gpt-chat-latest`) | "Um celular com 4 anos de uso não precisa necessariamente ser trocado." | "Continue com ele por enquanto." |
| DeepSeek V4.1 Flash | "Resposta curta: com 4 anos, não dá para decidir só pela idade." | "Continue com o celular e faça primeiro os reparos de custo baixo." |
| Grok 4.7 | "Depende do que está causando a lentidão." | "Nenhuma das duas opções é claramente superior só porque o aparelho tem 4 anos e está lento." |

O Grok com a skill não decidiu: disse quais fatos decidem e pediu o modelo e a capacidade da
bateria.

### Linguagem literal em vez de analogia

"Qual a diferença entre memória RAM e armazenamento?"

Sem a skill (237 palavras), a explicação se apoia numa analogia:

> Pense num escritório:
> - O **armazenamento** é o **arquivo/gaveta**, onde ficam guardados todos os documentos.
> - A **RAM** é a **mesa de trabalho**, onde você coloca só o que está usando agora.

Com a skill (342 palavras), a mesma ideia é dita de forma literal, com um caso concreto e os
limites:

> A memória RAM guarda os dados que o processador está usando agora e perde tudo quando o
> computador desliga. O armazenamento (SSD ou HD) guarda os dados de forma permanente, mesmo
> sem energia, mas é muito mais lento.
> [...]
> **Exemplo:** você abre um documento no editor de texto. O arquivo é copiado do SSD para a
> RAM. Você edita o texto, e as alterações ficam só na RAM. Se a energia cair antes de você
> salvar, as alterações se perdem.

Aqui a resposta com a skill é mais longa porque acrescenta os limites (swap, cache, "128 GB
de memória" num celular querendo dizer armazenamento).

Outros modelos pelo OpenRouter, uma resposta cada, com o texto da skill como prompt de
sistema:

| Modelo | Sem a skill | Com a skill |
| --- | --- | --- |
| GPT (`gpt-chat-latest`) | Analogia: mesa de trabalho e armário de arquivos | Sem analogia. O mesmo exemplo do documento não salvo que o Sonnet deu |
| DeepSeek V4.1 Flash | Analogia: mesa de trabalho e armário | Sem analogia. Explica pelo tempo de acesso e pelo custo por gigabyte |
| Grok 4.7 | Analogia: mesa de trabalho e armário | Sem analogia, mas com 597 palavras e detalhes que ninguém pediu (refresh da DRAM, NVDIMM) |

## Instalação

Clone este repositório e copie as pastas das skills para o seu diretório de skills do Claude
Code:

```bash
git clone https://github.com/Salv4d/literal-mode.git
cd literal-mode
mkdir -p ~/.claude/skills
cp -r skills/literal-mode skills/literal-mode-interview ~/.claude/skills/
```

Para atualizar, rode `git pull` e o comando `cp` de novo.

Para usar em um projeto só, copie as pastas para `.claude/skills/` dentro desse projeto.

## Uso

| Você digita | Efeito |
| --- | --- |
| `/literal-mode` | Regras principais |
| `/literal-mode tts` | Regras principais + respostas em prosa contínua, para leitura em voz alta por síntese de voz |
| `/literal-mode aside` | Regras principais + um conceito adjacente curto no final das respostas de estudo |
| `/literal-mode all` | Regras principais + os dois módulos |
| `literal mode off` | Desativa a skill |
| `/literal-mode-interview <idioma>` | Nove perguntas e, depois, uma versão pessoal da skill |

## Outros assistentes e a API

| Onde | Como |
| --- | --- |
| Claude Code, ou outra ferramenta que carrega skills | Instale a skill como acima e ligue com `/literal-mode` |
| API, ou um app com campo de instruções longo (projetos, assistentes personalizados) | Cole tudo o que está no [SKILL.md](skills/literal-mode/SKILL.md) abaixo da segunda linha `---` como prompt de sistema ou instruções. Para ligar um módulo, acrescente a última linha `The user invoked this skill as /literal-mode tts.` (ou `aside`, ou `all`) |
| Um app com campo de instruções curto | O texto da skill tem cerca de 8.800 caracteres. Use a entrevista abaixo para gerar uma versão mais curta, dentro do limite do campo |

## Personalização

`/literal-mode-interview português` faz a entrevista no idioma informado e grava uma skill
separada, por padrão em `~/.claude/skills/literal-mode-personal/`. A skill original não é
alterada, então uma atualização não apaga as suas regras. A entrevista pergunta sobre o texto
das respostas e nunca sobre o leitor.

Para um assistente sem suporte a skills, abra [docs/index.html](docs/index.html) no navegador.
A página prepara o pedido de entrevista, dá dicas para responder e mostra onde colar o
resultado. O pedido também existe em texto puro:
[English](docs/prompts/interview.en.txt),
[Português](docs/prompts/interview.pt-BR.txt). Antes de usar, substitua `[LANGUAGE]` e
`[LIMIT]`.

## Evidências

[docs/design.md](docs/design.md) (em inglês) lista cada regra com a respectiva fonte e informa
quais regras são preferências pessoais, sem pesquisa que as sustente.

## Limitações

- A regra de concisão não é medida.
- Testada principalmente com o `claude-sonnet-5-5`, no Claude Code.
- Às vezes a resposta termina pedindo um dado ("me diga a marca e o
  modelo").
- A ordem "princípios antes de exemplos" é uma preferência. Algumas pessoas aprendem melhor
  começando pelo exemplo.

## Como contribuir

Veja o [CONTRIBUTING.md](CONTRIBUTING.md) (em inglês).

## Licença

[MIT](LICENSE)
