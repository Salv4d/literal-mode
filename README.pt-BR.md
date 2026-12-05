# literal-mode

[English](README.md) | **Português (Brasil)**

Uma skill do [Claude Code](https://claude.com/claude-code) que deixa as respostas literais,
diretas e com um passo de cada vez.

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

## Benchmark

Versão 0.1.0 no `claude-fable-5-2`: 28 de 28 verificações passaram com a skill e 18 de 28 sem
ela, com uma execução por configuração. Versão 0.3.0 no `claude-sonnet-5-5`: 87 de 96
verificações passaram, contra 83 de 96 do texto 0.2.0, com três execuções por caso. Versão 0.4.0
no `claude-sonnet-5-5`: 54 de 58 verificações passaram, na maioria com uma execução por caso; a
skill de entrevista passou em 28 de 30, com três execuções por caso. Detalhes e limitações:
[docs/benchmark.md](docs/benchmark.md) (em inglês).

## Limitações

- As respostas com a skill foram mais longas em 5 dos 6 casos do primeiro benchmark. A regra
  de concisão ainda não foi medida.
- Testada com dois modelos (`claude-fable-5-2` e `claude-sonnet-5-5`) no Claude Code, em
  versões diferentes do texto.
- Num teste separado com quatro perguntas do dia a dia e o texto 0.4.0, 6 de 12 respostas
  terminaram pedindo um dado ("me diga o modelo do celular"). A contagem foi feita por padrão
  de texto.
- A verificação de metáfora do caso de explicação de conceito falhou em todas as execuções até
  a regra do termo de origem figurada; o avaliador mostra só os votos, então uma falha só é
  explicada lendo a resposta.
- A ordem "princípios antes de exemplos" é uma preferência. Algumas pessoas aprendem melhor
  começando pelo exemplo.

## Como contribuir

Veja o [CONTRIBUTING.md](CONTRIBUTING.md) (em inglês).

## Licença

[MIT](LICENSE)
