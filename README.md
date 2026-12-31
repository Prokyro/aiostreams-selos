# Prokyo | AIO · Cinema Badges · Cinema Text

**Português** · Importe [Prokyo | AIO](https://community.aiostreams.org/i/55gg3r5f9d/prokyo-aio) **1.2.4** e escolha o idioma. Em **Exibição das versões**, escolha **Cinema Text** para ver os detalhes em texto ou **Compacto com selos**. A escolha é obrigatória e começa em branco na primeira importação da versão 1.2.4. Para usar os ícones do modo compacto, vincule [Cinema Badges 1.0.8+](https://community.aiostreams.org/i/byefpf2tvs/prokyo-cinema-badges) em **Configurações → Reprodução → Versões → Selos**.

**English** · Import [Prokyo | AIO](https://community.aiostreams.org/i/55gg3r5f9d/prokyo-aio) **1.2.4** and choose a language. Under **Stream layout**, choose **Cinema Text** for full details or **Compact with badges**. This required field starts blank the first time you import version 1.2.4. For icons in the compact layout, link [Cinema Badges 1.0.8+](https://community.aiostreams.org/i/byefpf2tvs/prokyo-cinema-badges) under **Settings → Playback → Versions → Badges**.

[Template JSON](templates/Prokyo-AIO-BR.json) · [Listas PT-BR](listas/pt-br/README.md) · [Badge pack JSON](badges.json) · [Template changelog](templates/CHANGELOG.md) · [Badge changelog](CHANGELOG.md)

## Quick Filters by Resolution 1.0.2

**Português** · Em **Configurações → Reprodução → Versões → Filtros rápidos**, cole o [link direto do pacote no GitHub](https://raw.githubusercontent.com/Prokyro/aiostreams-selos/main/filtros-resolucao.json) para receber a 1.0.2. Se a [Community](https://community.aiostreams.org/i/7n95djy2e5/quick-filters-by-resolution) ainda mostrar 1.0.1, o link dela continua entregando a versão anterior. Use apenas um dos links para evitar botões duplicados.

Os 11 filtros funcionam sem template ou expressões extras em apps com suporte ao campo `type`, disponível na [Nightly 2026.12.31.1802](https://github.com/Viren070/AIOStreams/releases/tag/2026.12.31.1802-nightly). Em versões anteriores, os nove filtros de resolução continuam funcionando.

**Debrid** identifica `debrid` e **Usenet** identifica `usenet` e `stremio-usenet`, com ou sem cache. Os dois filtros separam os resultados mesmo quando vêm do mesmo serviço, como TorBox ou AIOStreams. Links HTTP e P2P diretos continuam em **Todos** e na resolução detectada. Se o pacote já estiver vinculado, a atualização é automática e pode levar algumas horas. As duas expressões antigas podem permanecer no perfil.

**English** · In **Settings → Playback → Versions → Quick filters**, paste the [direct GitHub link](https://raw.githubusercontent.com/Prokyro/aiostreams-selos/main/filtros-resolucao.json) to get 1.0.2. If the [Community page](https://community.aiostreams.org/i/7n95djy2e5/quick-filters-by-resolution) still shows 1.0.1, its link serves the previous version. Use only one link to avoid duplicate buttons.

All 11 filters work without a template or extra expressions in apps that support the `type` field, including [Nightly 2026.12.31.1802](https://github.com/Viren070/AIOStreams/releases/tag/2026.12.31.1802-nightly). Older apps keep all nine resolution filters.

**Debrid** matches `debrid`. **Usenet** matches `usenet` and `stremio-usenet`. Both include cached and uncached results, even when the same service, such as TorBox or AIOStreams, provides both types. Direct HTTP and P2P results remain available under **All** and their detected resolution. Linked packs update automatically and may take a few hours to refresh. The two old expressions can stay in your profile.

[Quick filters JSON](filtros-resolucao.json) · [Quick filters changelog](quick-filters/CHANGELOG.md)

## Cinema Text

**Português** · O template 1.2.4 inclui o Cinema Text 1.0.0. Para usar no Nuvio ou em outro cliente sem selos, escolha **Cinema Text** durante a importação. Para mudar apenas a exibição de um perfil existente, abra **Formatter → Change → Community**, escolha [Prokyo | Cinema Text](https://community.aiostreams.org/i/3j05zksmsd/prokyo-cinema-text) e salve. Se reaplicar o template, confira o formato antes de salvar. Os pacotes de selos já vinculados continuam ativos até você desativá-los no app.

**English** · Template 1.2.4 includes Cinema Text 1.0.0. For Nuvio or any client without badges, choose **Cinema Text** during import. To change only the display on an existing profile, open **Formatter → Change → Community**, select [Prokyo | Cinema Text](https://community.aiostreams.org/i/3j05zksmsd/prokyo-cinema-text) and save. If you reapply the template, check the layout before saving. Linked badge packs stay active until you disable them in the app.

```text
🔊 EN · 4K · WEB-DL · DV · HEVC
DD+ · 5.1 · Comet → AIOStreams
24.47 GB · 25.9 ᴹᵇᵖˢ · 🌱 150 · 🔬 ST · 89050 ᴘᴛꜱ
Sample.mkv
```

**🔊 EN** indicates English audio. **SUB EN** indicates English subtitles when English audio was not identified. Language and audio labels depend on Prokyo's matching rules. Video and edition labels use structured metadata. The filename preserves additional release details. Line wrapping and emoji support vary by client.

[Formatter JSON](formatters/Prokyo-Cinema-Text.json) · [Formatter changelog](formatters/CHANGELOG.md)

## Prokyo | Cinema Badges · 1.0.8

**English** · All 19 service badges use the exact ID in `service`. For example, the TorBox icon appears for cached and uncached results and when cache status is unknown. It identifies the playback service. If AIOStreams omits the ID or the pack does not recognize it, the service icon stays hidden. Linked packs update automatically without a template reimport.

**Português** · Os 19 selos de serviço usam o identificador exato do campo `service`. O ícone do TorBox, por exemplo, aparece com cache, sem cache e quando o estado do cache é desconhecido. Ele identifica o serviço de reprodução. Se o identificador estiver ausente ou o pacote não o reconhecer, o selo de serviço fica oculto. O pacote vinculado atualiza automaticamente, sem precisar reimportar o template.

### Outros selos

- **AI** aparece quando o nome do arquivo indica processamento, como em `AI.Enhanced` ou `AI.Upscaled`. A sigla sozinha não ativa o selo.
- **UPSCALED** aparece quando o AIOStreams informa `Upscaled` em `visualTags` e o selo AI não foi acionado. Os dois selos se baseiam nos dados da versão, sem analisar o vídeo.
- **PACK** mantém `S01-05` como possível intervalo de temporadas. `S01 EP01` e `COMPLETE.4K.UHD.BLURAY` sozinhos não ativam o selo.

## Como ler os selos

| Idioma escolhido | Áudio | Legenda |
|---|---|---|
| Português (Brasil) | ![Áudio PT](pt/audio-pt.png) | ![Legenda PT](pt/legendas-pt.png) |
| English | ![English audio](languages/audio-en.png) | ![English subtitles](languages/subs-en.png) |
| Japanese | ![Japanese audio](languages/audio-ja.png) | ![Japanese subtitles](languages/subs-ja.png) |
| Spanish | ![Spanish audio](languages/audio-es.png) | ![Spanish subtitles](languages/subs-es.png) |

O alto-falante verde indica áudio. O ícone dourado indica legenda. Cada versão mostra no máximo um desses símbolos. O áudio vence quando há os dois. Uma versão sem correspondência continua disponível, sem o símbolo de idioma. Dentro de cada categoria, versões em cache aparecem primeiro.

O pacote lê a preferência vencedora em `seMatched`. As faixas, os metadados e os nomes de arquivo disponíveis determinam a classificação. Um selo de idioma pode refletir uma indicação sem confirmação por sondagem. Metadados incorretos ou descartados pelo servidor podem impedir o reconhecimento, inclusive códigos de Punjabi sem título de faixa em algumas versões.

**Português (Brasil)** usa as faixas disponíveis para identificar áudio principal e legendas completas. Quando faltam dados, o perfil cruza sinais do arquivo e da pasta. A indicação de legenda, como `Subs PTBR`, vale apenas para a legenda. Os grupos ajudam na identificação sem receber penalidades no perfil PT-BR. As [três listas PT-BR](listas/pt-br/README.md) também estão disponíveis separadamente.

O template instala STorz, Comet e Meteor. Os outros 45 idiomas mantêm os mesmos padrões e expressões da versão 1.2.2.

Nos novos perfis, a faixa escolhida determina a pontuação de áudio, o formato e os canais. Se apenas o nome do arquivo indicar o idioma, o pacote não atribui àquela faixa o formato de outro áudio. Na presença de várias faixas válidas, a prioridade é Atmos → DTS:X → TrueHD → DTS-HD MA → DD+. Os canais acompanham o formato prioritário. Exemplo com inglês DD+ 5.1 e japonês Atmos 7.1 — ao escolher English aparece EN com DD+ 5.1 e ao escolher Japanese aparece JA com Atmos 7.1.

[Lista dos 46 idiomas e códigos](tools/languages.json) · [Documentação do AIOStreams](https://aiostreams.org/reference/version-badges/)

## Prokyo | AIO · 1.2.4

The wizard can remember your layout on subsequent imports. Both layouts use the same 46 language profiles, scoring, quick filters and addon settings. To switch languages, reapply the template and review the changes before saving.

O assistente pode lembrar sua escolha nas próximas importações. Os dois formatos usam os mesmos 46 perfis de idioma, pontuação, filtros rápidos e configurações de addons. Para trocar de idioma, reaplique o template e revise as alterações antes de salvar.

**Manter addons já instalados** is off by default. Enable it to keep your installed addons, catalog settings, groups, fetching strategy and other addon-specific settings. Check the service selection separately. Your saved language takes precedence over the initial selection when the wizard has a valid saved choice.

Ative **Manter addons já instalados** para preservar os addons, os catálogos, os grupos, a estratégia de busca e as configurações que fazem referência aos addons. Com a opção desativada, o template aplica a lista do idioma escolhido. Revise a seleção de serviços separadamente.

`24.47 GB · 25.9 ᴹᵇᵖˢ · 🌱 150 · ↪ +2 · 🔬 ST · 89050 ᴘᴛꜱ`

## Seeders

**English** · AIOStreams torrents display the reported seeder count even when marked as cached. The formatter shows **🌱 0** for zero and **🌱 ?** when the count is unavailable. The count comes from the stream data and can change over time.

**Português** · Nos 46 perfis, o formatter mostra os seeders em torrents do serviço AIOStreams, com ou sem cache. A contagem informada aparece como **🌱 15**, o zero como **🌱 0** e a ausência de informação como **🌱 ?**. O P2P direto continua exibindo a contagem. Os demais serviços de debrid mantêm a contagem apenas quando o cache é falso. Usenet continua mostrando a idade quando disponível.

## Prioridade de HDR e Dolby Vision

O pacote mostra **no máximo um selo de faixa dinâmica por versão**, com a prioridade `Dolby Vision → HDR10+ → HDR10 → HLG → HDR → SDR`. `HDR+DV`, `DV Only`, `DV`, `DoVi` e `Dolby Vision` são representados por **apenas Dolby Vision**; o selo combinado antigo não é mais uma regra ativa. Os arquivos de imagens anteriores permanecem preservados.

Os formatos são reconhecidos somente em `visualTags`; os selos não alteram o HDR do vídeo, a ordem dos streams nem as pontuações. Essa exclusividade vale **dentro deste pacote**: outros pacotes ou selos personalizados de HDR podem apresentar ícones adicionais.

### Selo 10BIT sem redundância com HDR

O selo `10BIT` usa o mesmo grupo `hdr` e fica depois de Dolby Vision, HDR10+, HDR10, HLG e HDR. Isso faz o aplicativo esconder **10BIT quando qualquer desses formatos HDR for reconhecido**. O selo SDR não participa desse grupo, permitindo exibir **SDR + 10BIT** juntos quando ambos são identificados.

Se um arquivo trouxer `10bit` sem nenhuma tag HDR identificada, o selo 10BIT também aparece; **não é necessário existir uma tag SDR explícita**. A regra remove redundância visual, mas não confirma a profundidade de cor por FFprobe, não muda a classificação dos streams e não exige qualquer alteração nas Ranked Stream Expressions.

## Origem de cada versão

A linha segue a ordem **idioma → resolução → fonte do vídeo → HDR/SDR e 10BIT → AI ou UPSCALED → edição → formato de áudio → canais → codec de vídeo → addon → serviço**. As 70 regras de origem cobrem a seção **Streams** do mercado, indexadores Torznab/Newznab e os addons personalizados FenixFlix, Telegram Videos e Scrapist. As regras usam `addon` ou `indexer`. O grupo exibe uma única origem por versão. O nome personalizado `STorz` usa o selo de StremThru Torz.

As imagens vêm dos cartões do mercado, dos sites dos projetos e dos próprios indexadores. Curupira, CapybaraBR e Samaritano usam o símbolo da marca. Peerflix usa o ícone atual da página de configuração. Library, Xtream, Torznab, TorrentGalaxy e WebStreamr usam pictogramas do [Lucide](https://lucide.dev/) com a [licença incluída](addons/LICENSE-lucide.txt).

Para retirar a origem do título em um formatter personalizado, remova o bloco `{? · {addon.name}?}` do **Name Template** quando ele estiver presente. O AIOStreams fornece a origem ao selo independentemente do texto do formatter.

O pacote tem 249 regras de selos. Os 19 serviços usam as imagens da [aba Serviços do AIOStreams](https://github.com/Viren070/AIOStreams/blob/3c17e08fb8c8d28d17bb68ec544897b9c072c5e7/packages/frontend/src/lib/services.ts). O ícone de jornal do NNTP vem da [definição atualizada do serviço](https://github.com/Viren070/AIOStreams/blob/d5becebe9d7f299404f69c99243f4a8c70d422c2/packages/frontend/src/lib/services.ts).

### Scrapist, NZBgeek, NZBFinder, NinjaCentral, DrunkenSlug, Telegram, qBittorrent e FenixFlix

| Ícone | Identificação no AIOStreams |
|---|---|
| <img src="addons/scrapist.png" width="28" alt="Scrapist"> | O [símbolo do Scrapist](https://scrapist.tv/addon/scrapist.png) identifica o valor `Scrapist` no campo `addon`. |
| <img src="addons/nzbgeek.png" width="28" alt="NZBgeek"> | O [mascote do NZBgeek](https://nzbgeek.info/apple-touch-icon.png) identifica `NZBgeek`, `NZB Geek`, `NZB-Geek` e `NZB_Geek` em `addon` ou `indexer`. A regra tem prioridade sobre as de Newznab, Prowlarr e NZBHydra. |
| <img src="addons/nzbfinder.png" width="28" alt="NZBFinder"> | O [mascote do NZBFinder](https://nzbfinder.ws/img/appicons/android-chrome-512x512.png) identifica `NZBFinder`, `NZB Finder`, `NZB-Finder` e `NZB_Finder` em `addon` ou `indexer`. A regra tem prioridade sobre as de Newznab, Prowlarr e NZBHydra. |
| <img src="addons/ninjacentral.png" width="28" alt="NinjaCentral"> | O [mascote do NinjaCentral](https://ninjacentral.co.za/templates/ninja/images/NC_Logo.png) identifica `NinjaCentral`, `Ninja Central`, `Ninja-Central` e `Ninja_Central` em `addon` ou `indexer`. A regra tem prioridade sobre as de Newznab, Prowlarr e NZBHydra. |
| <img src="addons/drunkenslug.png" width="28" alt="DrunkenSlug"> | O nome completo `DrunkenSlug` funciona em `addon` e `indexer`. Apenas `indexer` aceita a sigla `DS`. |
| <img src="addons/telegram.svg" width="28" alt="Telegram"> | O [ícone oficial](https://telegram.org/tour/screenshots#logos) aparece quando o campo `addon` indica Telegram ou Telegram Videos. Aceita também Video, Vídeo e Vídeos, com ou sem espaço, hífen ou sublinhado. O selo de serviço é independente e só aparece quando a regra correspondente é atendida. |
| <img src="marcas/qbittorrent.png" width="28" alt="qBittorrent"> | O campo `service` deve ser `qbittorrent`. O ícone identifica o serviço com ou sem cache. A [configuração do qBittorrent](https://aiostreams.org/guides/qbittorrent/) é opcional e requer uma instância com acesso aos arquivos. |
| <img src="addons/fenixflix.png" width="28" alt="FenixFlix"> | O campo `addon` deve indicar FenixFlix, Fenix Flix ou Fenix-Flix. O ícone vem do [manifesto do addon](https://fenixflix.fenixhub.online/manifest.json). O template inclui o addon apenas no perfil PT-BR. |

A atualização do pacote basta para esses ícones. Nenhuma das regras lê o nome do arquivo, ativa uma conta ou altera a pontuação. O template mantém o identificador e o caminho de sincronização originais.

## Cinema UI – Enhanced Version List

[Community](https://community.aiostreams.org/i/6ne47h2mws/cinema-ui-enhanced-version-list) · [CSS](selos-grandes.css) · [Changelog](css/CHANGELOG.md) · [AIOStreams theme guide](https://aiostreams.org/reference/web-app-css/)

![Cinema UI 1.0.1 preview with sample data, a white selected filter and the default AIOStreams keyboard focus ring](css/cinema-ui.jpg)

**Português** · O Cinema UI amplia os selos e os posiciona acima dos detalhes de cada versão. A partir da versão 1.0.1, o AIOStreams controla a aparência dos filtros selecionados, dos botões de reprodução e do foco. As imagens dos selos mantêm suas próprias cores.

1. Abra **Configurações → Tema → CSS da comunidade ou por URL**.
2. Procure **Cinema UI – Enhanced Version List** ou adicione `https://community.aiostreams.org/s/6ne47h2mws`. Se já estiver instalado, aplique a atualização manualmente.
3. Se usava uma cópia em **CSS personalizado**, remova apenas o trecho antigo do Cinema UI. Esse campo tem prioridade e aceita o conteúdo do CSS. Cole endereços no campo de URL.

**English** · Cinema UI places larger badges above each version’s details. From 1.0.1, AIOStreams controls the selected filters, play icons and focus indicators. Badge artwork keeps its original colours.

1. Open **Settings → Theme → CSS from the community or an address**.
2. Find **Cinema UI – Enhanced Version List** or add `https://community.aiostreams.org/s/6ne47h2mws`. If already installed, apply the update manually.
3. If you previously pasted Cinema UI into **Custom CSS**, remove only the old Cinema UI block. Custom CSS takes priority and expects CSS code. Paste links in the URL field.

## Origem das marcas

- Os ícones de [AmigosShare e Oldtoons](https://github.com/Prokyro/aiostreams-selos/pull/7) foram enviados por [diogovbs](https://github.com/diogovbs). O arquivo `addons/oldtoons.svg` incorpora o PNG original e reduz a margem transparente com `viewBox`.
- REMUX, WEB-DL, HEVC, H.264 (AVC), 7.1, 5.1, HDR10 e 10bit são desenhos do próprio pacote, inspirados nos selos de [Kingsize Fusion Badges](https://github.com/kingsizew/badges). As letras usam a fonte [Inter](https://rsms.me/inter/), e os ícones de WEB-DL, HEVC, H.264, 7.1 e 5.1 partem do [Lucide](https://lucide.dev/), com a [licença incluída](addons/LICENSE-lucide.txt). EXTENDED e THEATRICAL usam o mesmo estilo dos outros selos de edição. 1080p usa o [SVG Full HD 1080 da Sony](https://commons.wikimedia.org/wiki/File:Full_HD_1080_logo_(Sony).svg).
- 4K Ultra HD, Blu-ray Disc, HDR, DTS:X, DTS-HD Master Audio, Dolby Atmos e Dolby TrueHD vêm da [coleção TaranVH/LOGOS](https://github.com/TaranVH/LOGOS/tree/c5b46e82c87d8ab731112835957aca3000d08da4). As imagens foram recortadas e algumas receberam tinta clara para o fundo escuro.
- Todas as imagens dos selos ficam neste repositório. `python tools/check_images.py` confirma isso e avisa se faltar algum arquivo.
- [AV1](https://aomedia.org/resources/logo/), [HDR10+](https://hdr10plus.org/), [Dolby Vision](https://commons.wikimedia.org/wiki/File:Dolby_Vision_2021_logo.svg), [Dolby Digital Plus](https://professional.dolby.com/globalassets/dolby-digital-plus/dolby-digital-plus-audio-coding-tech-paper.pdf), [IMAX](https://commons.wikimedia.org/wiki/File:IMAX_blue_logo.svg) e [The Criterion Collection](https://commons.wikimedia.org/wiki/File:The_Criterion_Collection_logo_and_wordmark.svg).
- HDTV, DVDRIP e HDRIP seguem o estilo do WEBRIP. CAM, TS, TC e SCR aparecem em vermelho, como aviso de cópia gravada no cinema, tirada do rolo ou de divulgação. Todos usam o campo `quality` do AIOStreams.

As marcas identificam os serviços, formatos e coleções que o aplicativo detecta.

## Regenerar as etiquetas tipográficas

Com `fonttools` instalado, execute `python make_badges.py --font BarlowSemiCondensed-Bold.ttf`. Use a [Barlow Semi Condensed Bold](https://github.com/google/fonts/tree/main/ofl/barlowsemicondensed), de Jeremy Tribby, sob SIL Open Font License.

## Manutenção

Em um clone com o histórico completo, `python tools/build.py` (Python 3.10+) reproduz a base do template 1.1.0 e do pacote 1.0.2 a partir da versão original em `5607f7f` e da tabela de idiomas. Para incluir as atualizações posteriores dos dois arquivos da publicação atual, aplique em seguida, em um clone limpo, `git diff 498c4f3 HEAD -- badges.json templates/Prokyo-AIO-BR.json | git apply`. Confirme que `git diff -- badges.json templates/Prokyo-AIO-BR.json` fica vazio. A Community lê os JSONs versionados. O pacote de ícones segue o padrão de cores e dimensões dos símbolos PT.
