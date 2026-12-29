# Prokyo | Cinema Badges

## 1.0.8 (2026-12-29)

- All 19 playback service badges now match the exact ID in the AIOStreams `service` field. The icon appears whether the result is cached, uncached or has an unknown cache status.
- If the service ID is missing or unrecognized, the service icon stays hidden. Source badges still work independently.
- The pack keeps all 249 rules in the same order. No template update or reimport is required.

## 1.0.7 (2026-12-26)

- Added [NinjaCentral](https://github.com/Prokyro/aiostreams-selos/pull/4) and support for the [DrunkenSlug alias](https://github.com/Prokyro/aiostreams-selos/pull/5) `DS`. Only the indexer field accepts `DS`. The full name works in both addon and indexer fields.
- Updated the [AmigosShare and Oldtoons icons](https://github.com/Prokyro/aiostreams-selos/pull/7) and trimmed the transparent margin around Oldtoons.
- Added [1440p](https://github.com/Prokyro/aiostreams-selos/pull/10) and [seven video source badges](https://github.com/Prokyro/aiostreams-selos/pull/8). HDTV, DVDRIP and HDRIP use the reported quality. CAM, TS, TC and SCR appear in red.
- Reduced [false edition and PACK matches](https://github.com/Prokyro/aiostreams-selos/pull/12) for movie titles, individual episodes and full discs such as `COMPLETE.4K.UHD.BLURAY`. Complete DVDRip and BDRip releases still qualify.
- Added [AI and UPSCALED](https://github.com/Prokyro/aiostreams-selos/pull/13). A complete processing term such as `AI.Enhanced` in the filename takes priority over the Upscaled visual tag. A standalone `AI` is insufficient.
- Moved the [remaining ten externally hosted badges](https://github.com/Prokyro/aiostreams-selos/pull/9) into this repository. The pack now has 249 rules, including 70 for addons and indexers. No template reimport is needed.

Thanks to [diogovbs](https://github.com/diogovbs) for these contributions.

## 1.0.6 (2026-12-21)

- Added the [NZBFinder source badge](https://github.com/Prokyro/aiostreams-selos/pull/3). It matches `NZBFinder`, `NZB Finder`, `NZB-Finder` and `NZB_Finder` in the addon or indexer name, regardless of capitalization.
- When Newznab, Prowlarr or NZBHydra reports NZBFinder as the indexer, the NZBFinder icon takes the place of the generic source icon. The playback service can still appear separately. A filename alone cannot trigger this badge.
- The pack now has 237 rules, including 68 for addons and indexers. All 236 previous rules retain their order. Update the pack without reimporting the template.

## 1.0.5 (2026-12-19)

- Added [Scrapist](https://github.com/Prokyro/aiostreams-selos/pull/1) for results whose addon name is `Scrapist`.
- Added [NZBgeek](https://github.com/Prokyro/aiostreams-selos/pull/2) for matching addon or indexer names. Matching ignores case and accepts a single space, hyphen or underscore between NZB and Geek. The indexer takes priority over generic Newznab, Prowlarr and NZBHydra badges.
- The pack now has 236 rules, including 67 for addons and indexers. All 234 existing rules keep their order. Each result shows at most one source icon. Service badges remain independent. No template changes are required.

## 1.0.4 (2026-12-15)

- Added the [official Telegram icon](https://telegram.org/tour/screenshots#logos) for Telegram and Telegram Videos. It matches the addon name only, including common spacing, hyphen and accent variations.
- The pack now has 234 rules, including 65 for addons and indexers. All 233 previous rules are unchanged. The service badge is independent. A direct result with no identified service shows the Telegram icon on its own.

## 1.0.3 (2026-12-12)

- Added the **qBittorrent** service icon used by AIOStreams. It identifies the service for both cached and uncached results. Check availability separately.
- Added the **FenixFlix** phoenix from the addon manifest. It appears when the addon name matches FenixFlix, Fenix Flix or Fenix-Flix. A filename alone cannot trigger either icon.
- The pack now has 233 rules, including 64 for addons and indexers and 19 for services. Both icons work with existing [Prokyo | AIO](https://community.aiostreams.org/i/55gg3r5f9d/prokyo-aio) configurations. Updating the pack leaves services, language selection and ranking unchanged.

## 1.0.2 (2026-12-11)

- Added 90 language icons for the 45 new choices in [Prokyo | AIO](https://community.aiostreams.org/i/55gg3r5f9d/prokyo-aio). The pack now contains 231 rules.
- One language badge per version. A green speaker means audio and a gold subtitle icon means subtitles. When both match, audio wins.
- Format and channel badges read the selected track markers. The original PT icons and the audio fallback for existing PT profiles are unchanged.

**Português** — O pacote acompanha os 46 idiomas do template. O alto-falante verde indica áudio e o ícone dourado indica legenda. Se os dois coincidirem, aparece o áudio. Os selos e as regras anteriores de português continuam funcionando.

## 1.0.1 (2026-12-08)

- Updated the NNTP badge to use the official newspaper icon.

## 1.0.0 (2026-12-06)

- Initial release with 141 rules, HDR priority, Portuguese audio and subtitle identification, track-aware audio badges and Prokyo | AIO integration.
