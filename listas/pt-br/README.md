# Prokyo | Listas PT-BR

As três listas reproduzem os filtros de idioma e pontuação do perfil **Português (Brasil)** do [Prokyo | AIO 1.2.5](https://community.aiostreams.org/i/55gg3r5f9d/prokyo-aio). Quem já importou o template nessa versão com o idioma português tem as três listas instaladas.

## Como usar em um perfil próprio

Em **Filters**, importe cada JSON na seção indicada. Preserve os nomes e a ordem. Confira se já existem cópias das regras ou outras preferências com prioridade maior. Duplicar uma expressão com pontos pode alterar a classificação.

| Ordem | Seção | Arquivo | Função |
|---|---|---|---|
| 1 | Regex → Ranked Regex Patterns | [51 padrões](https://raw.githubusercontent.com/Prokyro/aiostreams-selos/main/listas/pt-br/ranked-regex-patterns.json) | Reconhecem sinais de idioma, formato e grupo no arquivo e na pasta. Cada padrão vale zero ponto. |
| 2 | Stream Expression → Ranked Stream Expressions | [181 expressões](https://raw.githubusercontent.com/Prokyro/aiostreams-selos/main/listas/pt-br/ranked-stream-expressions.json) | Usam os padrões e as faixas disponíveis para classificar áudio e legenda separadamente e pontuar a qualidade. |
| 3 | Stream Expression → Preferred Stream Expressions | [6 preferências](https://raw.githubusercontent.com/Prokyro/aiostreams-selos/main/listas/pt-br/preferred-stream-expressions.json) | Priorizam áudio em português, depois legenda em português e por fim as outras opções. Dentro de cada categoria, o cache vem primeiro. |

Para reproduzir a ordenação do template, use a preferência vencedora antes da pontuação de qualidade. As listas isoladas mantêm os demais ajustes do perfil, como addons, filtros de correspondência e formatador.

Os ícones dos serviços no modo compacto usam o campo `service` do [Cinema Badges 1.0.8](https://community.aiostreams.org/i/byefpf2tvs/prokyo-cinema-badges). Quem usa uma versão anterior do pacote deve atualizá-lo para manter os ícones.

## Como interpretar os resultados

Uma indicação de legenda como `Subs PTBR` se aplica à legenda. Uma faixa marcada como forçada pode traduzir apenas partes do diálogo. O perfil procura legendas completas e separa comentários e audiodescrição do áudio principal.

Quando faltam dados das faixas, o perfil combina informações do arquivo e da pasta. Um nome pode sugerir português mesmo sem confirmação do idioma. O grupo de distribuição pode contribuir para essa identificação e não recebe penalidade de qualidade no perfil PT-BR.

Uma pasta chamada `Audio Tracks (Spanish & Portuguese)` pode listar faixas separadas. Sozinha, ela não confirma áudio no vídeo. Em episódios MESC com `Eng/Jp Dub` na pasta, o formato HDR ou SDR sozinho não indica legenda em português. Sem a pasta, essa distinção não é possível.

A instância precisa aceitar as expressões e os padrões de regex das três listas. Na atualização de 1.2.4 para 1.2.5, apenas a lista de classificação mudou. Os 51 padrões e as 6 preferências continuam iguais.

[Histórico das listas](CHANGELOG.md)
