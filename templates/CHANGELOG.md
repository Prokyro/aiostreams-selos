# Changelog

## 1.2.5 (2027-01-01)

- Removed the two zero-score Debrid and Usenet expressions from all 46 language profiles. Scores and sort order are unchanged.
- [Quick Filters by Resolution 1.0.2](https://community.aiostreams.org/i/7n95djy2e5/quick-filters-by-resolution) reads the stream type directly. If you still use a local copy of 1.0.1, switch to the linked pack in a compatible app before updating the template.
- The Brazilian Portuguese profile and its [standalone lists](https://github.com/Prokyro/aiostreams-selos/tree/main/listas/pt-br) now contain 51 ranked patterns, 181 ranked expressions and 6 preferences.

## 1.2.4 (2026-12-29)

- **Stream layout** is required. Choose **Cinema Text** or **Compact with badges**. The new field starts blank and can remember your choice on later imports.
- Smaller ranked expressions and PT-BR regex patterns reduce the size of the configuration when saving. All 46 language profiles keep their quality scores. The PT-BR profile now has 51 patterns, 183 ranked expressions and 6 preferences.
- Removed 19 zero-score expressions. Use [Cinema Badges 1.0.8](https://community.aiostreams.org/i/byefpf2tvs/prokyo-cinema-badges) or later for service icons in the compact layout.
- In PT-BR, an Audio Tracks folder listing languages no longer implies that the video has Portuguese audio. For MESC episodes in an Eng/Jp Dub folder, HDR or SDR alone no longer implies Portuguese subtitles. The MESC check requires the folder name.

## 1.2.3 (2026-12-28)

- **Cinema Text** is now the default layout. Choose **Compact with badges** during import to keep the compact view. Existing badge links stay in place.
- The **Brazilian Portuguese** profile checks audio and subtitles separately. It uses track details when available and combines filename and folder clues when they are missing. A subtitle tag alone no longer implies Portuguese audio. Forced subtitles alone do not qualify as full subtitles.
- The PT-BR profile no longer penalizes release groups. Its [three filter lists](https://github.com/Prokyro/aiostreams-selos/tree/main/listas/pt-br) are also available separately. The other 45 profiles retain their previous expressions and regex patterns.
- The template now installs STorz, Comet and Meteor. FenixFlix and its catalog entries have been removed. Enable **Keep installed addons** to preserve your own addons.

## 1.2.2 (2026-12-19)

- Choose **Compact with badges** or **Cinema Text** during import. Compact keeps the previous layout. Link [Cinema Badges](https://community.aiostreams.org/i/byefpf2tvs/prokyo-cinema-badges) separately for icons.
- **Cinema Text** includes the full [standalone formatter](https://community.aiostreams.org/i/3j05zksmsd/prokyo-cinema-text) 1.0.0. It shows language, video, audio, source and service details in text when available. No separate formatter import is needed.
- Both options use the same 46 language profiles, scoring, quick filter rules and addon retention setting. The choice changes the formatter only. It leaves any linked badge packs in place.

## 1.2.1 (2026-12-16)

- Added two zero-score ranked expressions for **Debrid** and **Usenet** in all 46 language profiles. Scores, sort order, addons, language preferences and formatter settings are unchanged.
- Link [Quick Filters by Resolution](https://community.aiostreams.org/i/7n95djy2e5/quick-filters-by-resolution) 1.0.1 in the app to see the buttons. Existing profiles can add just the two [stream type expressions](https://raw.githubusercontent.com/Prokyro/aiostreams-selos/6c56de2075ac86847a7a44ba3bea94eda08e9413/quick-filters/stream-types.json) under **Ranked Stream Expressions** without reapplying the template.

## 1.2.0 (2026-12-12)

- The formatter now shows file size, bitrate, seeder count or Usenet age, failovers, MediaInfo source and score in that order. 🌱 0 means zero seeders and 🌱 ? means the count is unknown. Nonzero scores appear in full with ᴘᴛꜱ.
- Enable **Manter addons já instalados** to keep your installed addons and their related settings. Leave it off to use the addons for your selected language. All 46 language profiles remain available.

## 1.1.2 (2026-12-12)

- Torrents served by AIOStreams now show the seeder count even when marked as cached. A reported zero appears as **⇄ 0❦**. If the source supplies no count, the formatter shows **⇄ ?❦**.
- Direct P2P and other debrid services keep their previous display rules. Usenet results still show age when available. The change applies to all 46 profiles and leaves ranking, filters and badges unchanged.

## 1.1.1 (2026-12-12)

- The template now appears as **Prokyo | AIO** in the Community and on import. The template ID, sync link, 46 language profiles and ranking rules are unchanged.
- [Cinema Badges 1.0.3](https://community.aiostreams.org/i/byefpf2tvs/prokyo-cinema-badges) identifies qBittorrent by service and FenixFlix by addon. Existing users can update the pack without reimporting the template. FenixFlix stays exclusive to the Brazilian Portuguese profile in this template.

## 1.1.0 (2026-12-11)

- Choose one of 46 languages for audio and subtitles during import. Brazilian Portuguese keeps all settings from version 1.0.0.
- The other 45 profiles prioritize matching audio, then matching subtitles, then all other versions. Cached versions come first within each group.
- The new profiles identify languages from tracks, metadata and release names. Brazilian release group lists and FenixFlix remain exclusive to the Brazilian Portuguese profile.
- In the new profiles, audio scores, format badges and channel badges follow the matching audio track. The template skips identified commentary, audio description and forced subtitles when checking for a language match.
- Link [Prokyo | Cinema Badges](https://community.aiostreams.org/i/byefpf2tvs/prokyo-cinema-badges) to see the language icons.

## 1.0.0 (2026-12-06)

- Initial release with Portuguese audio and subtitle priority, quality ranking based on bitrate, HDR and audio, and a custom stream formatter.
